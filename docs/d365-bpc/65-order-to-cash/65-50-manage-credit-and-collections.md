# Manage credit and collections (65.50.000.000)

End-to-end process: **Order to cash** (65.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Microsoft 365 Copilot
- APQC: 9.2 Perform revenue accounting
- Functional area: Business process catalog > Order to cash
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/order-to-cash-monitor-customer-credit-collections-overview; https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-overview

In many organizations, not least organizations with a business-to-business sales model, setting credit limits is an important process that helps organizations remain competitive. Credit limits can also help an organization minimize bad debt and the need to write off unpaid balances. When you manage the collection process carefully, it helps you get customers pay on time, increases the cash flow, and helps make the cash flow of the organization more predictable.


## Assess customer credit risk (65.50.010.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.2.1.5 Review existing accounts
- Functional area: Business process catalog > Order to cash
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/order-to-cash-monitor-customer-credit-collections-set-customer-credit-limits; https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-assess-customer-credit-risk

The Assess Customer Credit Risk business process defines how organizations evaluate the financial reliability of customers before extending or adjusting credit. This process mitigates risk, protects revenue, and enforces internal credit and collections policies. Core Components Identify Credit Risk Factors Evaluate payment history, open receivables, exposure across legal entities, industry risk, external ratings/scores, and customer disputes.

### Manually set credit limits in Dynamics 365 Finance (65.50.010.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Accounts receivable
- Products: Finance
- Menu path: Credit and collections > Customers > All customers > Credit and collections FastTab; System administration > Workspaces > Data management
- Menu item: &mi=Display:CustTableListPage
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-assess-customer-credit-risk; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/collections-credit-accounts-receivable; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/copy-customer; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/credit-card-authorizations; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/sepa-direct-debit-overview; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/assign-free-text-invoice-template-customer; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/create-direct-debit-mandate-customer; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/create-write-off-journal-customer; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/export-letter-credit; https://learn.microsoft.com/dynamics365/finance/localizations/brazil/latam-bra-nfe-certs; https://learn.microsoft.com/dynamics365/finance/localizations/brazil/latam-bra-tax-attributes; https://learn.microsoft.com/dynamics365/finance/localizations/china/set-up-basic-tax-integration-profile-china; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/assign-payment-slip-format-customer-account; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/set-up-customer-accounts-oioubl-electronic-invoicing; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-compensation-customer-vendor-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-entry-certificates; https://learn.microsoft.com/dynamics365/finance/localizations/europe/eur-00012-issue-eu-entry-certificate; https://learn.microsoft.com/dynamics365/finance/localizations/europe/set-up-bank-accounts-iso20022-direct-debits; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-details; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-experience; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-preparation; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-establishments-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-registration-numbers-setup-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00003-naf-codes-siret-numbers; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00004-update-method-payment-customer; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/mx-00007-customer-registration-ids-other-information; https://learn.microsoft.com/dynamics365/finance/localizations/japan/set-up-customer-sales-order-target-consolidated-invoice; https://learn.microsoft.com/dynamics365/finance/localizations/japan/settle-customer-consolidated-invoices-settle-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/norway/no-00002-customer-payment-based-payment-id; https://learn.microsoft.com/dynamics365/finance/localizations/norway/no-00003-customer-vendor-payment-formats; https://learn.microsoft.com/dynamics365/finance/localizations/spain/emea-esp-no-one-time-customer-for-project-contracts; https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/gb-00009-credit-note-settlement-discount; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/create-assign-trading-partner-code-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/trace-item-or-raw-material; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/shelf-life; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/create-edit-sales-quotations; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/set-up-sales-commission-rules; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/trade-agreement-export-posted-lines; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/small-parcel-shipping

When your organization does business with other businesses or has frequent repeat buyers, you might extend a certain amount of credit to the customer with payment terms as part of your customer agreement. You can define credit limits for your customers and check the credit limit when you process transactions such as free text invoices, sales order invoices, or sales order packing slips, for example. Credit limits help reduce the amount of unpaid balance a customer can have with your organization at a given time.

#### Manually set a customer credit limit (65.50.010.100.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Customers > All customers > Credit and collections FastTab
- Menu item: &mi=Display:CustTableListPage
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/collections-credit-accounts-receivable; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/copy-customer; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/credit-card-authorizations; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/sepa-direct-debit-overview; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/assign-free-text-invoice-template-customer; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/create-direct-debit-mandate-customer; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/create-write-off-journal-customer; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/export-letter-credit; https://learn.microsoft.com/dynamics365/finance/localizations/brazil/latam-bra-nfe-certs; https://learn.microsoft.com/dynamics365/finance/localizations/brazil/latam-bra-tax-attributes; https://learn.microsoft.com/dynamics365/finance/localizations/china/set-up-basic-tax-integration-profile-china; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/assign-payment-slip-format-customer-account; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/set-up-customer-accounts-oioubl-electronic-invoicing; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-compensation-customer-vendor-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-entry-certificates; https://learn.microsoft.com/dynamics365/finance/localizations/europe/eur-00012-issue-eu-entry-certificate; https://learn.microsoft.com/dynamics365/finance/localizations/europe/set-up-bank-accounts-iso20022-direct-debits; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-details; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-experience; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-preparation; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-establishments-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-registration-numbers-setup-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00003-naf-codes-siret-numbers; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00004-update-method-payment-customer; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/mx-00007-customer-registration-ids-other-information; https://learn.microsoft.com/dynamics365/finance/localizations/japan/set-up-customer-sales-order-target-consolidated-invoice; https://learn.microsoft.com/dynamics365/finance/localizations/japan/settle-customer-consolidated-invoices-settle-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/norway/no-00002-customer-payment-based-payment-id; https://learn.microsoft.com/dynamics365/finance/localizations/norway/no-00003-customer-vendor-payment-formats; https://learn.microsoft.com/dynamics365/finance/localizations/spain/emea-esp-no-one-time-customer-for-project-contracts; https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/gb-00009-credit-note-settlement-discount; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/create-assign-trading-partner-code-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/trace-item-or-raw-material; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/shelf-life; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/create-edit-sales-quotations; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/set-up-sales-commission-rules; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/trade-agreement-export-posted-lines; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/small-parcel-shipping

Manually set a credit limit on a customer. From Credit and collections > Customers > All customers, open the customer, edit the Credit and collections FastTab, and enter the Credit limit (and Mandatory credit limit if limits must be enforced). The limit is checked during order entry and invoicing.

Test cases:

- `65.50.010.100.010.100` Set and verify a manual customer credit limit — Prerequisites/setup: A customer exists (for example US-004). The user has the Credit and collections manager or Accounts receivable role. Credit rating/limit checking is configured in Accounts receivable parameters.

#### Manage Manually set credit limits (65.50.010.100.100)

- Work item type: System process
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Menu path: System administration > Workspaces > Data management
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-overview

This system process is used to manage Manually set credit limits as part of  in the Manage credit and collections area of Order to cash. It is typically performed after the related order, invoice, payment, credit, rebate, subscription, service, project, or settlement prerequisite is available and before the accounting, customer balance, or downstream reporting outcome is finalized. The accounts receivable or finance user works in Finance, System administration, System administration > Workspaces > Data management to prepare, review, create, process, or validate the transaction according to the organization's policy. Key data usually includes customer account, invoice or transaction reference, amount, currency, dates, payment method, posting profile, tax and financial dimensions, reason codes, settlement marks, approval status, or source-system identifiers depending on the scenario. For example, an organization might use this process to manage manually set credit limits for a customer invoice, customer payment, project invoice, service order, commerce transaction, or receivables adjustment. Downstream effects can include posted customer transactions, updated open balances, settlement records, credit memos, refund liabilities, revenue recognition entries, commissions, rebates, collection activity, and reporting updates. Common blockers include missing posting setup, inactive customers, closed periods, unmatched payments, incomplete tax setup, invalid dimensions, security restrictions, workflow holds, or source transactions that are not in a billable or refundable state. Analysts should listen for differences in approval ownership, payment and refund channels, invoice source systems, legal-entity scope, settlement policy, integration handoffs, and how exceptions are researched before they affect customer balances.

Test cases:

- `65.50.010.100.100.100` Validate manually set credit limits — Prerequisites/setup: Confirm that the relevant legal entity, customer account, source transaction, posting setup, tax setup, payment method, financial dimensions, user security, and prerequisite status are available before validating manually set credit limits. Use representative receivables data for Manually set credit limits in Dynamics 365 Finance and record environment-specific invoice numbers, customer accounts, payment references, journals, projects, service orders, or channel transactions in the variable reference or test data notes. The test should confirm that the user can complete the process in Finance, System administration, System administration > Workspaces > Data management, that required values and policy controls are enforced, and that the expected customer balance, invoice, payment, credit, refund, settlement, revenue, rebate, or reporting outcome is produced. Level 7 executable steps are pending form and action validation, so this parent Test case should not be treated as a complete click-by-click script until the product surface is confirmed.

### Manually set credit limits in Dynamics 365 Business Central (65.50.010.101)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: System administration
- Products: Business Central
- Menu path: System administration > Workspaces > Data management
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-assess-customer-credit-risk

When your organization does business with other businesses or has frequent repeat buyers, you might extend a certain amount of credit to the customer with payment terms as part of your customer agreement. You can define credit limits for your customers and check the credit limit when you process transactions such as free text invoices, sales order invoices, or sales order packing slips, for example. Credit limits help reduce the amount of unpaid balance a customer can have with your organization at a given time.

#### Manage Manually set credit limits (65.50.010.101.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: System administration
- Products: Business Central
- Menu path: System administration > Workspaces > Data management
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-overview

This system process is used to manage Manually set credit limits as part of  in the Manage credit and collections area of Order to cash. It is typically performed after the related order, invoice, payment, credit, rebate, subscription, service, project, or settlement prerequisite is available and before the accounting, customer balance, or downstream reporting outcome is finalized. The Business Central finance or sales user works in Business Central, System administration, System administration > Workspaces > Data management to prepare, review, create, process, or validate the transaction according to the organization's policy. Key data usually includes customer account, invoice or transaction reference, amount, currency, dates, payment method, posting profile, tax and financial dimensions, reason codes, settlement marks, approval status, or source-system identifiers depending on the scenario. For example, an organization might use this process to manage manually set credit limits for a customer invoice, customer payment, project invoice, service order, commerce transaction, or receivables adjustment. Downstream effects can include posted customer transactions, updated open balances, settlement records, credit memos, refund liabilities, revenue recognition entries, commissions, rebates, collection activity, and reporting updates. Common blockers include missing posting setup, inactive customers, closed periods, unmatched payments, incomplete tax setup, invalid dimensions, security restrictions, workflow holds, or source transactions that are not in a billable or refundable state. Analysts should listen for differences in approval ownership, payment and refund channels, invoice source systems, legal-entity scope, settlement policy, integration handoffs, and how exceptions are researched before they affect customer balances.

Test cases:

- `65.50.010.101.100.100` Validate manually set credit limits — Prerequisites/setup: Confirm that the relevant legal entity, customer account, source transaction, posting setup, tax setup, payment method, financial dimensions, user security, and prerequisite status are available before validating manually set credit limits. Use representative receivables data for Manually set credit limits in Dynamics 365 Business Central and record environment-specific invoice numbers, customer accounts, payment references, journals, projects, service orders, or channel transactions in the variable reference or test data notes. The test should confirm that the user can complete the process in Business Central, System administration, System administration > Workspaces > Data management, that required values and policy controls are enforced, and that the expected customer balance, invoice, payment, credit, refund, settlement, revenue, rebate, or reporting outcome is produced. Level 7 executable steps are pending form and action validation, so this parent Test case should not be treated as a complete click-by-click script until the product surface is confirmed.

### Use credit management to set credit limits in Dynamics 365 Finance (65.50.010.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Credit management > Setup > Credit limit rules; Customers > Credit management customers; System administration > Workspaces > Data management
- Menu item: &mi=Display:CredManCreditLimitRule
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-assess-customer-credit-risk

Credit management in Dynamics 365 finance and operations apps provides advanced functionality for setting, monitoring, and enforcing credit limits. It allows for automated credit limit calculations based on customer risk, payment history, and configurable rules. The system can block or warn users during order entry if a customer exceeds their credit limit, and supports workflows for credit limit approval and periodic review.

#### Configure credit management groups in Dynamics 365 Finance (65.50.010.200.070)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Setup > Credit management setup > Credit management groups
- Menu item: &mi=Display:CredManGroup
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Configure and maintain Credit and collections > Setup > Credit management setup > Credit management groups for the parent scenario.

Test cases:

- `65.50.010.200.070.100` Create credit management group — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.010.200.070.200` View credit management group — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.010.200.070.300` Delete credit management group — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure credit management reasons in Dynamics 365 Finance (65.50.010.200.080)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Setup > Credit management setup > Credit management reasons
- Menu item: &mi=Display:CredManReasonTable
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Configure and maintain Credit and collections > Setup > Credit management setup > Credit management reasons for the parent scenario.

Test cases:

- `65.50.010.200.080.100` Create credit management reason — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.010.200.080.200` View credit management reason — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.010.200.080.300` Delete credit management reason — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure credit insurance and guarantee coverage types in Dynamics 365 Finance (65.50.010.200.090)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Setup > Credit management setup > Insurance and guarantees > Coverage types
- Menu item: &mi=Display:CredManInsuranceCoverageType
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Configure and maintain Credit and collections > Setup > Credit management setup > Insurance and guarantees > Coverage types for the parent scenario.

Test cases:

- `65.50.010.200.090.100` Create coverage type — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.010.200.090.200` View coverage type — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.010.200.090.300` Update coverage type — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.010.200.090.400` Delete coverage type — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Use credit management to set credit limits (65.50.010.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Credit management > Setup > Credit limit rules; Customers > Credit management customers
- Menu item: &mi=Display:CredManCreditLimitRule
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-overview

Use the Credit management module to derive credit limits from risk score, insurance, guarantees, and credit limit rules rather than a single manual value. Configure credit limit rules and the credit limit adjustment workflow, then review the customer's credit management FastTab.

Test cases:

- `65.50.010.200.100.010` Configure a credit limit rule and derive a customer credit limit — Prerequisites/setup: Credit management is enabled. Risk assessment and credit groups are set up. The user has the Credit manager role.
- `65.50.010.200.100.100` Validate credit management to set credit limits — Prerequisites/setup: Confirm that the relevant legal entity, customer account, source transaction, posting setup, tax setup, payment method, financial dimensions, user security, and prerequisite status are available before validating credit management to set credit limits. Use representative receivables data for Use credit management to set credit limits in Dynamics 365 Finance and record environment-specific invoice numbers, customer accounts, payment references, journals, projects, service orders, or channel transactions in the variable reference or test data notes. The test should confirm that the user can complete the process in Finance, System administration, System administration > Workspaces > Data management, that required values and policy controls are enforced, and that the expected customer balance, invoice, payment, credit, refund, settlement, revenue, rebate, or reporting outcome is produced. Level 7 executable steps are pending form and action validation, so this parent Test case should not be treated as a complete click-by-click script until the product surface is confirmed.

#### Configure credit insurance and guarantee types in Dynamics 365 Finance (65.50.010.200.110)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Setup > Credit management setup > Insurance and guarantees > Insurance and guarantee types
- Menu item: &mi=Display:CredManGuaranteeInsuranceType
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Configure and maintain Credit and collections > Setup > Credit management setup > Insurance and guarantees > Insurance and guarantee types for the parent scenario.

Test cases:

- `65.50.010.200.110.100` Create insurance and guarantee type — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.010.200.110.200` View insurance and guarantee type — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.010.200.110.300` Update insurance and guarantee type — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.010.200.110.400` Delete insurance and guarantee type — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Rank payment terms for credit management in Dynamics 365 Finance (65.50.010.200.120)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Setup > Credit management setup > Rank payment terms
- Menu item: &mi=Display:CredManPaymTermRank
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Configure and maintain Credit and collections > Setup > Credit management setup > Rank payment terms for the parent scenario.

Test cases:

- `65.50.010.200.120.100` View payment term rank — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.010.200.120.200` Update payment term rank — Test type: Update. Starts from the Dynamics 365 home page; each step is one click. Select the unchanged full existing identity; assign only the explicitly approved fields through the retained update actions. Do not use New, change a key, or execute downstream processes.

#### Rank settlement discounts for credit management in Dynamics 365 Finance (65.50.010.200.130)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Setup > Credit management setup > Rank settlement discounts
- Menu item: &mi=Display:CredManCashDiscRank
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Configure and maintain Credit and collections > Setup > Credit management setup > Rank settlement discounts for the parent scenario.

Test cases:

- `65.50.010.200.130.100` View settlement discount rank — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.010.200.130.200` Update settlement discount rank — Test type: Update. Starts from the Dynamics 365 home page; each step is one click. Select the unchanged full existing identity; assign only the explicitly approved fields through the retained update actions. Do not use New, change a key, or execute downstream processes.

#### Create and configure a form note in Dynamics 365 Finance (65.50.010.200.810)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Setup > Forms > Form notes
- Menu item: CustFormLetterRemarks
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Use the cached Form notes profile to create and configure a form note in Dynamics 365 Finance. Stay within captured controls and stop at uninspected boundaries.

Test cases:

- `65.50.010.200.810.100` View form note — Perform the profile-supported operation: View form note. Do not infer continuation beyond captured controls.

#### Create and configure a credit card category code in Dynamics 365 Finance (65.50.010.200.820)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Expense management
- Products: Finance
- Menu path: Expense management > Setup > Calculations and codes > Credit card category codes
- Menu item: TrvPBSCatCodes
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Use the cached Credit card category codes profile to create and configure a credit card category code in Dynamics 365 Finance. Stay within captured controls and stop at uninspected boundaries.

Test cases:

- `65.50.010.200.820.100` Create credit card category code — Perform the profile-supported operation: Create credit card category code. Do not infer continuation beyond captured controls.
- `65.50.010.200.820.200` Update credit card category code — Perform the profile-supported operation: Update credit card category code. Do not infer continuation beyond captured controls.
- `65.50.010.200.820.300` View credit card category code — Perform the profile-supported operation: View credit card category code. Do not infer continuation beyond captured controls.
- `65.50.010.200.820.400` Delete credit card category code — Perform the profile-supported operation: Delete credit card category code. Do not infer continuation beyond captured controls.

### Set customer credit limits for a group of customers in Dynamics 365 Finance (65.50.010.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Credit management > Credit limit adjustments (group); System administration > Workspaces > Data management
- Menu item: &mi=Display:CredManCreditLimitRule
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-assess-customer-credit-risk

Your organization might have customers that have more than one location or account with your business. Alternatively, you might do business with the same customer in more than one legal entity. In these scenarios, it's rarely enough to define a credit limit on an individual account, when the same customer is captured as an account more than once in Dynamics 365.

#### Set credit limits for a group of customers (65.50.010.300.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Credit management > Credit limit adjustments (group); System administration > Workspaces > Data management
- Menu item: &mi=Display:CredManCreditLimitRule
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Set or adjust credit limits for a group of customers in one operation using credit management group processing, so a segment (credit group, risk group, or customer group) can be updated consistently.

Test cases:

- `65.50.010.300.010.100` Adjust credit limits for a customer group — Prerequisites/setup: Credit management is enabled and customers are assigned to a credit/risk group. The user has the Credit manager role.

#### Manage Set customer credit limits for a group of customers (65.50.010.300.100)

- Work item type: System process
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Menu path: System administration > Workspaces > Data management
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-overview

This system process is used to manage Set customer credit limits for a group of customers as part of  in the Manage credit and collections area of Order to cash. It is typically performed after the related order, invoice, payment, credit, rebate, subscription, service, project, or settlement prerequisite is available and before the accounting, customer balance, or downstream reporting outcome is finalized. The accounts receivable or finance user works in Finance, System administration, System administration > Workspaces > Data management to prepare, review, create, process, or validate the transaction according to the organization's policy. Key data usually includes customer account, invoice or transaction reference, amount, currency, dates, payment method, posting profile, tax and financial dimensions, reason codes, settlement marks, approval status, or source-system identifiers depending on the scenario. For example, an organization might use this process to manage set customer credit limits for a group of customers for a customer invoice, customer payment, project invoice, service order, commerce transaction, or receivables adjustment. Downstream effects can include posted customer transactions, updated open balances, settlement records, credit memos, refund liabilities, revenue recognition entries, commissions, rebates, collection activity, and reporting updates. Common blockers include missing posting setup, inactive customers, closed periods, unmatched payments, incomplete tax setup, invalid dimensions, security restrictions, workflow holds, or source transactions that are not in a billable or refundable state. Analysts should listen for differences in approval ownership, payment and refund channels, invoice source systems, legal-entity scope, settlement policy, integration handoffs, and how exceptions are researched before they affect customer balances.

Test cases:

- `65.50.010.300.100.100` Validate set customer credit limits for a group of customers — Prerequisites/setup: Confirm that the relevant legal entity, customer account, source transaction, posting setup, tax setup, payment method, financial dimensions, user security, and prerequisite status are available before validating set customer credit limits for a group of customers. Use representative receivables data for Set customer credit limits for a group of customers in Dynamics 365 Finance and record environment-specific invoice numbers, customer accounts, payment references, journals, projects, service orders, or channel transactions in the variable reference or test data notes. The test should confirm that the user can complete the process in Finance, System administration, System administration > Workspaces > Data management, that required values and policy controls are enforced, and that the expected customer balance, invoice, payment, credit, refund, settlement, revenue, rebate, or reporting outcome is produced. Level 7 executable steps are pending form and action validation, so this parent Test case should not be treated as a complete click-by-click script until the product surface is confirmed.

### Set customer credit limits for a group of customers in Dynamics 365 Business Central (65.50.010.301)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: System administration
- Products: Business Central
- Menu path: System administration > Workspaces > Data management
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-assess-customer-credit-risk

Your organization might have customers that have more than one location or account with your business. Alternatively, you might do business with the same customer in more than one legal entity. In these scenarios, it's rarely enough to define a credit limit on an individual account, when the same customer is captured as an account more than once in Dynamics 365.

#### Manage Set customer credit limits for a group of customers (65.50.010.301.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: System administration
- Products: Business Central
- Menu path: System administration > Workspaces > Data management
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-overview

This system process is used to manage Set customer credit limits for a group of customers as part of  in the Manage credit and collections area of Order to cash. It is typically performed after the related order, invoice, payment, credit, rebate, subscription, service, project, or settlement prerequisite is available and before the accounting, customer balance, or downstream reporting outcome is finalized. The Business Central finance or sales user works in Business Central, System administration, System administration > Workspaces > Data management to prepare, review, create, process, or validate the transaction according to the organization's policy. Key data usually includes customer account, invoice or transaction reference, amount, currency, dates, payment method, posting profile, tax and financial dimensions, reason codes, settlement marks, approval status, or source-system identifiers depending on the scenario. For example, an organization might use this process to manage set customer credit limits for a group of customers for a customer invoice, customer payment, project invoice, service order, commerce transaction, or receivables adjustment. Downstream effects can include posted customer transactions, updated open balances, settlement records, credit memos, refund liabilities, revenue recognition entries, commissions, rebates, collection activity, and reporting updates. Common blockers include missing posting setup, inactive customers, closed periods, unmatched payments, incomplete tax setup, invalid dimensions, security restrictions, workflow holds, or source transactions that are not in a billable or refundable state. Analysts should listen for differences in approval ownership, payment and refund channels, invoice source systems, legal-entity scope, settlement policy, integration handoffs, and how exceptions are researched before they affect customer balances.

Test cases:

- `65.50.010.301.100.100` Validate set customer credit limits for a group of customers — Prerequisites/setup: Confirm that the relevant legal entity, customer account, source transaction, posting setup, tax setup, payment method, financial dimensions, user security, and prerequisite status are available before validating set customer credit limits for a group of customers. Use representative receivables data for Set customer credit limits for a group of customers in Dynamics 365 Business Central and record environment-specific invoice numbers, customer accounts, payment references, journals, projects, service orders, or channel transactions in the variable reference or test data notes. The test should confirm that the user can complete the process in Business Central, System administration, System administration > Workspaces > Data management, that required values and policy controls are enforced, and that the expected customer balance, invoice, payment, credit, refund, settlement, revenue, rebate, or reporting outcome is produced. Level 7 executable steps are pending form and action validation, so this parent Test case should not be treated as a complete click-by-click script until the product surface is confirmed.

### Use check holds to manage limits for check payments in Dynamics 365 Commerce (65.50.010.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Channels > Online stores
- Functional area: Functional areas > Customer experience > Contact center > Order management
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-assess-customer-credit-risk

This scenario covers Use check holds to manage limits for check payments in Dynamics 365 Commerce within Order to cash. It captures the business flow, product context, and expected controls before the transaction moves to downstream processing, exception management, invoicing, or reporting.

#### Use check holds to manage limits for check payments (65.50.010.400.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Channels > Online stores
- Functional area: Functional areas > Customer experience > Contact center > Order management
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-overview

This system process is used to use check holds to manage limits for check payments as part of  in the Manage credit and collections area of Order to cash. It is typically performed after the related order, invoice, payment, credit, rebate, subscription, service, project, or settlement prerequisite is available and before the accounting, customer balance, or downstream reporting outcome is finalized. The commerce operations or store operations user works in Commerce, Retail, Retail and Commerce > Channels > Online stores to prepare, review, create, process, or validate the transaction according to the organization's policy. Key data usually includes customer account, invoice or transaction reference, amount, currency, dates, payment method, posting profile, tax and financial dimensions, reason codes, settlement marks, approval status, or source-system identifiers depending on the scenario. For example, an organization might use this process to manage check holds to manage limits for check payments for a customer invoice, customer payment, project invoice, service order, commerce transaction, or receivables adjustment. Downstream effects can include posted customer transactions, updated open balances, settlement records, credit memos, refund liabilities, revenue recognition entries, commissions, rebates, collection activity, and reporting updates. Common blockers include missing posting setup, inactive customers, closed periods, unmatched payments, incomplete tax setup, invalid dimensions, security restrictions, workflow holds, or source transactions that are not in a billable or refundable state. Analysts should listen for differences in approval ownership, payment and refund channels, invoice source systems, legal-entity scope, settlement policy, integration handoffs, and how exceptions are researched before they affect customer balances.

Test cases:

- `65.50.010.400.100.100` Validate check holds to manage limits for check payments — Prerequisites/setup: Confirm that the relevant legal entity, customer account, source transaction, posting setup, tax setup, payment method, financial dimensions, user security, and prerequisite status are available before validating check holds to manage limits for check payments. Use representative receivables data for Use check holds to manage limits for check payments in Dynamics 365 Commerce and record environment-specific invoice numbers, customer accounts, payment references, journals, projects, service orders, or channel transactions in the variable reference or test data notes. The test should confirm that the user can complete the process in Commerce, Retail, Retail and Commerce > Channels > Online stores, that required values and policy controls are enforced, and that the expected customer balance, invoice, payment, credit, refund, settlement, revenue, rebate, or reporting outcome is produced. Level 7 executable steps are pending form and action validation, so this parent Test case should not be treated as a complete click-by-click script until the product surface is confirmed.

### Use the credit limit workbench to manage credit for call center orders in Dynamics 365 Commerce (65.50.010.500)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Module: System administration
- Products: Commerce
- Menu path: System administration > Workspaces > Data management
- Functional area: Functional areas > Customer experience > Contact center > Order management
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-assess-customer-credit-risk

The credit limit workbench outlines which situations will prevent a sales order or free text invoice from being processed when the customer balance exceeds the limits defined. This feature does not work in conjunction with Project Invoices and Credit Holds.

#### Use the credit limit workbench to manage credit for call center orders (65.50.010.500.100)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: System administration
- Products: Commerce
- Menu path: System administration > Workspaces > Data management
- Functional area: Functional areas > Customer experience > Contact center > Order management
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-overview

This system process is used to use the credit limit workbench to manage credit for call center orders as part of  in the Manage credit and collections area of Order to cash. It is typically performed after the related order, invoice, payment, credit, rebate, subscription, service, project, or settlement prerequisite is available and before the accounting, customer balance, or downstream reporting outcome is finalized. The commerce operations or store operations user works in Commerce, System administration, System administration > Workspaces > Data management to prepare, review, create, process, or validate the transaction according to the organization's policy. Key data usually includes customer account, invoice or transaction reference, amount, currency, dates, payment method, posting profile, tax and financial dimensions, reason codes, settlement marks, approval status, or source-system identifiers depending on the scenario. For example, an organization might use this process to manage the credit limit workbench to manage credit for call center orders for a customer invoice, customer payment, project invoice, service order, commerce transaction, or receivables adjustment. Downstream effects can include posted customer transactions, updated open balances, settlement records, credit memos, refund liabilities, revenue recognition entries, commissions, rebates, collection activity, and reporting updates. Common blockers include missing posting setup, inactive customers, closed periods, unmatched payments, incomplete tax setup, invalid dimensions, security restrictions, workflow holds, or source transactions that are not in a billable or refundable state. Analysts should listen for differences in approval ownership, payment and refund channels, invoice source systems, legal-entity scope, settlement policy, integration handoffs, and how exceptions are researched before they affect customer balances.

Test cases:

- `65.50.010.500.100.100` Validate the credit limit workbench to manage credit for call center orders — Prerequisites/setup: Confirm that the relevant legal entity, customer account, source transaction, posting setup, tax setup, payment method, financial dimensions, user security, and prerequisite status are available before validating the credit limit workbench to manage credit for call center orders. Use representative receivables data for Use the credit limit workbench to manage credit for call center orders in Dynamics 365 Commerce and record environment-specific invoice numbers, customer accounts, payment references, journals, projects, service orders, or channel transactions in the variable reference or test data notes. The test should confirm that the user can complete the process in Commerce, System administration, System administration > Workspaces > Data management, that required values and policy controls are enforced, and that the expected customer balance, invoice, payment, credit, refund, settlement, revenue, rebate, or reporting outcome is produced. Level 7 executable steps are pending form and action validation, so this parent Test case should not be treated as a complete click-by-click script until the product surface is confirmed.

## Manage customer holds (65.50.050.000)

- Work item type: Process
- Type: Governance
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.2.1.5 Review existing accounts
- Functional area: Business process catalog > Order to cash
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-manage-customer-holds

Manage customer holds governs the account-level blocking of a customer’s ability to transact—placing new orders, receiving shipments, or being invoiced—whenever risk, credit, or compliance conditions warrant a pause. The process standardizes when and how holds are applied, communicated, reviewed, and released so you can protect revenue, ensure policy and regulatory compliance, and minimize operational leakage across all channels. This process focuses on customer-level holds, not individual sales order holds.

### Use credit management blocking rules to place customers on hold automatically in Dynamics 365 Finance (65.50.050.100)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Credit management > Setup > Blocking rules; System administration > Workspaces > Data management
- Menu item: &mi=Display:CredManBlockExclusionRule
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-manage-customer-holds

#### Place customers on hold automatically with blocking rules (65.50.050.100.010)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Credit management > Setup > Blocking rules
- Menu item: &mi=Display:CredManBlockExclusionRule
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Use credit management blocking rules to place customers or orders on hold automatically based on days overdue, account status, exceeded credit limit, or exclusions. Configure the Days overdue, Account status, and exclusion tabs so the rule blocks qualifying transactions.

Test cases:

- `65.50.050.100.010.100` Create a blocking rule and confirm automatic hold — Prerequisites/setup: Credit management is enabled. Account statuses exist. The user has the Credit manager role.

#### Configure credit management account statuses in Dynamics 365 Finance (65.50.050.100.020)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Setup > Credit management setup > Account statuses
- Menu item: &mi=Display:CredManAccountStatusTable
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Configure and maintain Credit and collections > Setup > Credit management setup > Account statuses for the parent scenario.

Test cases:

- `65.50.050.100.020.100` Create credit management account status — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.050.100.020.200` View credit management account status — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.050.100.020.300` Update credit management account status — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.050.100.020.400` Delete credit management account status — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Use credit management blocking rules to place customers on hold automatically (65.50.050.100.100)

- Work item type: System process
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Menu path: System administration > Workspaces > Data management
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-overview

This system process is used to use credit management blocking rules to place customers on hold automatically as part of  in the Manage credit and collections area of Order to cash. It is typically performed after the related order, invoice, payment, credit, rebate, subscription, service, project, or settlement prerequisite is available and before the accounting, customer balance, or downstream reporting outcome is finalized. The accounts receivable or finance user works in Finance, System administration, System administration > Workspaces > Data management to prepare, review, create, process, or validate the transaction according to the organization's policy. Key data usually includes customer account, invoice or transaction reference, amount, currency, dates, payment method, posting profile, tax and financial dimensions, reason codes, settlement marks, approval status, or source-system identifiers depending on the scenario. For example, an organization might use this process to manage credit management blocking rules to place customers on hold automatically for a customer invoice, customer payment, project invoice, service order, commerce transaction, or receivables adjustment. Downstream effects can include posted customer transactions, updated open balances, settlement records, credit memos, refund liabilities, revenue recognition entries, commissions, rebates, collection activity, and reporting updates. Common blockers include missing posting setup, inactive customers, closed periods, unmatched payments, incomplete tax setup, invalid dimensions, security restrictions, workflow holds, or source transactions that are not in a billable or refundable state. Analysts should listen for differences in approval ownership, payment and refund channels, invoice source systems, legal-entity scope, settlement policy, integration handoffs, and how exceptions are researched before they affect customer balances.

Test cases:

- `65.50.050.100.100.100` Validate credit management blocking rules to place customers on hold automatically — Prerequisites/setup: Confirm that the relevant legal entity, customer account, source transaction, posting setup, tax setup, payment method, financial dimensions, user security, and prerequisite status are available before validating credit management blocking rules to place customers on hold automatically. Use representative receivables data for Use credit management blocking rules to place customers on hold automatically in Dynamics 365 Finance and record environment-specific invoice numbers, customer accounts, payment references, journals, projects, service orders, or channel transactions in the variable reference or test data notes. The test should confirm that the user can complete the process in Finance, System administration, System administration > Workspaces > Data management, that required values and policy controls are enforced, and that the expected customer balance, invoice, payment, credit, refund, settlement, revenue, rebate, or reporting outcome is produced. Level 7 executable steps are pending form and action validation, so this parent Test case should not be treated as a complete click-by-click script until the product surface is confirmed.

#### Create and maintain blocking rules in Dynamics 365 Finance (65.50.050.100.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Setup > Credit management setup > Blocking rules
- Menu item: &mi=Display:CredManBlockExclusionRule
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Start a blocking rule from the captured New action or invoke Delete for a selected captured-grid rule.

Test cases:

- `65.50.050.100.200.100` Start creating a blocking rule — Invoke the captured New action and stop at the uncaptured tab-specific continuation.
- `65.50.050.100.200.200` Reach the delete boundary for a blocking rule — Select an existing rule and invoke the exact captured Delete action.

### Manually place a customer on hold in Dynamics 365 Finance (65.50.050.200)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Module: Accounts receivable
- Products: Finance
- Menu path: Accounts receivable > Customers > All customers; Credit and collections > Customers > All customers > Invoicing and delivery / account status
- Menu item: &mi=Display:CustTableListPage
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-manage-customer-holds; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/collections-credit-accounts-receivable; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/copy-customer; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/credit-card-authorizations; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/sepa-direct-debit-overview; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/assign-free-text-invoice-template-customer; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/create-direct-debit-mandate-customer; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/create-write-off-journal-customer; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/export-letter-credit; https://learn.microsoft.com/dynamics365/finance/localizations/brazil/latam-bra-nfe-certs; https://learn.microsoft.com/dynamics365/finance/localizations/brazil/latam-bra-tax-attributes; https://learn.microsoft.com/dynamics365/finance/localizations/china/set-up-basic-tax-integration-profile-china; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/assign-payment-slip-format-customer-account; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/set-up-customer-accounts-oioubl-electronic-invoicing; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-compensation-customer-vendor-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-entry-certificates; https://learn.microsoft.com/dynamics365/finance/localizations/europe/eur-00012-issue-eu-entry-certificate; https://learn.microsoft.com/dynamics365/finance/localizations/europe/set-up-bank-accounts-iso20022-direct-debits; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-details; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-experience; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-preparation; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-establishments-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-registration-numbers-setup-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00003-naf-codes-siret-numbers; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00004-update-method-payment-customer; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/mx-00007-customer-registration-ids-other-information; https://learn.microsoft.com/dynamics365/finance/localizations/japan/set-up-customer-sales-order-target-consolidated-invoice; https://learn.microsoft.com/dynamics365/finance/localizations/japan/settle-customer-consolidated-invoices-settle-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/norway/no-00002-customer-payment-based-payment-id; https://learn.microsoft.com/dynamics365/finance/localizations/norway/no-00003-customer-vendor-payment-formats; https://learn.microsoft.com/dynamics365/finance/localizations/spain/emea-esp-no-one-time-customer-for-project-contracts; https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/gb-00009-credit-note-settlement-discount; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/create-assign-trading-partner-code-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/trace-item-or-raw-material; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/shelf-life; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/create-edit-sales-quotations; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/set-up-sales-commission-rules; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/trade-agreement-export-posted-lines; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/small-parcel-shipping

Credit and collections Setup Credit management setup Account statuses We can create account statuses to identify the credit standing of a customer account. We can define a status and its effect on the invoicing and delivery on-hold processes. Account statuses can also be used to determine blocking rules for a customer Pay attention to the Invoice and delivery on hold field.

#### Manually place a customer on hold (65.50.050.200.010)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Customers > All customers > Invoicing and delivery / account status
- Menu item: &mi=Display:CustTableListPage
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/collections-credit-accounts-receivable; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/copy-customer; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/credit-card-authorizations; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/sepa-direct-debit-overview; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/assign-free-text-invoice-template-customer; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/create-direct-debit-mandate-customer; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/create-write-off-journal-customer; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/export-letter-credit; https://learn.microsoft.com/dynamics365/finance/localizations/brazil/latam-bra-nfe-certs; https://learn.microsoft.com/dynamics365/finance/localizations/brazil/latam-bra-tax-attributes; https://learn.microsoft.com/dynamics365/finance/localizations/china/set-up-basic-tax-integration-profile-china; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/assign-payment-slip-format-customer-account; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/set-up-customer-accounts-oioubl-electronic-invoicing; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-compensation-customer-vendor-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-entry-certificates; https://learn.microsoft.com/dynamics365/finance/localizations/europe/eur-00012-issue-eu-entry-certificate; https://learn.microsoft.com/dynamics365/finance/localizations/europe/set-up-bank-accounts-iso20022-direct-debits; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-details; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-experience; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-preparation; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-establishments-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-registration-numbers-setup-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00003-naf-codes-siret-numbers; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00004-update-method-payment-customer; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/mx-00007-customer-registration-ids-other-information; https://learn.microsoft.com/dynamics365/finance/localizations/japan/set-up-customer-sales-order-target-consolidated-invoice; https://learn.microsoft.com/dynamics365/finance/localizations/japan/settle-customer-consolidated-invoices-settle-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/norway/no-00002-customer-payment-based-payment-id; https://learn.microsoft.com/dynamics365/finance/localizations/norway/no-00003-customer-vendor-payment-formats; https://learn.microsoft.com/dynamics365/finance/localizations/spain/emea-esp-no-one-time-customer-for-project-contracts; https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/gb-00009-credit-note-settlement-discount; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/create-assign-trading-partner-code-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/trace-item-or-raw-material; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/shelf-life; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/create-edit-sales-quotations; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/set-up-sales-commission-rules; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/trade-agreement-export-posted-lines; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/small-parcel-shipping

Manually place a customer on hold to stop invoicing, delivery, or all activity. From the customer record, set the credit management account status or the invoicing/delivery hold so downstream order and invoice processing is blocked until released.

Test cases:

- `65.50.050.200.010.100` Place a customer on hold and confirm the block — Prerequisites/setup: A customer with open activity exists. The user has the Credit and collections manager role.

#### Manage Manually place a customer on hold (65.50.050.200.100)

- Work item type: System process
- Status: 40 - Published
- Module: Accounts receivable
- Products: Finance
- Menu path: Accounts receivable > Customers > All customers
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-overview

This system process is used to manage Manually place a customer on hold as part of  in the Manage credit and collections area of Order to cash. It is typically performed after the related order, invoice, payment, credit, rebate, subscription, service, project, or settlement prerequisite is available and before the accounting, customer balance, or downstream reporting outcome is finalized. The order to cash business user works in Finance, Accounts receivable, Accounts receivable > Customers > All customers to prepare, review, create, process, or validate the transaction according to the organization's policy. Key data usually includes customer account, invoice or transaction reference, amount, currency, dates, payment method, posting profile, tax and financial dimensions, reason codes, settlement marks, approval status, or source-system identifiers depending on the scenario. For example, an organization might use this process to manage manually place a customer on hold for a customer invoice, customer payment, project invoice, service order, commerce transaction, or receivables adjustment. Downstream effects can include posted customer transactions, updated open balances, settlement records, credit memos, refund liabilities, revenue recognition entries, commissions, rebates, collection activity, and reporting updates. Common blockers include missing posting setup, inactive customers, closed periods, unmatched payments, incomplete tax setup, invalid dimensions, security restrictions, workflow holds, or source transactions that are not in a billable or refundable state. Analysts should listen for differences in approval ownership, payment and refund channels, invoice source systems, legal-entity scope, settlement policy, integration handoffs, and how exceptions are researched before they affect customer balances.

Test cases:

- `65.50.050.200.100.100` Validate manually place a customer on hold — Prerequisites/setup: Confirm that the relevant legal entity, customer account, source transaction, posting setup, tax setup, payment method, financial dimensions, user security, and prerequisite status are available before validating manually place a customer on hold. Use representative receivables data for Manually place a customer on hold in Dynamics 365 Finance and record environment-specific invoice numbers, customer accounts, payment references, journals, projects, service orders, or channel transactions in the variable reference or test data notes. The test should confirm that the user can complete the process in Finance, Accounts receivable, Accounts receivable > Customers > All customers, that required values and policy controls are enforced, and that the expected customer balance, invoice, payment, credit, refund, settlement, revenue, rebate, or reporting outcome is produced. Level 7 executable steps are pending form and action validation, so this parent Test case should not be treated as a complete click-by-click script until the product surface is confirmed.

### Basic - just change the status in Dynamics 365 Business Central (65.50.050.201)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Module: Sales
- Products: Business Central
- Menu path: Business Central > Sales > Sales Orders
- Functional area: Functional areas > Customer experience > Sales execution > Order entry
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-manage-customer-holds

Can be completed in customer card - set status to blocked.

#### Manage Basic - just change the status (65.50.050.201.100)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: Sales
- Products: Business Central
- Menu path: Business Central > Sales > Sales Orders
- Functional area: Functional areas > Customer experience > Sales execution > Order entry
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-overview

This system process is used to manage Basic - just change the status as part of  in the Manage credit and collections area of Order to cash. It is typically performed after the related order, invoice, payment, credit, rebate, subscription, service, project, or settlement prerequisite is available and before the accounting, customer balance, or downstream reporting outcome is finalized. The Business Central finance or sales user works in Business Central, Sales, Business Central > Sales > Sales Orders to prepare, review, create, process, or validate the transaction according to the organization's policy. Key data usually includes customer account, invoice or transaction reference, amount, currency, dates, payment method, posting profile, tax and financial dimensions, reason codes, settlement marks, approval status, or source-system identifiers depending on the scenario. For example, an organization might use this process to manage basic - just change the status for a customer invoice, customer payment, project invoice, service order, commerce transaction, or receivables adjustment. Downstream effects can include posted customer transactions, updated open balances, settlement records, credit memos, refund liabilities, revenue recognition entries, commissions, rebates, collection activity, and reporting updates. Common blockers include missing posting setup, inactive customers, closed periods, unmatched payments, incomplete tax setup, invalid dimensions, security restrictions, workflow holds, or source transactions that are not in a billable or refundable state. Analysts should listen for differences in approval ownership, payment and refund channels, invoice source systems, legal-entity scope, settlement policy, integration handoffs, and how exceptions are researched before they affect customer balances.

Test cases:

- `65.50.050.201.100.100` Validate basic - just change the status — Prerequisites/setup: Confirm that the relevant legal entity, customer account, source transaction, posting setup, tax setup, payment method, financial dimensions, user security, and prerequisite status are available before validating basic - just change the status. Use representative receivables data for Basic - just change the status in Dynamics 365 Business Central and record environment-specific invoice numbers, customer accounts, payment references, journals, projects, service orders, or channel transactions in the variable reference or test data notes. The test should confirm that the user can complete the process in Business Central, Sales, Business Central > Sales > Sales Orders, that required values and policy controls are enforced, and that the expected customer balance, invoice, payment, credit, refund, settlement, revenue, rebate, or reporting outcome is produced. Level 7 executable steps are pending form and action validation, so this parent Test case should not be treated as a complete click-by-click script until the product surface is confirmed.

## Monitor customer credit (65.50.060.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.2.1.5 Review existing accounts
- Functional area: Business process catalog > Order to cash
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-monitor-customer-credit

This process monitors ongoing customer credit exposure after credit has been granted, ensuring timely collections, proactive risk mitigation, and adherence to credit and collections policies. This process includes aging analysis, automated dunning (collection letters), handling returned/NSF payments, managing holds, and using Copilot/agent capabilities to prioritize outreach and accelerate cash collection.

### Create collection letters in mass in Dynamics 365 Finance (65.50.060.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Collection letters > Create collection letters; The batch dialog opens.
- Menu item: &mi=Action:CustCollectionLetterCreate; Credit and collections > Collection letters > Create collection letters
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: d6689987c5545v0

#### Configure collection letter sequences in Dynamics 365 Finance (65.50.060.100.040)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Collection letter > Set up collection letter sequence
- Menu item: &mi=Display:CollectionLetterCourse
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/finance/accounts-receivable/accounts-receivables-set-up-overview; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/create-collection-letter-sequence

Configure and maintain Credit and collections > Collection letter > Set up collection letter sequence for the parent scenario.

Test cases:

- `65.50.060.100.040.100` Create collection letter sequence — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.060.100.040.200` View collection letter sequence — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.060.100.040.300` Update collection letter sequence — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.060.100.040.400` Delete collection letter sequence — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.060.100.040.500` Add collection letter code to collection letter sequence — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.060.100.040.600` Remove collection letter code from collection letter sequence — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.060.100.040.700` Maintain collection letter translations — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Configure customer aging period definitions in Dynamics 365 Finance (65.50.060.100.050)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Setup > Aging period definitions
- Menu item: &mi=Display:CustReportInterval
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/finance/accounts-receivable/accounts-receivables-set-up-overview; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/review-collections-information; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/set-up-accounts-receivable-aging-information

Configure and maintain Credit and collections > Setup > Aging period definitions for the parent scenario.

Test cases:

- `65.50.060.100.050.100` View customer aging period definition — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Configure collection letter sequences in Dynamics 365 Finance (65.50.060.100.060)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Setup > Set up collection letter sequence
- Menu item: &mi=Display:CollectionLetterCourse1
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Configure and maintain Credit and collections > Setup > Set up collection letter sequence for the parent scenario.

Test cases:

- `65.50.060.100.060.100` Create collection letter sequence — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.060.100.060.200` View collection letter sequence — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.060.100.060.300` Update collection letter sequence — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.060.100.060.400` Delete collection letter sequence — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.060.100.060.500` Add collection letter line — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.060.100.060.600` Remove collection letter line — Test type: Named action. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.060.100.060.700` Maintain collection letter translations — Test type: Named action. Starts from the Dynamics 365 home page; each step is one click.

#### Create collection letters in mass (65.50.060.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Collection letters > Create collection letters; The batch dialog opens.
- Menu item: &mi=Action:CustCollectionLetterCreate; Credit and collections > Collection letters > Create collection letters
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-overview

From Credit and collections > Collection letters > Create collection letters, run the 'Creation of collection letter' batch: choose the transaction scope (Invoice, Credit note, Payment, Interest), the collection letter level, the posting profile, and a customer filter, then run (optionally as a batch).

Test cases:

- `65.50.060.100.100.010` Run mass collection letter creation — Prerequisites/setup: Confirm that the relevant legal entity, customer account, source transaction, posting setup, tax setup, payment method, financial dimensions, user security, and prerequisite status are available before validating collection letters in mass. Use representative receivables data for Create collection letters in mass in Dynamics 365 Finance and record environment-specific invoice numbers, customer accounts, payment references, journals, projects, service orders, or channel transactions in the variable reference or test data notes. The test should confirm that the user can complete the process in Finance, Accounts receivable, Accounts receivable > Customers > All customers, that required values and policy controls are enforced, and that the expected customer balance, invoice, payment, credit, refund, settlement, revenue, rebate, or reporting outcome is produced. Level 7 executable steps are pending form and action validation, so this parent Test case should not be treated as a complete click-by-click script until the product surface is confirmed.
- `65.50.060.100.100.100` Validate collection letters in mass — Prerequisites/setup: Confirm that the relevant legal entity, customer account, source transaction, posting setup, tax setup, payment method, financial dimensions, user security, and prerequisite status are available before validating collection letters in mass. Use representative receivables data for Create collection letters in mass in Dynamics 365 Finance and record environment-specific invoice numbers, customer accounts, payment references, journals, projects, service orders, or channel transactions in the variable reference or test data notes. The test should confirm that the user can complete the process in Finance, Accounts receivable, Accounts receivable > Customers > All customers, that required values and policy controls are enforced, and that the expected customer balance, invoice, payment, credit, refund, settlement, revenue, rebate, or reporting outcome is produced. Level 7 executable steps are pending form and action validation, so this parent Test case should not be treated as a complete click-by-click script until the product surface is confirmed.

#### Create and maintain collection letter sequences in Dynamics 365 Finance (65.50.060.100.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Setup > Set up collection letter sequence
- Menu item: &mi=Display:CollectionLetterCourse1
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Create a collection letter sequence from captured header fields or invoke Delete for an existing sequence.

Test cases:

- `65.50.060.100.200.100` Create a collection letter sequence — Use New, the captured header fields, and Save.
- `65.50.060.100.200.200` Reach the delete boundary for a collection letter sequence — Invoke Delete for the supplied sequence and stop before confirmation.

#### Maintain collection letter steps in Dynamics 365 Finance (65.50.060.100.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Setup > Set up collection letter sequence
- Menu item: &mi=Display:CollectionLetterCourse1
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Add or remove collection letter lines using the captured Overview grid controls.

Test cases:

- `65.50.060.100.300.100` Add a collection letter step — Use the captured Overview grid, Add, exact line fields, and Save.
- `65.50.060.100.300.200` Reach the remove boundary for a collection letter step — Invoke Remove for the supplied line and stop at the evidence boundary.

#### Open collection letter translations in Dynamics 365 Finance (65.50.060.100.400)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Setup > Set up collection letter sequence
- Menu item: &mi=Display:CollectionLetterCourse1
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Invoke the captured Translations action for a selected collection letter line.

Test cases:

- `65.50.060.100.400.100` Open collection letter translations — Invoke Translations for the supplied line and stop at the uncaptured surface.

### Create collection letters in mass in Dynamics 365 Business Central (65.50.060.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Sales
- Products: Business Central
- Menu path: Business Central > Sales > Sales Orders
- Functional area: Functional areas > Customer experience > Sales execution > Order entry
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-monitor-customer-credit

use the reminders functionality to generate collection letters in bulk. You can define reminder levels, fees, and conditions. The run the reminder to process to create letters for all overdue customers.

#### Create collection letters in mass (65.50.060.101.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Sales
- Products: Business Central
- Menu path: Business Central > Sales > Sales Orders
- Functional area: Functional areas > Customer experience > Sales execution > Order entry
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-overview

This system process is used to create collection letters in mass as part of  in the Manage credit and collections area of Order to cash. It is typically performed after the related order, invoice, payment, credit, rebate, subscription, service, project, or settlement prerequisite is available and before the accounting, customer balance, or downstream reporting outcome is finalized. The Business Central finance or sales user works in Business Central, Sales, Business Central > Sales > Sales Orders to prepare, review, create, process, or validate the transaction according to the organization's policy. Key data usually includes customer account, invoice or transaction reference, amount, currency, dates, payment method, posting profile, tax and financial dimensions, reason codes, settlement marks, approval status, or source-system identifiers depending on the scenario. For example, an organization might use this process to manage collection letters in mass for a customer invoice, customer payment, project invoice, service order, commerce transaction, or receivables adjustment. Downstream effects can include posted customer transactions, updated open balances, settlement records, credit memos, refund liabilities, revenue recognition entries, commissions, rebates, collection activity, and reporting updates. Common blockers include missing posting setup, inactive customers, closed periods, unmatched payments, incomplete tax setup, invalid dimensions, security restrictions, workflow holds, or source transactions that are not in a billable or refundable state. Analysts should listen for differences in approval ownership, payment and refund channels, invoice source systems, legal-entity scope, settlement policy, integration handoffs, and how exceptions are researched before they affect customer balances.

Test cases:

- `65.50.060.101.100.100` Validate collection letters in mass — Prerequisites/setup: Confirm that the relevant legal entity, customer account, source transaction, posting setup, tax setup, payment method, financial dimensions, user security, and prerequisite status are available before validating collection letters in mass. Use representative receivables data for Create collection letters in mass in Dynamics 365 Business Central and record environment-specific invoice numbers, customer accounts, payment references, journals, projects, service orders, or channel transactions in the variable reference or test data notes. The test should confirm that the user can complete the process in Business Central, Sales, Business Central > Sales > Sales Orders, that required values and policy controls are enforced, and that the expected customer balance, invoice, payment, credit, refund, settlement, revenue, rebate, or reporting outcome is produced. Level 7 executable steps are pending form and action validation, so this parent Test case should not be treated as a complete click-by-click script until the product surface is confirmed.

### Manually create a collection letter for one account in Dynamics 365 Finance (65.50.060.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Accounts receivable > Customers > All customers; Credit and collections > Collections > Collections coordinator > (customer) Collect > Collection letter
- Menu item: &mi=Display:CustCollectionsCoordinatorWorkspaceLanding
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-monitor-customer-credit

Manual collection letters can be generated from the Credit and Collections module. The ability to manually generate these collection letters provides flexibility on how the Company would like to run their collections. Automated collection letters, manual collection letters or a combination of both provide many options on how collection letters are generated and sent to customers.

#### Manually create a collection letter for one account (65.50.060.200.010)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Collections > Collections coordinator > (customer) Collect > Collection letter
- Menu item: &mi=Display:CustCollectionsCoordinatorWorkspaceLanding
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Manually create a collection letter for a single customer from the Collections coordinator workspace. Select the overdue customer, review aging buckets (Current, 30/60/90/180+) and credit available, and issue a collection letter at the appropriate sequence level.

Test cases:

- `65.50.060.200.010.100` Create and post a collection letter for one customer — Prerequisites/setup: The customer has overdue transactions and aged balances (run Age customer balances first). Collection letter sequence (CollectionLetterCourse) is configured.

#### Manage Manually create a collection letter for one account (65.50.060.200.100)

- Work item type: System process
- Status: 40 - Published
- Module: Accounts receivable
- Products: Finance
- Menu path: Accounts receivable > Customers > All customers
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-overview

This system process is used to manage Manually create a collection letter for one account as part of  in the Manage credit and collections area of Order to cash. It is typically performed after the related order, invoice, payment, credit, rebate, subscription, service, project, or settlement prerequisite is available and before the accounting, customer balance, or downstream reporting outcome is finalized. The order to cash business user works in Finance, Accounts receivable, Accounts receivable > Customers > All customers to prepare, review, create, process, or validate the transaction according to the organization's policy. Key data usually includes customer account, invoice or transaction reference, amount, currency, dates, payment method, posting profile, tax and financial dimensions, reason codes, settlement marks, approval status, or source-system identifiers depending on the scenario. For example, an organization might use this process to manage manually create a collection letter for one account for a customer invoice, customer payment, project invoice, service order, commerce transaction, or receivables adjustment. Downstream effects can include posted customer transactions, updated open balances, settlement records, credit memos, refund liabilities, revenue recognition entries, commissions, rebates, collection activity, and reporting updates. Common blockers include missing posting setup, inactive customers, closed periods, unmatched payments, incomplete tax setup, invalid dimensions, security restrictions, workflow holds, or source transactions that are not in a billable or refundable state. Analysts should listen for differences in approval ownership, payment and refund channels, invoice source systems, legal-entity scope, settlement policy, integration handoffs, and how exceptions are researched before they affect customer balances.

Test cases:

- `65.50.060.200.100.100` Validate manually create a collection letter for one account — Prerequisites/setup: Confirm that the relevant legal entity, customer account, source transaction, posting setup, tax setup, payment method, financial dimensions, user security, and prerequisite status are available before validating manually create a collection letter for one account. Use representative receivables data for Manually create a collection letter for one account in Dynamics 365 Finance and record environment-specific invoice numbers, customer accounts, payment references, journals, projects, service orders, or channel transactions in the variable reference or test data notes. The test should confirm that the user can complete the process in Finance, Accounts receivable, Accounts receivable > Customers > All customers, that required values and policy controls are enforced, and that the expected customer balance, invoice, payment, credit, refund, settlement, revenue, rebate, or reporting outcome is produced. Level 7 executable steps are pending form and action validation, so this parent Test case should not be treated as a complete click-by-click script until the product surface is confirmed.

### Manually create a collection letter for one account in Dynamics 365 Business Central (65.50.060.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Sales
- Products: Business Central
- Menu path: Business Central > Sales > Sales Orders
- Functional area: Functional areas > Customer experience > Sales execution > Order entry
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-monitor-customer-credit

manually select the customer and create a single reminder.

#### Manage Manually create a collection letter for one account (65.50.060.201.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Sales
- Products: Business Central
- Menu path: Business Central > Sales > Sales Orders
- Functional area: Functional areas > Customer experience > Sales execution > Order entry
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-overview

This system process is used to manage Manually create a collection letter for one account as part of  in the Manage credit and collections area of Order to cash. It is typically performed after the related order, invoice, payment, credit, rebate, subscription, service, project, or settlement prerequisite is available and before the accounting, customer balance, or downstream reporting outcome is finalized. The Business Central finance or sales user works in Business Central, Sales, Business Central > Sales > Sales Orders to prepare, review, create, process, or validate the transaction according to the organization's policy. Key data usually includes customer account, invoice or transaction reference, amount, currency, dates, payment method, posting profile, tax and financial dimensions, reason codes, settlement marks, approval status, or source-system identifiers depending on the scenario. For example, an organization might use this process to manage manually create a collection letter for one account for a customer invoice, customer payment, project invoice, service order, commerce transaction, or receivables adjustment. Downstream effects can include posted customer transactions, updated open balances, settlement records, credit memos, refund liabilities, revenue recognition entries, commissions, rebates, collection activity, and reporting updates. Common blockers include missing posting setup, inactive customers, closed periods, unmatched payments, incomplete tax setup, invalid dimensions, security restrictions, workflow holds, or source transactions that are not in a billable or refundable state. Analysts should listen for differences in approval ownership, payment and refund channels, invoice source systems, legal-entity scope, settlement policy, integration handoffs, and how exceptions are researched before they affect customer balances.

Test cases:

- `65.50.060.201.100.100` Validate manually create a collection letter for one account — Prerequisites/setup: Confirm that the relevant legal entity, customer account, source transaction, posting setup, tax setup, payment method, financial dimensions, user security, and prerequisite status are available before validating manually create a collection letter for one account. Use representative receivables data for Manually create a collection letter for one account in Dynamics 365 Business Central and record environment-specific invoice numbers, customer accounts, payment references, journals, projects, service orders, or channel transactions in the variable reference or test data notes. The test should confirm that the user can complete the process in Business Central, Sales, Business Central > Sales > Sales Orders, that required values and policy controls are enforced, and that the expected customer balance, invoice, payment, credit, refund, settlement, revenue, rebate, or reporting outcome is produced. Level 7 executable steps are pending form and action validation, so this parent Test case should not be treated as a complete click-by-click script until the product surface is confirmed.

### Use collection automation in Dynamics 365 Finance (65.50.060.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Accounts receivable > Customers > All customers; Credit and collections > Setup > Collections process setup
- Menu item: &mi=Display:CustAutomationStrategySetup
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-monitor-customer-credit

Automations can be setup in the Credit and Collections module which identify customer invoices that may require an email reminder, collection activity or collection letter to be sent to the customer.

#### Configure collections agents in Dynamics 365 Finance (65.50.060.300.020)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Setup > Collections agents
- Menu item: &mi=Display:CustCollectionsAgent
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/finance/accounts-receivable/accounts-receivables-set-up-overview; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/collections-credit-accounts-receivable; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/review-collections-information

Configure and maintain Credit and collections > Setup > Collections agents for the parent scenario.

Test cases:

- `65.50.060.300.020.100` Create collections agent — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.060.300.020.200` View collections agent — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.060.300.020.300` Update collections agent — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.060.300.020.400` Delete collections agent — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.060.300.020.500` Add an approved customer pool to an existing collections agent — Select the exact existing Agent @agent in @dataAreaId, open its Collections agent pools and use the existing Add to assign only approved @poolId and @defaultPool. Preserve Allow agent to view all customer pools and unrelated memberships; retain the existing operation-specific Save/read-back contract. This is not a second Agent Create.
- `65.50.060.300.020.600` Remove customer pool from collections agent — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Use collection automation (65.50.060.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Setup > Collections process setup
- Menu item: &mi=Display:CustAutomationStrategySetup
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-overview

Use collection automation (Collections process setup) to define automated collections strategies that assign customers to processes, run process simulation, and drive collection activities without manual letter-by-letter handling.

Test cases:

- `65.50.060.300.100.010` Configure a collections automation process and simulate — Prerequisites/setup: Collections automation feature is enabled. Customer pools and aging are available. The user has the Collections manager role.
- `65.50.060.300.100.100` Validate collection automation — Prerequisites/setup: Confirm that the relevant legal entity, customer account, source transaction, posting setup, tax setup, payment method, financial dimensions, user security, and prerequisite status are available before validating collection automation. Use representative receivables data for Use collection automation in Dynamics 365 Finance and record environment-specific invoice numbers, customer accounts, payment references, journals, projects, service orders, or channel transactions in the variable reference or test data notes. The test should confirm that the user can complete the process in Finance, Accounts receivable, Accounts receivable > Customers > All customers, that required values and policy controls are enforced, and that the expected customer balance, invoice, payment, credit, refund, settlement, revenue, rebate, or reporting outcome is produced. Level 7 executable steps are pending form and action validation, so this parent Test case should not be treated as a complete click-by-click script until the product surface is confirmed.

#### Define collections processes in Dynamics 365 Finance (65.50.060.300.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Setup > Collections process setup
- Menu item: &mi=Display:CustAutomationStrategySetup
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Use the captured New action to start a collections-process definition.

Test cases:

- `65.50.060.300.200.100` Start creating a collections process — Click **New** and stop because no editable fields are captured.

#### Create and configure post recurring invoice in Dynamics 365 Finance (65.50.060.300.210)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Accounts receivable
- Products: Finance
- Menu path: Accounts receivable > Invoices > Recurring invoices > Post recurring invoices
- Menu item: CustRecurrenceInvoiceGroup
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Use the captured Post recurring invoices surface to create and configure post recurring invoice in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `65.50.060.300.210.100` View post recurring invoice — Prerequisite: open the cached Post recurring invoices page and perform one profile-supported objective: View post recurring invoice. Do not infer continuation beyond captured controls.
- `65.50.060.300.210.200` Post — Prerequisite: open the cached Post recurring invoices page and perform one profile-supported objective: Post. Do not infer continuation beyond captured controls.
- `65.50.060.300.210.300` Totals — Prerequisite: open the cached Post recurring invoices page and perform one profile-supported objective: Totals. Do not infer continuation beyond captured controls.
- `65.50.060.300.210.400` Validate — Prerequisite: open the cached Post recurring invoices page and perform one profile-supported objective: Validate. Do not infer continuation beyond captured controls.
- `65.50.060.300.210.500` Post and transfer — Prerequisite: open the cached Post recurring invoices page and perform one profile-supported objective: Post and transfer. Do not infer continuation beyond captured controls.

#### Create and configure process automation in Dynamics 365 Finance (65.50.060.300.220)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Accounts receivable
- Products: Finance
- Menu path: Accounts receivable > Payments > Netting > Process automations
- Menu item: CustVendNettingAutomationScheduleSeries
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Use the captured Process automations surface to create and configure process automation in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `65.50.060.300.220.100` Create process automation — Prerequisite: open the cached Process automations page and perform one profile-supported objective: Create process automation. Do not infer continuation beyond captured controls.
- `65.50.060.300.220.200` Initialize process automations — Prerequisite: open the cached Process automations page and perform one profile-supported objective: Initialize process automations. Do not infer continuation beyond captured controls.
- `65.50.060.300.220.300` Create occurrence — Prerequisite: open the cached Process automations page and perform one profile-supported objective: Create occurrence. Do not infer continuation beyond captured controls.

#### Open collections process simulation in Dynamics 365 Finance (65.50.060.300.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Setup > Collections process setup
- Menu item: &mi=Display:CustAutomationStrategySetup
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Open the captured Process simulation action for a selected collections process.

Test cases:

- `65.50.060.300.300.100` Open process simulation — Click **Process simulation** and stop because the launched surface is not captured.

#### Open collections process assignment in Dynamics 365 Finance (65.50.060.300.400)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Setup > Collections process setup
- Menu item: &mi=Display:CustAutomationStrategySetup
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Open the captured Collections process assignment action for a selected collections process.

Test cases:

- `65.50.060.300.400.100` Open collections process assignment — Click **Collections process assignment** and stop because the launched surface is not captured.

#### Open collections process history in Dynamics 365 Finance (65.50.060.300.500)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Setup > Collections process setup
- Menu item: &mi=Display:CustAutomationStrategySetup
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Open the captured Collections process history action for a selected collections process.

Test cases:

- `65.50.060.300.500.100` Open collections process history — Click **Collections process history** and stop because the launched surface is not captured.

#### Create process automations in Dynamics 365 Finance (65.50.060.300.600)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Setup > Process automations
- Menu item: &mi=Display:CustAutomationProcessScheduleSeries
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Invoke the captured Create new process automation action and stop at its uncaptured destination.

Test cases:

- `65.50.060.300.600.100` Start creating a process automation — Invoke the exact captured Create new process automation action and stop at the evidence boundary.

#### Initialize process automations in Dynamics 365 Finance (65.50.060.300.700)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Setup > Process automations
- Menu item: &mi=Display:CustAutomationProcessScheduleSeries
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Invoke the captured Initialize process automations setup action and stop at the uncaptured continuation.

Test cases:

- `65.50.060.300.700.100` Initialize process automations — Invoke the exact captured Initialize process automations action and stop at the evidence boundary.

### Use the credit and collection copilot to manage customer credit in Dynamics 365 Finance (65.50.060.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Collections > Collections coordinator > Copilot; Credit and collections > Collections coordinator workspace > Copilot; System administration > Workspaces > Data management
- Menu item: &mi=Display:CustCollectionsCoordinatorWorkspaceLanding
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-monitor-customer-credit

The Copilot feature in Dynamics 365 finance and operations apps leverages AI to assist with credit and collections, providing insights, recommendations, and automated actions for managing customer credit risk and collection activities.

#### Use the credit and collections Copilot to manage customer credit (65.50.060.400.010)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Collections > Collections coordinator > Copilot; Credit and collections > Collections coordinator workspace > Copilot
- Menu item: &mi=Display:CustCollectionsCoordinatorWorkspaceLanding
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Use the credit and collections Copilot in the Collections coordinator workspace to summarize a customer's credit and collections posture, draft outreach, and recommend next collection actions. Copilot assists the collector; the human reviews and approves actions.

Test cases:

- `65.50.060.400.010.100` Use Copilot to summarize credit posture and recommend actions — Prerequisites/setup: Copilot for finance/collections is enabled in the environment. The collector has access to the Collections coordinator workspace.

#### Use the credit and collection copilot to manage customer credit (65.50.060.400.100)

- Work item type: System process
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Menu path: System administration > Workspaces > Data management
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-overview

This system process is used to use the credit and collection copilot to manage customer credit as part of  in the Manage credit and collections area of Order to cash. It is typically performed after the related order, invoice, payment, credit, rebate, subscription, service, project, or settlement prerequisite is available and before the accounting, customer balance, or downstream reporting outcome is finalized. The accounts receivable or finance user works in Finance, System administration, System administration > Workspaces > Data management to prepare, review, create, process, or validate the transaction according to the organization's policy. Key data usually includes customer account, invoice or transaction reference, amount, currency, dates, payment method, posting profile, tax and financial dimensions, reason codes, settlement marks, approval status, or source-system identifiers depending on the scenario. For example, an organization might use this process to manage the credit and collection copilot to manage customer credit for a customer invoice, customer payment, project invoice, service order, commerce transaction, or receivables adjustment. Downstream effects can include posted customer transactions, updated open balances, settlement records, credit memos, refund liabilities, revenue recognition entries, commissions, rebates, collection activity, and reporting updates. Common blockers include missing posting setup, inactive customers, closed periods, unmatched payments, incomplete tax setup, invalid dimensions, security restrictions, workflow holds, or source transactions that are not in a billable or refundable state. Analysts should listen for differences in approval ownership, payment and refund channels, invoice source systems, legal-entity scope, settlement policy, integration handoffs, and how exceptions are researched before they affect customer balances.

Test cases:

- `65.50.060.400.100.100` Validate the credit and collection copilot to manage customer credit — Prerequisites/setup: Confirm that the relevant legal entity, customer account, source transaction, posting setup, tax setup, payment method, financial dimensions, user security, and prerequisite status are available before validating the credit and collection copilot to manage customer credit. Use representative receivables data for Use the credit and collection copilot to manage customer credit in Dynamics 365 Finance and record environment-specific invoice numbers, customer accounts, payment references, journals, projects, service orders, or channel transactions in the variable reference or test data notes. The test should confirm that the user can complete the process in Finance, System administration, System administration > Workspaces > Data management, that required values and policy controls are enforced, and that the expected customer balance, invoice, payment, credit, refund, settlement, revenue, rebate, or reporting outcome is produced. Level 7 executable steps are pending form and action validation, so this parent Test case should not be treated as a complete click-by-click script until the product surface is confirmed.

## Collect interest (65.50.070.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.2.4 Manage and process collections
- Functional area: Business process catalog > Order to cash
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-collect-interest

Purpose Collect interest on overdue customer balances to encourage timely payment, recover carrying costs, and integrate interest charges seamlessly into collections and accounts receivable operations.

### Create interest notes in mass in Dynamics 365 Finance (65.50.070.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Interest > Interest calculation; The batch dialog opens.
- Menu item: &mi=Action:CustInterestCreate; Credit and collections > Interest > Interest calculation
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: d6689987c5562v0

#### Configure customer interest codes in Dynamics 365 Finance (65.50.070.100.030)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Interest > Set up interest codes
- Menu item: &mi=Display:Interest1
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Configure and maintain Credit and collections > Interest > Set up interest codes for the parent scenario.

Test cases:

- `65.50.070.100.030.100` Create customer interest code — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.070.100.030.200` View customer interest code — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.070.100.030.300` Update customer interest code — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.070.100.030.400` Delete customer interest code — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.070.100.030.500` Attempt to create customer interest code without description — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.070.100.030.600` Attempt to create customer interest code without interest type — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.070.100.030.700` Create new customer interest code version — Test type: Named action. Starts from the Dynamics 365 home page; each step is one click.

#### Configure customer interest codes in Dynamics 365 Finance (65.50.070.100.040)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Setup > Set up interest codes
- Menu item: &mi=Display:Interest2
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Configure and maintain Credit and collections > Setup > Set up interest codes for the parent scenario.

Test cases:

- `65.50.070.100.040.100` Create customer interest code — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.070.100.040.200` View customer interest code — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.070.100.040.300` Update customer interest code — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.070.100.040.400` Delete customer interest code — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.070.100.040.500` Attempt to create customer interest code without description — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.070.100.040.600` Attempt to create customer interest code without interest type — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.
- `65.50.070.100.040.700` Create new customer interest code version — Test type: Named action. Starts from the Dynamics 365 home page; each step is one click.

#### Create interest notes in mass (65.50.070.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Interest > Interest calculation; The batch dialog opens.
- Menu item: &mi=Action:CustInterestCreate; Credit and collections > Interest > Interest calculation
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-overview

From Credit and collections > Interest > Interest calculation, run the batch to calculate interest on overdue transactions: choose the scope (Invoice, General journal, Credit note, Payment, Interest), the From/To due-date range, round-off, and posting profile, then run.

Test cases:

- `65.50.070.100.100.010` Run mass interest calculation — Prerequisites/setup: Confirm that the relevant legal entity, customer account, source transaction, posting setup, tax setup, payment method, financial dimensions, user security, and prerequisite status are available before validating interest notes in mass. Use representative receivables data for Create interest notes in mass in Dynamics 365 Finance and record environment-specific invoice numbers, customer accounts, payment references, journals, projects, service orders, or channel transactions in the variable reference or test data notes. The test should confirm that the user can complete the process in Finance, Accounts receivable, Accounts receivable > Customers > All customers, that required values and policy controls are enforced, and that the expected customer balance, invoice, payment, credit, refund, settlement, revenue, rebate, or reporting outcome is produced. Level 7 executable steps are pending form and action validation, so this parent Test case should not be treated as a complete click-by-click script until the product surface is confirmed.
- `65.50.070.100.100.100` Validate interest notes in mass — Prerequisites/setup: Confirm that the relevant legal entity, customer account, source transaction, posting setup, tax setup, payment method, financial dimensions, user security, and prerequisite status are available before validating interest notes in mass. Use representative receivables data for Create interest notes in mass in Dynamics 365 Finance and record environment-specific invoice numbers, customer accounts, payment references, journals, projects, service orders, or channel transactions in the variable reference or test data notes. The test should confirm that the user can complete the process in Finance, Accounts receivable, Accounts receivable > Customers > All customers, that required values and policy controls are enforced, and that the expected customer balance, invoice, payment, credit, refund, settlement, revenue, rebate, or reporting outcome is produced. Level 7 executable steps are pending form and action validation, so this parent Test case should not be treated as a complete click-by-click script until the product surface is confirmed.

### Create interest notes in mass in Dynamics 365 Business Central (65.50.070.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Sales
- Products: Business Central
- Menu path: Business Central > Sales > Sales Orders
- Functional area: Functional areas > Customer experience > Sales execution > Order entry
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-collect-interest

Use finance charge memos functionality in business central to calculate and generate interest for multiple customers at once.

#### Create interest notes in mass (65.50.070.101.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Sales
- Products: Business Central
- Menu path: Business Central > Sales > Sales Orders
- Functional area: Functional areas > Customer experience > Sales execution > Order entry
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-overview

This system process is used to create interest notes in mass as part of  in the Manage credit and collections area of Order to cash. It is typically performed after the related order, invoice, payment, credit, rebate, subscription, service, project, or settlement prerequisite is available and before the accounting, customer balance, or downstream reporting outcome is finalized. The Business Central finance or sales user works in Business Central, Sales, Business Central > Sales > Sales Orders to prepare, review, create, process, or validate the transaction according to the organization's policy. Key data usually includes customer account, invoice or transaction reference, amount, currency, dates, payment method, posting profile, tax and financial dimensions, reason codes, settlement marks, approval status, or source-system identifiers depending on the scenario. For example, an organization might use this process to manage interest notes in mass for a customer invoice, customer payment, project invoice, service order, commerce transaction, or receivables adjustment. Downstream effects can include posted customer transactions, updated open balances, settlement records, credit memos, refund liabilities, revenue recognition entries, commissions, rebates, collection activity, and reporting updates. Common blockers include missing posting setup, inactive customers, closed periods, unmatched payments, incomplete tax setup, invalid dimensions, security restrictions, workflow holds, or source transactions that are not in a billable or refundable state. Analysts should listen for differences in approval ownership, payment and refund channels, invoice source systems, legal-entity scope, settlement policy, integration handoffs, and how exceptions are researched before they affect customer balances.

Test cases:

- `65.50.070.101.100.100` Validate interest notes in mass — Prerequisites/setup: Confirm that the relevant legal entity, customer account, source transaction, posting setup, tax setup, payment method, financial dimensions, user security, and prerequisite status are available before validating interest notes in mass. Use representative receivables data for Create interest notes in mass in Dynamics 365 Business Central and record environment-specific invoice numbers, customer accounts, payment references, journals, projects, service orders, or channel transactions in the variable reference or test data notes. The test should confirm that the user can complete the process in Business Central, Sales, Business Central > Sales > Sales Orders, that required values and policy controls are enforced, and that the expected customer balance, invoice, payment, credit, refund, settlement, revenue, rebate, or reporting outcome is produced. Level 7 executable steps are pending form and action validation, so this parent Test case should not be treated as a complete click-by-click script until the product surface is confirmed.

### Manually create a interest note for one account in Dynamics 365 Finance (65.50.070.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Accounts receivable > Customers > All customers; Credit and collections > Collections > Collections coordinator > (customer) Interest note; Credit and collections > Interest > Create interest notes
- Menu item: &mi=Action:CustInterestCreate; &mi=Display:CustCollectionsCoordinatorWorkspaceLanding
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-collect-interest

Interest notes can be manually generated to facilitate the collection of interest on notes issued to customers.

#### Manually create an interest note for one account (65.50.070.200.010)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Collections > Collections coordinator > (customer) Interest note; Credit and collections > Interest > Create interest notes
- Menu item: &mi=Action:CustInterestCreate; &mi=Display:CustCollectionsCoordinatorWorkspaceLanding
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Manually create an interest note for a single customer's overdue transactions. Interest terms (Interest form) define the calculation; the collector calculates and posts the interest note for the selected customer.

Test cases:

- `65.50.070.200.010.100` Calculate and post an interest note for one customer — Prerequisites/setup: Interest codes/terms (Interest) are configured and assigned. The customer has overdue transactions subject to interest.

#### Manage Manually create a interest note for one account (65.50.070.200.100)

- Work item type: System process
- Status: 40 - Published
- Module: Accounts receivable
- Products: Finance
- Menu path: Accounts receivable > Customers > All customers
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-overview

This system process is used to manage Manually create a interest note for one account as part of  in the Manage credit and collections area of Order to cash. It is typically performed after the related order, invoice, payment, credit, rebate, subscription, service, project, or settlement prerequisite is available and before the accounting, customer balance, or downstream reporting outcome is finalized. The order to cash business user works in Finance, Accounts receivable, Accounts receivable > Customers > All customers to prepare, review, create, process, or validate the transaction according to the organization's policy. Key data usually includes customer account, invoice or transaction reference, amount, currency, dates, payment method, posting profile, tax and financial dimensions, reason codes, settlement marks, approval status, or source-system identifiers depending on the scenario. For example, an organization might use this process to manage manually create a interest note for one account for a customer invoice, customer payment, project invoice, service order, commerce transaction, or receivables adjustment. Downstream effects can include posted customer transactions, updated open balances, settlement records, credit memos, refund liabilities, revenue recognition entries, commissions, rebates, collection activity, and reporting updates. Common blockers include missing posting setup, inactive customers, closed periods, unmatched payments, incomplete tax setup, invalid dimensions, security restrictions, workflow holds, or source transactions that are not in a billable or refundable state. Analysts should listen for differences in approval ownership, payment and refund channels, invoice source systems, legal-entity scope, settlement policy, integration handoffs, and how exceptions are researched before they affect customer balances.

Test cases:

- `65.50.070.200.100.100` Validate manually create a interest note for one account — Prerequisites/setup: Confirm that the relevant legal entity, customer account, source transaction, posting setup, tax setup, payment method, financial dimensions, user security, and prerequisite status are available before validating manually create a interest note for one account. Use representative receivables data for Manually create a interest note for one account in Dynamics 365 Finance and record environment-specific invoice numbers, customer accounts, payment references, journals, projects, service orders, or channel transactions in the variable reference or test data notes. The test should confirm that the user can complete the process in Finance, Accounts receivable, Accounts receivable > Customers > All customers, that required values and policy controls are enforced, and that the expected customer balance, invoice, payment, credit, refund, settlement, revenue, rebate, or reporting outcome is produced. Level 7 executable steps are pending form and action validation, so this parent Test case should not be treated as a complete click-by-click script until the product surface is confirmed.

### Manually create a interest note for one account in Dynamics 365 Business Central (65.50.070.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Sales
- Products: Business Central
- Menu path: Business Central > Sales > Sales Orders
- Functional area: Functional areas > Customer experience > Sales execution > Order entry
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-collect-interest

create individual finance charge memos for single customers at a time.

#### Manage Manually create a interest note for one account (65.50.070.201.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Sales
- Products: Business Central
- Menu path: Business Central > Sales > Sales Orders
- Functional area: Functional areas > Customer experience > Sales execution > Order entry
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-overview

This system process is used to manage Manually create a interest note for one account as part of  in the Manage credit and collections area of Order to cash. It is typically performed after the related order, invoice, payment, credit, rebate, subscription, service, project, or settlement prerequisite is available and before the accounting, customer balance, or downstream reporting outcome is finalized. The Business Central finance or sales user works in Business Central, Sales, Business Central > Sales > Sales Orders to prepare, review, create, process, or validate the transaction according to the organization's policy. Key data usually includes customer account, invoice or transaction reference, amount, currency, dates, payment method, posting profile, tax and financial dimensions, reason codes, settlement marks, approval status, or source-system identifiers depending on the scenario. For example, an organization might use this process to manage manually create a interest note for one account for a customer invoice, customer payment, project invoice, service order, commerce transaction, or receivables adjustment. Downstream effects can include posted customer transactions, updated open balances, settlement records, credit memos, refund liabilities, revenue recognition entries, commissions, rebates, collection activity, and reporting updates. Common blockers include missing posting setup, inactive customers, closed periods, unmatched payments, incomplete tax setup, invalid dimensions, security restrictions, workflow holds, or source transactions that are not in a billable or refundable state. Analysts should listen for differences in approval ownership, payment and refund channels, invoice source systems, legal-entity scope, settlement policy, integration handoffs, and how exceptions are researched before they affect customer balances.

Test cases:

- `65.50.070.201.100.100` Validate manually create a interest note for one account — Prerequisites/setup: Confirm that the relevant legal entity, customer account, source transaction, posting setup, tax setup, payment method, financial dimensions, user security, and prerequisite status are available before validating manually create a interest note for one account. Use representative receivables data for Manually create a interest note for one account in Dynamics 365 Business Central and record environment-specific invoice numbers, customer accounts, payment references, journals, projects, service orders, or channel transactions in the variable reference or test data notes. The test should confirm that the user can complete the process in Business Central, Sales, Business Central > Sales > Sales Orders, that required values and policy controls are enforced, and that the expected customer balance, invoice, payment, credit, refund, settlement, revenue, rebate, or reporting outcome is produced. Level 7 executable steps are pending form and action validation, so this parent Test case should not be treated as a complete click-by-click script until the product surface is confirmed.

## Manage customer collections (65.50.080.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Microsoft 365 Copilot
- APQC: 9.2.1.7 Reinstate or suspend accounts based on credit policies
- Functional area: Business process catalog > Order to cash
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-manage-customer-collections

Manage customer collections accelerates cash conversion by orchestrating outreach, payment arrangements, and escalations for delinquent accounts while balancing policy control with a consistent customer experience.

### Manually change transaction status to disputed in Dynamics 365 Finance (65.50.080.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Accounts receivable > Customers > All customers; Credit and collections > Collections > Collections coordinator > (customer) transactions > Mark as disputed
- Menu item: &mi=Display:CustCollectionsCoordinatorWorkspaceLanding; &mi=Display:CustTableListPage
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-manage-customer-collections; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/collections-credit-accounts-receivable; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/copy-customer; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/credit-card-authorizations; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/sepa-direct-debit-overview; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/assign-free-text-invoice-template-customer; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/create-direct-debit-mandate-customer; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/create-write-off-journal-customer; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/export-letter-credit; https://learn.microsoft.com/dynamics365/finance/localizations/brazil/latam-bra-nfe-certs; https://learn.microsoft.com/dynamics365/finance/localizations/brazil/latam-bra-tax-attributes; https://learn.microsoft.com/dynamics365/finance/localizations/china/set-up-basic-tax-integration-profile-china; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/assign-payment-slip-format-customer-account; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/set-up-customer-accounts-oioubl-electronic-invoicing; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-compensation-customer-vendor-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-entry-certificates; https://learn.microsoft.com/dynamics365/finance/localizations/europe/eur-00012-issue-eu-entry-certificate; https://learn.microsoft.com/dynamics365/finance/localizations/europe/set-up-bank-accounts-iso20022-direct-debits; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-details; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-experience; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-preparation; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-establishments-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-registration-numbers-setup-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00003-naf-codes-siret-numbers; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00004-update-method-payment-customer; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/mx-00007-customer-registration-ids-other-information; https://learn.microsoft.com/dynamics365/finance/localizations/japan/set-up-customer-sales-order-target-consolidated-invoice; https://learn.microsoft.com/dynamics365/finance/localizations/japan/settle-customer-consolidated-invoices-settle-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/norway/no-00002-customer-payment-based-payment-id; https://learn.microsoft.com/dynamics365/finance/localizations/norway/no-00003-customer-vendor-payment-formats; https://learn.microsoft.com/dynamics365/finance/localizations/spain/emea-esp-no-one-time-customer-for-project-contracts; https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/gb-00009-credit-note-settlement-discount; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/create-assign-trading-partner-code-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/trace-item-or-raw-material; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/shelf-life; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/create-edit-sales-quotations; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/set-up-sales-commission-rules; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/trade-agreement-export-posted-lines; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/small-parcel-shipping

#### Manually change a transaction status to disputed (65.50.080.100.010)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Accounts receivable > Customers > All customers; Credit and collections > Collections > Collections coordinator > (customer) transactions > Mark as disputed
- Menu item: &mi=Display:CustCollectionsCoordinatorWorkspaceLanding; &mi=Display:CustTableListPage
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/collections-credit-accounts-receivable; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/copy-customer; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/credit-card-authorizations; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/sepa-direct-debit-overview; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/assign-free-text-invoice-template-customer; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/create-direct-debit-mandate-customer; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/create-write-off-journal-customer; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/export-letter-credit; https://learn.microsoft.com/dynamics365/finance/localizations/brazil/latam-bra-nfe-certs; https://learn.microsoft.com/dynamics365/finance/localizations/brazil/latam-bra-tax-attributes; https://learn.microsoft.com/dynamics365/finance/localizations/china/set-up-basic-tax-integration-profile-china; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/assign-payment-slip-format-customer-account; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/set-up-customer-accounts-oioubl-electronic-invoicing; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-compensation-customer-vendor-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-entry-certificates; https://learn.microsoft.com/dynamics365/finance/localizations/europe/eur-00012-issue-eu-entry-certificate; https://learn.microsoft.com/dynamics365/finance/localizations/europe/set-up-bank-accounts-iso20022-direct-debits; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-details; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-experience; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-preparation; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-establishments-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-registration-numbers-setup-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00003-naf-codes-siret-numbers; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00004-update-method-payment-customer; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/mx-00007-customer-registration-ids-other-information; https://learn.microsoft.com/dynamics365/finance/localizations/japan/set-up-customer-sales-order-target-consolidated-invoice; https://learn.microsoft.com/dynamics365/finance/localizations/japan/settle-customer-consolidated-invoices-settle-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/norway/no-00002-customer-payment-based-payment-id; https://learn.microsoft.com/dynamics365/finance/localizations/norway/no-00003-customer-vendor-payment-formats; https://learn.microsoft.com/dynamics365/finance/localizations/spain/emea-esp-no-one-time-customer-for-project-contracts; https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/gb-00009-credit-note-settlement-discount; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/create-assign-trading-partner-code-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/trace-item-or-raw-material; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/shelf-life; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/create-edit-sales-quotations; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/set-up-sales-commission-rules; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/trade-agreement-export-posted-lines; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/small-parcel-shipping

Manually change a customer transaction's collections status to Disputed so it is excluded from standard dunning while the dispute is investigated, and record the dispute reason.

Test cases:

- `65.50.080.100.010.100` Mark a customer transaction as disputed — Prerequisites/setup: The customer has an open transaction under dispute. The user has the Collections role.

#### Manage Manually change transaction status to disputed (65.50.080.100.100)

- Work item type: System process
- Status: 40 - Published
- Module: Accounts receivable
- Products: Finance
- Menu path: Accounts receivable > Customers > All customers
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-overview

This system process is used to manage Manually change transaction status to disputed as part of  in the Manage credit and collections area of Order to cash. It is typically performed after the related order, invoice, payment, credit, rebate, subscription, service, project, or settlement prerequisite is available and before the accounting, customer balance, or downstream reporting outcome is finalized. The order to cash business user works in Finance, Accounts receivable, Accounts receivable > Customers > All customers to prepare, review, create, process, or validate the transaction according to the organization's policy. Key data usually includes customer account, invoice or transaction reference, amount, currency, dates, payment method, posting profile, tax and financial dimensions, reason codes, settlement marks, approval status, or source-system identifiers depending on the scenario. For example, an organization might use this process to manage manually change transaction status to disputed for a customer invoice, customer payment, project invoice, service order, commerce transaction, or receivables adjustment. Downstream effects can include posted customer transactions, updated open balances, settlement records, credit memos, refund liabilities, revenue recognition entries, commissions, rebates, collection activity, and reporting updates. Common blockers include missing posting setup, inactive customers, closed periods, unmatched payments, incomplete tax setup, invalid dimensions, security restrictions, workflow holds, or source transactions that are not in a billable or refundable state. Analysts should listen for differences in approval ownership, payment and refund channels, invoice source systems, legal-entity scope, settlement policy, integration handoffs, and how exceptions are researched before they affect customer balances.

Test cases:

- `65.50.080.100.100.100` Validate manually change transaction status to disputed — Prerequisites/setup: Confirm that the relevant legal entity, customer account, source transaction, posting setup, tax setup, payment method, financial dimensions, user security, and prerequisite status are available before validating manually change transaction status to disputed. Use representative receivables data for Manually change transaction status to disputed in Dynamics 365 Finance and record environment-specific invoice numbers, customer accounts, payment references, journals, projects, service orders, or channel transactions in the variable reference or test data notes. The test should confirm that the user can complete the process in Finance, Accounts receivable, Accounts receivable > Customers > All customers, that required values and policy controls are enforced, and that the expected customer balance, invoice, payment, credit, refund, settlement, revenue, rebate, or reporting outcome is produced. Level 7 executable steps are pending form and action validation, so this parent Test case should not be treated as a complete click-by-click script until the product surface is confirmed.

### Manually change transaction status to disputed in Dynamics 365 Business Central (65.50.080.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Sales
- Products: Business Central
- Menu path: Business Central > Sales > Sales Orders
- Functional area: Functional areas > Customer experience > Sales execution > Order entry
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-manage-customer-collections

The Credit and Collections module allows for tracking of how each transaction is being analyzed by the Company. Utilizing the disputed transaction status allows for tracking of invoices the customer is currently disputing.

#### Manage Manually change transaction status to disputed (65.50.080.101.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Sales
- Products: Business Central
- Menu path: Business Central > Sales > Sales Orders
- Functional area: Functional areas > Customer experience > Sales execution > Order entry
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-overview

This system process is used to manage Manually change transaction status to disputed as part of  in the Manage credit and collections area of Order to cash. It is typically performed after the related order, invoice, payment, credit, rebate, subscription, service, project, or settlement prerequisite is available and before the accounting, customer balance, or downstream reporting outcome is finalized. The Business Central finance or sales user works in Business Central, Sales, Business Central > Sales > Sales Orders to prepare, review, create, process, or validate the transaction according to the organization's policy. Key data usually includes customer account, invoice or transaction reference, amount, currency, dates, payment method, posting profile, tax and financial dimensions, reason codes, settlement marks, approval status, or source-system identifiers depending on the scenario. For example, an organization might use this process to manage manually change transaction status to disputed for a customer invoice, customer payment, project invoice, service order, commerce transaction, or receivables adjustment. Downstream effects can include posted customer transactions, updated open balances, settlement records, credit memos, refund liabilities, revenue recognition entries, commissions, rebates, collection activity, and reporting updates. Common blockers include missing posting setup, inactive customers, closed periods, unmatched payments, incomplete tax setup, invalid dimensions, security restrictions, workflow holds, or source transactions that are not in a billable or refundable state. Analysts should listen for differences in approval ownership, payment and refund channels, invoice source systems, legal-entity scope, settlement policy, integration handoffs, and how exceptions are researched before they affect customer balances.

Test cases:

- `65.50.080.101.100.100` Validate manually change transaction status to disputed — Prerequisites/setup: Confirm that the relevant legal entity, customer account, source transaction, posting setup, tax setup, payment method, financial dimensions, user security, and prerequisite status are available before validating manually change transaction status to disputed. Use representative receivables data for Manually change transaction status to disputed in Dynamics 365 Business Central and record environment-specific invoice numbers, customer accounts, payment references, journals, projects, service orders, or channel transactions in the variable reference or test data notes. The test should confirm that the user can complete the process in Business Central, Sales, Business Central > Sales > Sales Orders, that required values and policy controls are enforced, and that the expected customer balance, invoice, payment, credit, refund, settlement, revenue, rebate, or reporting outcome is produced. Level 7 executable steps are pending form and action validation, so this parent Test case should not be treated as a complete click-by-click script until the product surface is confirmed.

### Use case management to manage customer transactions issues in Dynamics 365 Finance (65.50.080.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Accounts receivable > Customers > All customers; Credit and collections > Collections > Collections cases
- Menu item: &mi=Display:CustCollectionsCaseListPage
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-manage-customer-collections; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/collections-credit-accounts-receivable

Case management provides the ability to manage and track various activities within the system. A few examples of where case management can be utilized include customer/collections management, quality control and human resources. Case management utilizes different cases, activities and entitlements to track each stage of the process. From an Accounts Receivable perspective, this can provide valuable insights on the current collections activities of the Company.

#### Use case management for customer collections (65.50.080.200.010)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Collections > Collections cases
- Menu item: &mi=Display:CustCollectionsCaseListPage
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/dynamics365/finance/accounts-receivable/collections-credit-accounts-receivable

Use collections cases to manage customer collection disputes and follow-ups as structured cases, linking transactions, activities, and resolutions. Case categories are configured in case management setup.

Test cases:

- `65.50.080.200.010.100` Create and manage a collections case — Prerequisites/setup: Case categories exist (CaseCategorySetup). The customer has a collections issue to track. The user has the Collections role.

#### Use case management to manage customer transactions issues (65.50.080.200.100)

- Work item type: System process
- Status: 40 - Published
- Module: Accounts receivable
- Products: Finance
- Menu path: Accounts receivable > Customers > All customers
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-overview

This system process is used to use case management to manage customer transactions issues as part of  in the Manage credit and collections area of Order to cash. It is typically performed after the related order, invoice, payment, credit, rebate, subscription, service, project, or settlement prerequisite is available and before the accounting, customer balance, or downstream reporting outcome is finalized. The order to cash business user works in Finance, Accounts receivable, Accounts receivable > Customers > All customers to prepare, review, create, process, or validate the transaction according to the organization's policy. Key data usually includes customer account, invoice or transaction reference, amount, currency, dates, payment method, posting profile, tax and financial dimensions, reason codes, settlement marks, approval status, or source-system identifiers depending on the scenario. For example, an organization might use this process to manage case management to manage customer transactions issues for a customer invoice, customer payment, project invoice, service order, commerce transaction, or receivables adjustment. Downstream effects can include posted customer transactions, updated open balances, settlement records, credit memos, refund liabilities, revenue recognition entries, commissions, rebates, collection activity, and reporting updates. Common blockers include missing posting setup, inactive customers, closed periods, unmatched payments, incomplete tax setup, invalid dimensions, security restrictions, workflow holds, or source transactions that are not in a billable or refundable state. Analysts should listen for differences in approval ownership, payment and refund channels, invoice source systems, legal-entity scope, settlement policy, integration handoffs, and how exceptions are researched before they affect customer balances.

Test cases:

- `65.50.080.200.100.100` Validate case management to manage customer transactions issues — Prerequisites/setup: Confirm that the relevant legal entity, customer account, source transaction, posting setup, tax setup, payment method, financial dimensions, user security, and prerequisite status are available before validating case management to manage customer transactions issues. Use representative receivables data for Use case management to manage customer transactions issues in Dynamics 365 Finance and record environment-specific invoice numbers, customer accounts, payment references, journals, projects, service orders, or channel transactions in the variable reference or test data notes. The test should confirm that the user can complete the process in Finance, Accounts receivable, Accounts receivable > Customers > All customers, that required values and policy controls are enforced, and that the expected customer balance, invoice, payment, credit, refund, settlement, revenue, rebate, or reporting outcome is produced. Level 7 executable steps are pending form and action validation, so this parent Test case should not be treated as a complete click-by-click script until the product surface is confirmed.

#### Create and configure customer reasons in Dynamics 365 Finance (65.50.080.200.110)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Accounts receivable > Setup > Customers > Customer reasons
- Menu item: &mi=Display:CustReasons
- Functional area: Functional areas > Customer experience > Contact center > Customer service

Use the Financial reasons page to maintain the setup captured for Accounts receivable > Setup > Customers > Customer reasons. The cached form profile supplies the available buttons, tabs, fields, and menu navigation for this system process.

Test cases:

- `65.50.080.200.110.100` Create customer reasons — Validate that a user can create customer reasons using the profile-grounded Financial reasons page.

### Handle non-sufficient fund (NSF) payments from customers in Dynamics 365 Finance (65.50.080.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Accounts receivable > Customers > All customers; Credit and collections / Accounts receivable > customer payments (reverse settlement / NSF)
- Menu item: &mi=Display:CustPaymentWorkspace; &mi=Display:CustTableListPage
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-manage-customer-collections; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/collections-credit-accounts-receivable; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/copy-customer; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/credit-card-authorizations; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/sepa-direct-debit-overview; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/assign-free-text-invoice-template-customer; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/create-direct-debit-mandate-customer; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/create-write-off-journal-customer; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/export-letter-credit; https://learn.microsoft.com/dynamics365/finance/localizations/brazil/latam-bra-nfe-certs; https://learn.microsoft.com/dynamics365/finance/localizations/brazil/latam-bra-tax-attributes; https://learn.microsoft.com/dynamics365/finance/localizations/china/set-up-basic-tax-integration-profile-china; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/assign-payment-slip-format-customer-account; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/set-up-customer-accounts-oioubl-electronic-invoicing; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-compensation-customer-vendor-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-entry-certificates; https://learn.microsoft.com/dynamics365/finance/localizations/europe/eur-00012-issue-eu-entry-certificate; https://learn.microsoft.com/dynamics365/finance/localizations/europe/set-up-bank-accounts-iso20022-direct-debits; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-details; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-experience; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-preparation; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-establishments-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-registration-numbers-setup-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00003-naf-codes-siret-numbers; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00004-update-method-payment-customer; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/mx-00007-customer-registration-ids-other-information; https://learn.microsoft.com/dynamics365/finance/localizations/japan/set-up-customer-sales-order-target-consolidated-invoice; https://learn.microsoft.com/dynamics365/finance/localizations/japan/settle-customer-consolidated-invoices-settle-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/norway/no-00002-customer-payment-based-payment-id; https://learn.microsoft.com/dynamics365/finance/localizations/norway/no-00003-customer-vendor-payment-formats; https://learn.microsoft.com/dynamics365/finance/localizations/spain/emea-esp-no-one-time-customer-for-project-contracts; https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/gb-00009-credit-note-settlement-discount; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/create-assign-trading-partner-code-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/trace-item-or-raw-material; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/shelf-life; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/create-edit-sales-quotations; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/set-up-sales-commission-rules; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/trade-agreement-export-posted-lines; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/small-parcel-shipping

Dynamics 365 finance and operations apps supports the management of NSF payments by reversing the original payment, updating AR, and optionally generating fees or notifications. The process includes workflows for identifying, tracking, and resolving NSF incidents.

#### Handle non-sufficient fund (NSF) payments (65.50.080.300.010)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts receivable
- Products: Finance
- Menu path: Accounts receivable > Customers > All customers; Credit and collections / Accounts receivable > customer payments (reverse settlement / NSF)
- Menu item: &mi=Display:CustPaymentWorkspace; &mi=Display:CustTableListPage
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/collections-credit-accounts-receivable; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/copy-customer; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/credit-card-authorizations; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/sepa-direct-debit-overview; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/assign-free-text-invoice-template-customer; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/create-direct-debit-mandate-customer; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/create-write-off-journal-customer; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/export-letter-credit; https://learn.microsoft.com/dynamics365/finance/localizations/brazil/latam-bra-nfe-certs; https://learn.microsoft.com/dynamics365/finance/localizations/brazil/latam-bra-tax-attributes; https://learn.microsoft.com/dynamics365/finance/localizations/china/set-up-basic-tax-integration-profile-china; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/assign-payment-slip-format-customer-account; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/set-up-customer-accounts-oioubl-electronic-invoicing; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-compensation-customer-vendor-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-entry-certificates; https://learn.microsoft.com/dynamics365/finance/localizations/europe/eur-00012-issue-eu-entry-certificate; https://learn.microsoft.com/dynamics365/finance/localizations/europe/set-up-bank-accounts-iso20022-direct-debits; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-details; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-experience; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-preparation; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-establishments-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-registration-numbers-setup-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00003-naf-codes-siret-numbers; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00004-update-method-payment-customer; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/mx-00007-customer-registration-ids-other-information; https://learn.microsoft.com/dynamics365/finance/localizations/japan/set-up-customer-sales-order-target-consolidated-invoice; https://learn.microsoft.com/dynamics365/finance/localizations/japan/settle-customer-consolidated-invoices-settle-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/norway/no-00002-customer-payment-based-payment-id; https://learn.microsoft.com/dynamics365/finance/localizations/norway/no-00003-customer-vendor-payment-formats; https://learn.microsoft.com/dynamics365/finance/localizations/spain/emea-esp-no-one-time-customer-for-project-contracts; https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/gb-00009-credit-note-settlement-discount; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/create-assign-trading-partner-code-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/trace-item-or-raw-material; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/shelf-life; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/create-edit-sales-quotations; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/set-up-sales-commission-rules; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/trade-agreement-export-posted-lines; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/small-parcel-shipping

Handle a non-sufficient-fund (NSF) payment by reversing the customer payment settlement and reinstating the open transaction (and optional NSF fee), so collections can pursue the amount again.

Test cases:

- `65.50.080.300.010.100` Reverse an NSF customer payment and reinstate the balance — Prerequisites/setup: A posted customer payment exists that was returned NSF. The user has the Accounts receivable role.

#### Manage Handle non-sufficient fund (NSF) payments from customers (65.50.080.300.100)

- Work item type: System process
- Status: 40 - Published
- Module: Accounts receivable
- Products: Finance
- Menu path: Accounts receivable > Customers > All customers
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-overview

This system process is used to manage Handle non-sufficient fund (NSF) payments from customers as part of  in the Manage credit and collections area of Order to cash. It is typically performed after the related order, invoice, payment, credit, rebate, subscription, service, project, or settlement prerequisite is available and before the accounting, customer balance, or downstream reporting outcome is finalized. The accounts receivable or finance user works in Finance, Accounts receivable, Accounts receivable > Customers > All customers to prepare, review, create, process, or validate the transaction according to the organization's policy. Key data usually includes customer account, invoice or transaction reference, amount, currency, dates, payment method, posting profile, tax and financial dimensions, reason codes, settlement marks, approval status, or source-system identifiers depending on the scenario. For example, an organization might use this process to manage handle non-sufficient fund (NSF) payments from customers for a customer invoice, customer payment, project invoice, service order, commerce transaction, or receivables adjustment. Downstream effects can include posted customer transactions, updated open balances, settlement records, credit memos, refund liabilities, revenue recognition entries, commissions, rebates, collection activity, and reporting updates. Common blockers include missing posting setup, inactive customers, closed periods, unmatched payments, incomplete tax setup, invalid dimensions, security restrictions, workflow holds, or source transactions that are not in a billable or refundable state. Analysts should listen for differences in approval ownership, payment and refund channels, invoice source systems, legal-entity scope, settlement policy, integration handoffs, and how exceptions are researched before they affect customer balances.

Test cases:

- `65.50.080.300.100.100` Validate handle non-sufficient fund (NSF) payments from customers — Prerequisites/setup: Confirm that the relevant legal entity, customer account, source transaction, posting setup, tax setup, payment method, financial dimensions, user security, and prerequisite status are available before validating handle non-sufficient fund (NSF) payments from customers. Use representative receivables data for Handle non-sufficient fund (NSF) payments from customers in Dynamics 365 Finance and record environment-specific invoice numbers, customer accounts, payment references, journals, projects, service orders, or channel transactions in the variable reference or test data notes. The test should confirm that the user can complete the process in Finance, Accounts receivable, Accounts receivable > Customers > All customers, that required values and policy controls are enforced, and that the expected customer balance, invoice, payment, credit, refund, settlement, revenue, rebate, or reporting outcome is produced. Level 7 executable steps are pending form and action validation, so this parent Test case should not be treated as a complete click-by-click script until the product surface is confirmed.

### Automatically process customer account statements in Dynamics 365 Finance (65.50.080.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Accounts receivable
- Products: Finance
- Menu path: Accounts receivable > Customers > All customers; Accounts receivable > Customers > All customers > Collect > Customer balances > Statements; Credit and collections > Periodic tasks > Customer account statements (batch)
- Menu item: &mi=Display:CustTableListPage; &mi=Output:CustAccountStatementExtRec
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-manage-customer-collections; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/collections-credit-accounts-receivable; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/copy-customer; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/credit-card-authorizations; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/sepa-direct-debit-overview; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/assign-free-text-invoice-template-customer; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/create-direct-debit-mandate-customer; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/create-write-off-journal-customer; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/export-letter-credit; https://learn.microsoft.com/dynamics365/finance/localizations/brazil/latam-bra-nfe-certs; https://learn.microsoft.com/dynamics365/finance/localizations/brazil/latam-bra-tax-attributes; https://learn.microsoft.com/dynamics365/finance/localizations/china/set-up-basic-tax-integration-profile-china; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/assign-payment-slip-format-customer-account; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/set-up-customer-accounts-oioubl-electronic-invoicing; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-compensation-customer-vendor-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-entry-certificates; https://learn.microsoft.com/dynamics365/finance/localizations/europe/eur-00012-issue-eu-entry-certificate; https://learn.microsoft.com/dynamics365/finance/localizations/europe/set-up-bank-accounts-iso20022-direct-debits; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-details; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-experience; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-preparation; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-establishments-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-registration-numbers-setup-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00003-naf-codes-siret-numbers; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00004-update-method-payment-customer; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/mx-00007-customer-registration-ids-other-information; https://learn.microsoft.com/dynamics365/finance/localizations/japan/set-up-customer-sales-order-target-consolidated-invoice; https://learn.microsoft.com/dynamics365/finance/localizations/japan/settle-customer-consolidated-invoices-settle-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/norway/no-00002-customer-payment-based-payment-id; https://learn.microsoft.com/dynamics365/finance/localizations/norway/no-00003-customer-vendor-payment-formats; https://learn.microsoft.com/dynamics365/finance/localizations/spain/emea-esp-no-one-time-customer-for-project-contracts; https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/gb-00009-credit-note-settlement-discount; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/create-assign-trading-partner-code-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/trace-item-or-raw-material; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/shelf-life; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/create-edit-sales-quotations; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/set-up-sales-commission-rules; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/trade-agreement-export-posted-lines; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/small-parcel-shipping

Dynamics 365 finance and operations apps can generate and distribute customer account statements automatically, based on configurable schedules and criteria. Statements summarize account activity, balances, and aging, and can be sent via email or portal.

#### Automatically process customer account statements (65.50.080.400.010)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Accounts receivable > Customers > All customers > Collect > Customer balances > Statements; Credit and collections > Periodic tasks > Customer account statements (batch)
- Menu item: &mi=Display:CustTableListPage; &mi=Output:CustAccountStatementExtRec
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/collections-credit-accounts-receivable; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/copy-customer; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/credit-card-authorizations; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/sepa-direct-debit-overview; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/assign-free-text-invoice-template-customer; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/create-direct-debit-mandate-customer; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/create-write-off-journal-customer; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/export-letter-credit; https://learn.microsoft.com/dynamics365/finance/localizations/brazil/latam-bra-nfe-certs; https://learn.microsoft.com/dynamics365/finance/localizations/brazil/latam-bra-tax-attributes; https://learn.microsoft.com/dynamics365/finance/localizations/china/set-up-basic-tax-integration-profile-china; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/assign-payment-slip-format-customer-account; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/set-up-customer-accounts-oioubl-electronic-invoicing; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-compensation-customer-vendor-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-entry-certificates; https://learn.microsoft.com/dynamics365/finance/localizations/europe/eur-00012-issue-eu-entry-certificate; https://learn.microsoft.com/dynamics365/finance/localizations/europe/set-up-bank-accounts-iso20022-direct-debits; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-details; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-experience; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-preparation; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-establishments-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-registration-numbers-setup-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00003-naf-codes-siret-numbers; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00004-update-method-payment-customer; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/mx-00007-customer-registration-ids-other-information; https://learn.microsoft.com/dynamics365/finance/localizations/japan/set-up-customer-sales-order-target-consolidated-invoice; https://learn.microsoft.com/dynamics365/finance/localizations/japan/settle-customer-consolidated-invoices-settle-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/norway/no-00002-customer-payment-based-payment-id; https://learn.microsoft.com/dynamics365/finance/localizations/norway/no-00003-customer-vendor-payment-formats; https://learn.microsoft.com/dynamics365/finance/localizations/spain/emea-esp-no-one-time-customer-for-project-contracts; https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/gb-00009-credit-note-settlement-discount; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/create-assign-trading-partner-code-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/trace-item-or-raw-material; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/shelf-life; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/create-edit-sales-quotations; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/set-up-sales-commission-rules; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/trade-agreement-export-posted-lines; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/small-parcel-shipping

Automatically generate and send customer account statements on a schedule so customers receive periodic statements of their open and settled activity.

Test cases:

- `65.50.080.400.010.100` Schedule automatic customer account statements — Prerequisites/setup: Statement setup and print management are configured. The user has the Accounts receivable role.

#### Manage Automatically process customer account statements (65.50.080.400.100)

- Work item type: System process
- Status: 40 - Published
- Module: Accounts receivable
- Products: Finance
- Menu path: Accounts receivable > Customers > All customers
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-overview

This system process is used to manage Automatically process customer account statements as part of  in the Manage credit and collections area of Order to cash. It is typically performed after the related order, invoice, payment, credit, rebate, subscription, service, project, or settlement prerequisite is available and before the accounting, customer balance, or downstream reporting outcome is finalized. The order to cash business user works in Finance, Accounts receivable, Accounts receivable > Customers > All customers to prepare, review, create, process, or validate the transaction according to the organization's policy. Key data usually includes customer account, invoice or transaction reference, amount, currency, dates, payment method, posting profile, tax and financial dimensions, reason codes, settlement marks, approval status, or source-system identifiers depending on the scenario. For example, an organization might use this process to manage automatically process customer account statements for a customer invoice, customer payment, project invoice, service order, commerce transaction, or receivables adjustment. Downstream effects can include posted customer transactions, updated open balances, settlement records, credit memos, refund liabilities, revenue recognition entries, commissions, rebates, collection activity, and reporting updates. Common blockers include missing posting setup, inactive customers, closed periods, unmatched payments, incomplete tax setup, invalid dimensions, security restrictions, workflow holds, or source transactions that are not in a billable or refundable state. Analysts should listen for differences in approval ownership, payment and refund channels, invoice source systems, legal-entity scope, settlement policy, integration handoffs, and how exceptions are researched before they affect customer balances.

Test cases:

- `65.50.080.400.100.100` Validate automatically process customer account statements — Prerequisites/setup: Confirm that the relevant legal entity, customer account, source transaction, posting setup, tax setup, payment method, financial dimensions, user security, and prerequisite status are available before validating automatically process customer account statements. Use representative receivables data for Automatically process customer account statements in Dynamics 365 Finance and record environment-specific invoice numbers, customer accounts, payment references, journals, projects, service orders, or channel transactions in the variable reference or test data notes. The test should confirm that the user can complete the process in Finance, Accounts receivable, Accounts receivable > Customers > All customers, that required values and policy controls are enforced, and that the expected customer balance, invoice, payment, credit, refund, settlement, revenue, rebate, or reporting outcome is produced. Level 7 executable steps are pending form and action validation, so this parent Test case should not be treated as a complete click-by-click script until the product surface is confirmed.

### Automatically process customer account statements in Dynamics 365 Business Central (65.50.080.401)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Sales
- Products: Business Central
- Menu path: Business Central > Sales > Sales Orders
- Functional area: Functional areas > Customer experience > Sales execution > Order entry
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-manage-customer-collections

This scenario covers Automatically process customer account statements in Dynamics 365 Business Central within Order to cash. It captures the business flow, product context, and expected controls before the transaction moves to downstream processing, exception management, invoicing, or reporting.

#### Manage Automatically process customer account statements (65.50.080.401.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Sales
- Products: Business Central
- Menu path: Business Central > Sales > Sales Orders
- Functional area: Functional areas > Customer experience > Sales execution > Order entry
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-overview

This system process is used to manage Automatically process customer account statements as part of  in the Manage credit and collections area of Order to cash. It is typically performed after the related order, invoice, payment, credit, rebate, subscription, service, project, or settlement prerequisite is available and before the accounting, customer balance, or downstream reporting outcome is finalized. The Business Central finance or sales user works in Business Central, Sales, Business Central > Sales > Sales Orders to prepare, review, create, process, or validate the transaction according to the organization's policy. Key data usually includes customer account, invoice or transaction reference, amount, currency, dates, payment method, posting profile, tax and financial dimensions, reason codes, settlement marks, approval status, or source-system identifiers depending on the scenario. For example, an organization might use this process to manage automatically process customer account statements for a customer invoice, customer payment, project invoice, service order, commerce transaction, or receivables adjustment. Downstream effects can include posted customer transactions, updated open balances, settlement records, credit memos, refund liabilities, revenue recognition entries, commissions, rebates, collection activity, and reporting updates. Common blockers include missing posting setup, inactive customers, closed periods, unmatched payments, incomplete tax setup, invalid dimensions, security restrictions, workflow holds, or source transactions that are not in a billable or refundable state. Analysts should listen for differences in approval ownership, payment and refund channels, invoice source systems, legal-entity scope, settlement policy, integration handoffs, and how exceptions are researched before they affect customer balances.

Test cases:

- `65.50.080.401.100.100` Validate automatically process customer account statements — Prerequisites/setup: Confirm that the relevant legal entity, customer account, source transaction, posting setup, tax setup, payment method, financial dimensions, user security, and prerequisite status are available before validating automatically process customer account statements. Use representative receivables data for Automatically process customer account statements in Dynamics 365 Business Central and record environment-specific invoice numbers, customer accounts, payment references, journals, projects, service orders, or channel transactions in the variable reference or test data notes. The test should confirm that the user can complete the process in Business Central, Sales, Business Central > Sales > Sales Orders, that required values and policy controls are enforced, and that the expected customer balance, invoice, payment, credit, refund, settlement, revenue, rebate, or reporting outcome is produced. Level 7 executable steps are pending form and action validation, so this parent Test case should not be treated as a complete click-by-click script until the product surface is confirmed.

### Manually process customer account statements in Dynamics 365 Finance (65.50.080.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Accounts receivable
- Products: Finance
- Menu path: Accounts receivable > Customers > All customers; Accounts receivable > Customers > All customers > Collect > Customer balances > Statements; Credit and collections > Inquiries and reports > Customer account statement
- Menu item: &mi=Display:CustTableListPage; &mi=Output:CustAccountStatementExtRec
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-manage-customer-collections; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/collections-credit-accounts-receivable; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/copy-customer; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/credit-card-authorizations; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/sepa-direct-debit-overview; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/assign-free-text-invoice-template-customer; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/create-direct-debit-mandate-customer; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/create-write-off-journal-customer; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/export-letter-credit; https://learn.microsoft.com/dynamics365/finance/localizations/brazil/latam-bra-nfe-certs; https://learn.microsoft.com/dynamics365/finance/localizations/brazil/latam-bra-tax-attributes; https://learn.microsoft.com/dynamics365/finance/localizations/china/set-up-basic-tax-integration-profile-china; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/assign-payment-slip-format-customer-account; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/set-up-customer-accounts-oioubl-electronic-invoicing; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-compensation-customer-vendor-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-entry-certificates; https://learn.microsoft.com/dynamics365/finance/localizations/europe/eur-00012-issue-eu-entry-certificate; https://learn.microsoft.com/dynamics365/finance/localizations/europe/set-up-bank-accounts-iso20022-direct-debits; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-details; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-experience; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-preparation; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-establishments-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-registration-numbers-setup-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00003-naf-codes-siret-numbers; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00004-update-method-payment-customer; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/mx-00007-customer-registration-ids-other-information; https://learn.microsoft.com/dynamics365/finance/localizations/japan/set-up-customer-sales-order-target-consolidated-invoice; https://learn.microsoft.com/dynamics365/finance/localizations/japan/settle-customer-consolidated-invoices-settle-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/norway/no-00002-customer-payment-based-payment-id; https://learn.microsoft.com/dynamics365/finance/localizations/norway/no-00003-customer-vendor-payment-formats; https://learn.microsoft.com/dynamics365/finance/localizations/spain/emea-esp-no-one-time-customer-for-project-contracts; https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/gb-00009-credit-note-settlement-discount; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/create-assign-trading-partner-code-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/trace-item-or-raw-material; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/shelf-life; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/create-edit-sales-quotations; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/set-up-sales-commission-rules; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/trade-agreement-export-posted-lines; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/small-parcel-shipping

Users can manually generate and send customer account statements in Dynamics 365 finance and operations apps, allowing for ad hoc or exception-based communication of account status.

#### Manually process customer account statements (65.50.080.500.010)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Accounts receivable > Customers > All customers > Collect > Customer balances > Statements; Credit and collections > Inquiries and reports > Customer account statement
- Menu item: &mi=Display:CustTableListPage; &mi=Output:CustAccountStatementExtRec
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/collections-credit-accounts-receivable; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/copy-customer; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/credit-card-authorizations; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/sepa-direct-debit-overview; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/assign-free-text-invoice-template-customer; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/create-direct-debit-mandate-customer; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/create-write-off-journal-customer; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/export-letter-credit; https://learn.microsoft.com/dynamics365/finance/localizations/brazil/latam-bra-nfe-certs; https://learn.microsoft.com/dynamics365/finance/localizations/brazil/latam-bra-tax-attributes; https://learn.microsoft.com/dynamics365/finance/localizations/china/set-up-basic-tax-integration-profile-china; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/assign-payment-slip-format-customer-account; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/set-up-customer-accounts-oioubl-electronic-invoicing; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-compensation-customer-vendor-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-entry-certificates; https://learn.microsoft.com/dynamics365/finance/localizations/europe/eur-00012-issue-eu-entry-certificate; https://learn.microsoft.com/dynamics365/finance/localizations/europe/set-up-bank-accounts-iso20022-direct-debits; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-details; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-experience; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-preparation; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-establishments-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-registration-numbers-setup-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00003-naf-codes-siret-numbers; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00004-update-method-payment-customer; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/mx-00007-customer-registration-ids-other-information; https://learn.microsoft.com/dynamics365/finance/localizations/japan/set-up-customer-sales-order-target-consolidated-invoice; https://learn.microsoft.com/dynamics365/finance/localizations/japan/settle-customer-consolidated-invoices-settle-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/norway/no-00002-customer-payment-based-payment-id; https://learn.microsoft.com/dynamics365/finance/localizations/norway/no-00003-customer-vendor-payment-formats; https://learn.microsoft.com/dynamics365/finance/localizations/spain/emea-esp-no-one-time-customer-for-project-contracts; https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/gb-00009-credit-note-settlement-discount; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/create-assign-trading-partner-code-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/trace-item-or-raw-material; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/shelf-life; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/create-edit-sales-quotations; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/set-up-sales-commission-rules; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/trade-agreement-export-posted-lines; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/small-parcel-shipping

Manually run a customer account statement for a specific customer and date range, then print or send it on demand.

Test cases:

- `65.50.080.500.010.100` Run a customer account statement on demand — Prerequisites/setup: Statement setup is configured. The customer has transactions in the period. The user has the Accounts receivable role.

#### Manage Manually process customer account statements (65.50.080.500.100)

- Work item type: System process
- Status: 40 - Published
- Module: Accounts receivable
- Products: Finance
- Menu path: Accounts receivable > Customers > All customers
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-overview

This system process is used to manage Manually process customer account statements as part of  in the Manage credit and collections area of Order to cash. It is typically performed after the related order, invoice, payment, credit, rebate, subscription, service, project, or settlement prerequisite is available and before the accounting, customer balance, or downstream reporting outcome is finalized. The order to cash business user works in Finance, Accounts receivable, Accounts receivable > Customers > All customers to prepare, review, create, process, or validate the transaction according to the organization's policy. Key data usually includes customer account, invoice or transaction reference, amount, currency, dates, payment method, posting profile, tax and financial dimensions, reason codes, settlement marks, approval status, or source-system identifiers depending on the scenario. For example, an organization might use this process to manage manually process customer account statements for a customer invoice, customer payment, project invoice, service order, commerce transaction, or receivables adjustment. Downstream effects can include posted customer transactions, updated open balances, settlement records, credit memos, refund liabilities, revenue recognition entries, commissions, rebates, collection activity, and reporting updates. Common blockers include missing posting setup, inactive customers, closed periods, unmatched payments, incomplete tax setup, invalid dimensions, security restrictions, workflow holds, or source transactions that are not in a billable or refundable state. Analysts should listen for differences in approval ownership, payment and refund channels, invoice source systems, legal-entity scope, settlement policy, integration handoffs, and how exceptions are researched before they affect customer balances.

Test cases:

- `65.50.080.500.100.100` Validate manually process customer account statements — Prerequisites/setup: Confirm that the relevant legal entity, customer account, source transaction, posting setup, tax setup, payment method, financial dimensions, user security, and prerequisite status are available before validating manually process customer account statements. Use representative receivables data for Manually process customer account statements in Dynamics 365 Finance and record environment-specific invoice numbers, customer accounts, payment references, journals, projects, service orders, or channel transactions in the variable reference or test data notes. The test should confirm that the user can complete the process in Finance, Accounts receivable, Accounts receivable > Customers > All customers, that required values and policy controls are enforced, and that the expected customer balance, invoice, payment, credit, refund, settlement, revenue, rebate, or reporting outcome is produced. Level 7 executable steps are pending form and action validation, so this parent Test case should not be treated as a complete click-by-click script until the product surface is confirmed.

### Manually process customer account statements in Dynamics 365 Business Central (65.50.080.501)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Sales
- Products: Business Central
- Menu path: Business Central > Sales > Sales Orders
- Functional area: Functional areas > Customer experience > Sales execution > Order entry
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-manage-customer-collections

This scenario covers Manually process customer account statements in Dynamics 365 Business Central within Order to cash. It captures the business flow, product context, and expected controls before the transaction moves to downstream processing, exception management, invoicing, or reporting.

#### Manage Manually process customer account statements (65.50.080.501.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Sales
- Products: Business Central
- Menu path: Business Central > Sales > Sales Orders
- Functional area: Functional areas > Customer experience > Sales execution > Order entry
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-overview

This system process is used to manage Manually process customer account statements as part of  in the Manage credit and collections area of Order to cash. It is typically performed after the related order, invoice, payment, credit, rebate, subscription, service, project, or settlement prerequisite is available and before the accounting, customer balance, or downstream reporting outcome is finalized. The Business Central finance or sales user works in Business Central, Sales, Business Central > Sales > Sales Orders to prepare, review, create, process, or validate the transaction according to the organization's policy. Key data usually includes customer account, invoice or transaction reference, amount, currency, dates, payment method, posting profile, tax and financial dimensions, reason codes, settlement marks, approval status, or source-system identifiers depending on the scenario. For example, an organization might use this process to manage manually process customer account statements for a customer invoice, customer payment, project invoice, service order, commerce transaction, or receivables adjustment. Downstream effects can include posted customer transactions, updated open balances, settlement records, credit memos, refund liabilities, revenue recognition entries, commissions, rebates, collection activity, and reporting updates. Common blockers include missing posting setup, inactive customers, closed periods, unmatched payments, incomplete tax setup, invalid dimensions, security restrictions, workflow holds, or source transactions that are not in a billable or refundable state. Analysts should listen for differences in approval ownership, payment and refund channels, invoice source systems, legal-entity scope, settlement policy, integration handoffs, and how exceptions are researched before they affect customer balances.

Test cases:

- `65.50.080.501.100.100` Validate manually process customer account statements — Prerequisites/setup: Confirm that the relevant legal entity, customer account, source transaction, posting setup, tax setup, payment method, financial dimensions, user security, and prerequisite status are available before validating manually process customer account statements. Use representative receivables data for Manually process customer account statements in Dynamics 365 Business Central and record environment-specific invoice numbers, customer accounts, payment references, journals, projects, service orders, or channel transactions in the variable reference or test data notes. The test should confirm that the user can complete the process in Business Central, Sales, Business Central > Sales > Sales Orders, that required values and policy controls are enforced, and that the expected customer balance, invoice, payment, credit, refund, settlement, revenue, rebate, or reporting outcome is produced. Level 7 executable steps are pending form and action validation, so this parent Test case should not be treated as a complete click-by-click script until the product surface is confirmed.

### Create import collection notes in Dynamics 365 Finance (65.50.080.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > collection notes (import); System administration > Workspaces > Data management
- Menu item: &mi=Display:CustCollectionsActivitiesListPage
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-manage-customer-collections; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/collections-credit-accounts-receivable; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/set-up-collections

Dynamics 365 finance and operations apps allows users to create and import collection notes, which document interactions and follow-up actions related to overdue accounts. Notes can be entered manually or imported in bulk for tracking and reporting.

#### Create import collection notes (65.50.080.600.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > collection notes (import); System administration > Workspaces > Data management
- Menu item: &mi=Display:CustCollectionsActivitiesListPage
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/finance/accounts-receivable/collections-credit-accounts-receivable; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/set-up-collections

Create or import collection notes/activities in bulk so externally captured collection interactions are recorded against the right customers and transactions.

Test cases:

- `65.50.080.600.100.010` Import and verify collection notes — Prerequisites/setup: A source file/feed of collection notes exists and maps to customers/transactions. The user has the Collections role.
- `65.50.080.600.100.100` Validate import collection notes — Prerequisites/setup: Confirm that the relevant legal entity, customer account, source transaction, posting setup, tax setup, payment method, financial dimensions, user security, and prerequisite status are available before validating import collection notes. Use representative receivables data for Create import collection notes in Dynamics 365 Finance and record environment-specific invoice numbers, customer accounts, payment references, journals, projects, service orders, or channel transactions in the variable reference or test data notes. The test should confirm that the user can complete the process in Finance, System administration, System administration > Workspaces > Data management, that required values and policy controls are enforced, and that the expected customer balance, invoice, payment, credit, refund, settlement, revenue, rebate, or reporting outcome is produced. Level 7 executable steps are pending form and action validation, so this parent Test case should not be treated as a complete click-by-click script until the product surface is confirmed.

### Create letters of credit in Dynamics 365 Finance (65.50.080.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Accounts receivable > Orders > All sales orders (Bank document type = Letter of credit); Cash and bank management / Accounts receivable > Letters of credit; Cash and bank management > Letters of credit; System administration > Workspaces > Data management
- Menu item: &mi=Display:BankLCExport; &mi=Display:BankLCImport
- Functional area: Functional areas > Customer experience > Sales execution > Order entry
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-manage-customer-collections; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/letters-of-credit-import-collections; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/export-letter-credit; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/import-letter-credit

Dynamics 365 finance and operations apps supports the creation and management of letters of credit, which are financial instruments used to guarantee payment to suppliers or customers, often in international trade.

#### Create letters of credit (65.50.080.700.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Accounts receivable > Orders > All sales orders (Bank document type = Letter of credit); Cash and bank management / Accounts receivable > Letters of credit; Cash and bank management > Letters of credit
- Menu item: &mi=Display:BankLCExport; &mi=Display:BankLCImport
- Functional area: Functional areas > Customer experience > Sales execution > Order entry
- References: https://learn.microsoft.com/dynamics365/finance/cash-bank-management/letters-of-credit-import-collections; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/export-letter-credit; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/import-letter-credit

Create an (export) letter of credit as a payment guarantee instrument for a customer transaction, capturing the bank, terms, amount, and linked sales documents.

Test cases:

- `65.50.080.700.100.010` Create and confirm a customer letter of credit — Prerequisites/setup: Letter of credit/bank guarantee feature is enabled. Bank facility and terms exist. The user has the AR/treasury role.
- `65.50.080.700.100.100` Validate letters of credit — Prerequisites/setup: Confirm that the relevant legal entity, customer account, source transaction, posting setup, tax setup, payment method, financial dimensions, user security, and prerequisite status are available before validating letters of credit. Use representative receivables data for Create letters of credit in Dynamics 365 Finance and record environment-specific invoice numbers, customer accounts, payment references, journals, projects, service orders, or channel transactions in the variable reference or test data notes. The test should confirm that the user can complete the process in Finance, System administration, System administration > Workspaces > Data management, that required values and policy controls are enforced, and that the expected customer balance, invoice, payment, credit, refund, settlement, revenue, rebate, or reporting outcome is produced. Level 7 executable steps are pending form and action validation, so this parent Test case should not be treated as a complete click-by-click script until the product surface is confirmed.

### Use copilot to summarize and follow up with customers on issues in Dynamics 365 Finance (65.50.080.800)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Accounts receivable > Customers > All customers; Credit and collections > Collections > Collections coordinator > Copilot; Credit and collections > Collections coordinator workspace > Copilot
- Menu item: &mi=Display:CustCollectionsCoordinatorWorkspaceLanding
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-manage-customer-collections

The Copilot feature in Dynamics 365 finance and operations apps leverages AI to summarize customer issues, suggest follow-up actions, and automate communications, supporting AR teams in managing customer relationships and resolving disputes.

#### Use Copilot to summarize and follow up with customers (65.50.080.800.010)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Collections > Collections coordinator > Copilot; Credit and collections > Collections coordinator workspace > Copilot
- Menu item: &mi=Display:CustCollectionsCoordinatorWorkspaceLanding
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Use Copilot to summarize a customer's collections history and draft personalized follow-up communications, accelerating collector outreach while keeping the human in control of what is sent.

Test cases:

- `65.50.080.800.010.100` Use Copilot to summarize and draft customer follow-up — Prerequisites/setup: Copilot for collections is enabled. The collector has workspace access.

#### Use copilot to summarize and follow up with customers on issues (65.50.080.800.100)

- Work item type: System process
- Status: 40 - Published
- Module: Accounts receivable
- Products: Finance
- Menu path: Accounts receivable > Customers > All customers
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/dynamics365/guidance/business-process-catalog/order-to-cash-manage-credit-and-collections-overview

This system process is used to use copilot to summarize and follow up with customers on issues as part of  in the Manage credit and collections area of Order to cash. It is typically performed after the related order, invoice, payment, credit, rebate, subscription, service, project, or settlement prerequisite is available and before the accounting, customer balance, or downstream reporting outcome is finalized. The order to cash business user works in Finance, Accounts receivable, Accounts receivable > Customers > All customers to prepare, review, create, process, or validate the transaction according to the organization's policy. Key data usually includes customer account, invoice or transaction reference, amount, currency, dates, payment method, posting profile, tax and financial dimensions, reason codes, settlement marks, approval status, or source-system identifiers depending on the scenario. For example, an organization might use this process to manage copilot to summarize and follow up with customers on issues for a customer invoice, customer payment, project invoice, service order, commerce transaction, or receivables adjustment. Downstream effects can include posted customer transactions, updated open balances, settlement records, credit memos, refund liabilities, revenue recognition entries, commissions, rebates, collection activity, and reporting updates. Common blockers include missing posting setup, inactive customers, closed periods, unmatched payments, incomplete tax setup, invalid dimensions, security restrictions, workflow holds, or source transactions that are not in a billable or refundable state. Analysts should listen for differences in approval ownership, payment and refund channels, invoice source systems, legal-entity scope, settlement policy, integration handoffs, and how exceptions are researched before they affect customer balances.

Test cases:

- `65.50.080.800.100.100` Validate copilot to summarize and follow up with customers on issues — Prerequisites/setup: Confirm that the relevant legal entity, customer account, source transaction, posting setup, tax setup, payment method, financial dimensions, user security, and prerequisite status are available before validating copilot to summarize and follow up with customers on issues. Use representative receivables data for Use copilot to summarize and follow up with customers on issues in Dynamics 365 Finance and record environment-specific invoice numbers, customer accounts, payment references, journals, projects, service orders, or channel transactions in the variable reference or test data notes. The test should confirm that the user can complete the process in Finance, Accounts receivable, Accounts receivable > Customers > All customers, that required values and policy controls are enforced, and that the expected customer balance, invoice, payment, credit, refund, settlement, revenue, rebate, or reporting outcome is produced. Level 7 executable steps are pending form and action validation, so this parent Test case should not be treated as a complete click-by-click script until the product surface is confirmed.

### Run collections outreach from Outlook using the Finance agent in Microsoft 365 Copilot (65.50.080.900)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable
- References: https://learn.microsoft.com/copilot/finance/collections/email-summarization
https://learn.microsoft.com/copilot/finance/collections/collections-overview

Accounts receivable staff use the Finance agent in Microsoft 365 Copilot to summarize customer email in Outlook alongside ERP data such as outstanding balances and invoice details, and to draft replies. They save communication summaries and follow-up actions back to the ERP system, which keeps collections records current.
