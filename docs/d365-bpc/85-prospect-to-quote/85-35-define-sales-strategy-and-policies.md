# Define sales strategy and policies (85.35.000.000)

End-to-end process: **Prospect to quote** (85.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 3.2 Develop marketing strategy
- Functional area: Business process catalog > Prospect to quote
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/prospect-to-quote-define-sales-strategy-overview


## Define sales process (85.35.100.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 3.2.3 Define and manage channel strategy
- Functional area: Business process catalog > Prospect to quote

### Define and configure the sales stages within the business process flow in the Dynamics 365 Sales app (85.35.100.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

#### Create and configure a draft business process flow in Dynamics 365 Sales (85.35.100.100.010)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Sales
- Menu path: Power Apps > Solutions > approved unmanaged solution > New > Automation > Process > Business process flow
- Menu item: workflow
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

Define a solution-owned Lead business process flow with its default stage and Description data step. This covers configuration, not progressing a Lead or Opportunity. Questions to ask include: Which approved unmanaged solution owns the definition? How should the initial sales stage and step be named? Listen for indicators such as an approved publisher, a need to retain an inactive review draft, and requests for activation or additional stages that require separate evidence and authorization.

Test cases:

- `85.35.100.100.010.010` Create a draft Lead business process flow — Prerequisites: Existing approved unmanaged solution: d6689987c62179v0. Unique name and generated publisher-prefixed schema name; separate future write approval. Authored catalog test design, not an execution receipt. A separate bounded synthetic fixture corroborated this path on 2026-11-04; these catalog cases have not been executed. No new live-write authorization is conveyed. Use approved synthetic unmanaged Draft fixtures and stop on an unexpected dialog, dependency, validation or permission. No Activate, publishing, role/app changes, ordering, business-record progression or deletion. Foreground the designer; request manual selection if normal controls do not respond, without changing scope.
- `85.35.100.100.010.020` View a saved business process flow stage — Prerequisites: Approved saved unmanaged Draft @FixtureDesignerUrl with the expected single Lead stage; expected Category is unselected. Authored catalog test design, not an execution receipt. A separate bounded synthetic fixture corroborated this path on 2026-11-04; these catalog cases have not been executed. No new live-write authorization is conveyed. Use approved synthetic unmanaged Draft fixtures and stop on an unexpected dialog, dependency, validation or permission. No Activate, publishing, role/app changes, ordering, business-record progression or deletion. Foreground the designer; request manual selection if normal controls do not respond, without changing scope.

#### Maintain stage data-step settings for a business process flow in Dynamics 365 Sales (85.35.100.100.020)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Sales
- Menu path: Power Apps > Solutions > approved unmanaged solution > New > Automation > Process > Business process flow
- Menu item: workflow
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

Inspect a stage's existing data step and maintain its displayed name without changing the field binding, requiredness or order. Questions to ask include: Which field should the step describe? What wording helps users recognize it? Listen for indicators such as a label-only change, accidental changes to requiredness, and requests to insert more steps or execute the process beyond this bounded setup.

Test cases:

- `85.35.100.100.020.010` View a saved business process flow data step — Prerequisites: Approved saved unmanaged Draft fixture; @ExpectedStepName is its authorized current label. Authored catalog test design, not an execution receipt. A separate bounded synthetic fixture corroborated this path on 2026-11-04; these catalog cases have not been executed. No new live-write authorization is conveyed. Use approved synthetic unmanaged Draft fixtures and stop on an unexpected dialog, dependency, validation or permission. No Activate, publishing, role/app changes, ordering, business-record progression or deletion. Foreground the designer; request manual selection if normal controls do not respond, without changing scope.
- `85.35.100.100.020.020` Update a business process flow data-step name — Prerequisites: Same approved unmanaged Draft fixture; @ExpectedStepName equals @OriginalStepName and @UpdatedStepName differs; separate future update approval. Authored catalog test design, not an execution receipt. A separate bounded synthetic fixture corroborated this path on 2026-11-04; these catalog cases have not been executed. No new live-write authorization is conveyed. Use approved synthetic unmanaged Draft fixtures and stop on an unexpected dialog, dependency, validation or permission. No Activate, publishing, role/app changes, ordering, business-record progression or deletion. Foreground the designer; request manual selection if normal controls do not respond, without changing scope.

### Define and configure sales settings in Dynamics 365 Supply Chain Management (85.35.100.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Sales orders
- Menu item: SalesTableListPage
- Functional area: Functional areas > Customer experience > Sales execution > Order entry
- References: https://learn.microsoft.com/dynamics365/commerce/tasks/create-call-center-orders; https://learn.microsoft.com/dynamics365/commerce/tasks/use-continuity-program; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-document-management-files-4; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/data-entities/add-efficiency-in-quote-to-cash-use; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/credit-card-authorizations; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/customer-prepayment-invoice; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/create-sales-order-invoices; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/export-letter-credit; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/letter-guarantee-transaction; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/create-sales-tax-transactions-documents; https://learn.microsoft.com/dynamics365/finance/localizations/china/post-vouchers-other-modules-like-sales-invoices; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-customer-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-sales-invoice-payment-slip; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-entry-certificates; https://learn.microsoft.com/dynamics365/finance/localizations/europe/eur-00012-issue-eu-entry-certificate; https://learn.microsoft.com/dynamics365/finance/localizations/europe/transfer-transactions-intrastat; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00018-daily-interest; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/latam-mex-CFDI-electronic-invoices; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/mx-00010-e-invoicing-cfdi; https://learn.microsoft.com/dynamics365/finance/localizations/japan/set-up-customer-sales-order-target-consolidated-invoice; https://learn.microsoft.com/dynamics365/finance/localizations/malaysia/my-00003-manage-customer-debit-note-credit-note-gst; https://learn.microsoft.com/dynamics365/finance/localizations/malaysia/my-00005-print-gst-tax-invoices; https://learn.microsoft.com/dynamics365/finance/localizations/malaysia/my-00011-02-customer-debit-note-project-sales-2016-11; https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/gb-00002-sales-order; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-date-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-date; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/engineering-scenarios; https://learn.microsoft.com/dynamics365/supply-chain/inventory/pair-transfer-and-sales-lines; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/calculate-delivery-dates-using-ctp; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/keep-supply-for-confirmed-demand; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/optimize-confirmed-dates-for-ctp-line-changes; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/tasks/create-material-plan-co-products; https://learn.microsoft.com/dynamics365/supply-chain/pim/search-products-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-sales-order-configurable-product; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-kanban-rule-kanban-line-event; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-sales-event-kanban-rule; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/lean-pegging-sales-orders; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/auto-charge-sequence-compound; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/copy-lines-between-sales-orders; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/direct-deliveries; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/establishments-on-sales-order-lines; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-batch-serial-numbers; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-change-delete-original-sales-order; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-change-orders; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-currency-conversions; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-master-scheduling; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-orders-and-return-orders; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-orders-in-several-companies; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-packing-slips; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-register-customer-payments-automatically; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-reservations; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-sales-order-for-external-customer; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-sales-order-for-internal-use; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-parameters-to-post-order; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-sync-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-sync-prices-discounts; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-synch-customer-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-synchronize-disposition-codes; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/pay-by-link-with-adyen-connector; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/register-serial-numbers-sales-process; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/sales-orders-faq; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/confirm-sales-orders; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/create-delivery-schedule; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/create-edit-sales-quotations; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/create-purchase-order-sales-order; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/create-sales-orders; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/fulfill-sales-agreements; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/manage-order-holds; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/process-customer-rebates; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/register-sales-commissions; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/ship-orders-direct-deliveries; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/ship-sales-orders-without-warehousing; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-price-attributes-setup; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/auto-update-shipment

This process includes setups such as Source types, qualifying processes, sales processes, distribution rules and related setups, order pools, item sales controls, sales origins, and so on Dynamics 365 Supply Chain Management.

#### Configure sales settings (Define and configure sales settings in Dynamics 365 Supply Chain Management) (85.35.100.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Sales orders
- Menu item: SalesTableListPage
- Functional area: Functional areas > Customer experience > Sales execution > Order entry
- References: https://learn.microsoft.com/dynamics365/commerce/tasks/create-call-center-orders; https://learn.microsoft.com/dynamics365/commerce/tasks/use-continuity-program; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-document-management-files-4; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/data-entities/add-efficiency-in-quote-to-cash-use; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/credit-card-authorizations; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/customer-prepayment-invoice; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/create-sales-order-invoices; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/export-letter-credit; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/letter-guarantee-transaction; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/create-sales-tax-transactions-documents; https://learn.microsoft.com/dynamics365/finance/localizations/china/post-vouchers-other-modules-like-sales-invoices; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-customer-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-sales-invoice-payment-slip; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-entry-certificates; https://learn.microsoft.com/dynamics365/finance/localizations/europe/eur-00012-issue-eu-entry-certificate; https://learn.microsoft.com/dynamics365/finance/localizations/europe/transfer-transactions-intrastat; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00018-daily-interest; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/latam-mex-CFDI-electronic-invoices; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/mx-00010-e-invoicing-cfdi; https://learn.microsoft.com/dynamics365/finance/localizations/japan/set-up-customer-sales-order-target-consolidated-invoice; https://learn.microsoft.com/dynamics365/finance/localizations/malaysia/my-00003-manage-customer-debit-note-credit-note-gst; https://learn.microsoft.com/dynamics365/finance/localizations/malaysia/my-00005-print-gst-tax-invoices; https://learn.microsoft.com/dynamics365/finance/localizations/malaysia/my-00011-02-customer-debit-note-project-sales-2016-11; https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/gb-00002-sales-order; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-date-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-date; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/engineering-scenarios; https://learn.microsoft.com/dynamics365/supply-chain/inventory/pair-transfer-and-sales-lines; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/calculate-delivery-dates-using-ctp; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/keep-supply-for-confirmed-demand; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/optimize-confirmed-dates-for-ctp-line-changes; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/tasks/create-material-plan-co-products; https://learn.microsoft.com/dynamics365/supply-chain/pim/search-products-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-sales-order-configurable-product; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-kanban-rule-kanban-line-event; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-sales-event-kanban-rule; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/lean-pegging-sales-orders; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/auto-charge-sequence-compound; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/copy-lines-between-sales-orders; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/direct-deliveries; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/establishments-on-sales-order-lines; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-batch-serial-numbers; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-change-delete-original-sales-order; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-change-orders; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-currency-conversions; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-master-scheduling; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-orders-and-return-orders; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-orders-in-several-companies; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-packing-slips; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-register-customer-payments-automatically; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-reservations; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-sales-order-for-external-customer; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-sales-order-for-internal-use; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-parameters-to-post-order; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-sync-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-sync-prices-discounts; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-synch-customer-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-synchronize-disposition-codes; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/pay-by-link-with-adyen-connector; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/register-serial-numbers-sales-process; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/sales-orders-faq; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/confirm-sales-orders; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/create-delivery-schedule; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/create-edit-sales-quotations; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/create-purchase-order-sales-order; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/create-sales-orders; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/fulfill-sales-agreements; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/manage-order-holds; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/process-customer-rebates; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/register-sales-commissions; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/ship-orders-direct-deliveries; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/ship-sales-orders-without-warehousing; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-price-attributes-setup; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/auto-update-shipment

On the Sales order details page, perform the work that backs "Define and configure sales settings in Dynamics 365 Supply Chain Management".

Test cases:

- `85.35.100.200.100.100` Create a Sales order details record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `85.35.100.200.100.200` View a Sales order details record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `85.35.100.200.100.400` Delete a Sales order details record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Create and maintain lead type values in Dynamics 365 Supply Chain Management (85.35.100.200.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Leads > Lead types
- Menu item: $mi=Display:smmLeadType
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

Create and maintain the lead type values exposed on the Lead types setup grid. Use governed values that remain meaningful for classification and reporting, and review existing use before deleting a value.

Test cases:

- `85.35.100.200.200.100` Create a lead type — Use the captured New action and grid controls to enter one lead type row. No uncaptured Save or confirmation action is asserted.
- `85.35.100.200.200.200` View a lead type — Read the captured fields on an existing lead type row without changing it.
- `85.35.100.200.200.300` Delete a lead type — Invoke the exact captured Delete action for a selected lead type row and stop before any uncaptured confirmation surface.

#### Create and maintain lead priority values in Dynamics 365 Supply Chain Management (85.35.100.200.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Leads > Priority
- Menu item: $mi=Display:smmLeadPriority
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

Create and maintain the lead priority values exposed on the Priority setup grid. Use governed values that remain meaningful for classification and reporting, and review existing use before deleting a value.

Test cases:

- `85.35.100.200.300.100` Create a lead priority — Use the captured New action and grid controls to enter one lead priority row. No uncaptured Save or confirmation action is asserted.
- `85.35.100.200.300.200` View a lead priority — Read the captured fields on an existing lead priority row without changing it.
- `85.35.100.200.300.300` Delete a lead priority — Invoke the exact captured Delete action for a selected lead priority row and stop before any uncaptured confirmation surface.

#### Create and maintain lead rating values in Dynamics 365 Supply Chain Management (85.35.100.200.400)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Leads > Rating
- Menu item: $mi=Display:smmLeadRating
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

Create and maintain the lead rating values exposed on the Rating setup grid. Use governed values that remain meaningful for classification and reporting, and review existing use before deleting a value.

Test cases:

- `85.35.100.200.400.100` Create a lead rating — Use the captured New action and grid controls to enter one lead rating row. No uncaptured Save or confirmation action is asserted.
- `85.35.100.200.400.200` View a lead rating — Read the captured fields on an existing lead rating row without changing it.
- `85.35.100.200.400.300` Delete a lead rating — Invoke the exact captured Delete action for a selected lead rating row and stop before any uncaptured confirmation surface.

#### Create and maintain opportunity probability values in Dynamics 365 Supply Chain Management (85.35.100.200.500)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Opportunities > Probability
- Menu item: $mi=Display:smmQuotationProbabilityGroup
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

Create and maintain the opportunity probability values exposed on the Probability setup grid. Use governed values that remain meaningful for classification and reporting, and review existing use before deleting a value.

Test cases:

- `85.35.100.200.500.100` Create a opportunity probability — Use the captured New action and grid controls to enter one opportunity probability row. No uncaptured Save or confirmation action is asserted.
- `85.35.100.200.500.200` View a opportunity probability — Read the captured fields on an existing opportunity probability row without changing it.
- `85.35.100.200.500.300` Delete a opportunity probability — Invoke the exact captured Delete action for a selected opportunity probability row and stop before any uncaptured confirmation surface.

#### Create and maintain opportunity prognosis values in Dynamics 365 Supply Chain Management (85.35.100.200.600)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Opportunities > Prognosis
- Menu item: $mi=Display:smmQuotationPrognosisGroup
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

Create and maintain the opportunity prognosis values exposed on the Prognosis setup grid. Use governed values that remain meaningful for classification and reporting, and review existing use before deleting a value.

Test cases:

- `85.35.100.200.600.100` Create a opportunity prognosis — Use the captured New action and grid controls to enter one opportunity prognosis row. No uncaptured Save or confirmation action is asserted.
- `85.35.100.200.600.200` View a opportunity prognosis — Read the captured fields on an existing opportunity prognosis row without changing it.
- `85.35.100.200.600.300` Delete a opportunity prognosis — Invoke the exact captured Delete action for a selected opportunity prognosis row and stop before any uncaptured confirmation surface.

#### Create and maintain sales processes in Dynamics 365 Supply Chain Management (85.35.100.200.700)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Opportunities > Sales process
- Menu item: $mi=Display:smmProcessSalesDefinition
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

Create and maintain sales process definitions exposed on the Sales process grid. Review the captured responsibilities and process details before activation, and use the opportunity inquiry only in its owning opportunity process.

Test cases:

- `85.35.100.200.700.100` Create a sales process — Use the captured New action and grid controls to enter one sales process row. No uncaptured Save or confirmation action is asserted.
- `85.35.100.200.700.200` View a sales process — Read the captured fields on an existing sales process row without changing it.
- `85.35.100.200.700.300` Delete a sales process — Invoke the exact captured Delete action for a selected sales process row and stop before any uncaptured confirmation surface.
- `85.35.100.200.700.400` Open sales process details — Invoke the exact captured Details action for a selected sales process and stop at the uncaptured launched surface.

#### Create and maintain sales quotation document introductions in Dynamics 365 Supply Chain Management (85.35.100.200.800)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Quotations > Document introductions
- Menu item: $mi=Display:smmQuotationDocuIntroGroup
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

Create and maintain named document introduction values exposed on the sales quotation Document introductions setup grid, and review existing use before invoking Delete.

Test cases:

- `85.35.100.200.800.100` Create a document introduction — Use the captured New action and grid controls to enter one document introduction row. No uncaptured Save or confirmation action is asserted.
- `85.35.100.200.800.200` View a document introduction — Read the captured fields on an existing document introduction row without changing it.
- `85.35.100.200.800.300` Delete a document introduction — Invoke the exact captured Delete action for a selected document introduction row and stop before any uncaptured confirmation surface.

#### Create and maintain sales quotation types in Dynamics 365 Supply Chain Management (85.35.100.200.900)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Quotations > Type
- Menu item: $mi=Display:SalesQuotationTypeGroup
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

Create and maintain the type values exposed on the sales quotation Type setup grid. Use governed type codes and descriptions, and review existing use before invoking Delete.

Test cases:

- `85.35.100.200.900.100` Create a quotation type — Use the captured New action and grid controls to enter one quotation type row. No uncaptured Save or confirmation action is asserted.
- `85.35.100.200.900.200` View a quotation type — Read the captured fields on an existing quotation type row without changing it.
- `85.35.100.200.900.300` Delete a quotation type — Invoke the exact captured Delete action for a selected quotation type row and stop before any uncaptured confirmation surface.

### Use SMS to define sales channels in Dynamics 365 customer engagement apps (85.35.100.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

This process includes setups such as Source types, qualifying processes, sales processes, distribution rules and related setups, order pools, item sales controls, sales origins, and so on Dynamics 365 Supply Chain Management.

### Use What's App to define sales channels in Dynamics 365 customer engagement apps (85.35.100.500)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

## Define sales teams (85.35.200.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 3.2.3 Define and manage channel strategy
- Functional area: Business process catalog > Prospect to quote

### Define and configure goal management in Dynamics 365 Sales (85.35.200.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

#### Create and configure a goal metric in Dynamics 365 Sales (85.35.200.100.010)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: App settings
- Products: Sales
- Menu path: Sales Hub > App Settings > Performance management > Goal Metrics
- Menu item: metric
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

Define the measure used to express and track sales goals, including its amount type and business description. Questions to ask include: Which measure represents success for each sales team? What precision do targets need? How should the business explain this measure to goal owners? Listen for indicators such as monetary versus quantity measures, inconsistent definitions across teams, and requests to change a metric type after use.

Test cases:

- `85.35.200.100.010.010` Create an Amount/Money goal metric — Prerequisites: Authorized Sales Hub setup access; unique @MetricName; use a synthetic test environment; no stretch tracking. Not executed. Authored expected results are test-design assertions, not observed persistence. No live-write approval is conveyed. Bind variables to approved synthetic fixtures; stop on an unprofiled dialog, changed label, unexpected validation, or missing permission. Do not alter built-in fixtures. Navigation assumes Sales is the starting area; stop and establish that precondition if the app remembers another area.
- `85.35.200.100.010.020` View a goal metric — Prerequisites: Bind @MetricRecordUrl to an approved saved synthetic Amount/Money metric with @MetricDescription. Not executed. Authored expected results are test-design assertions, not observed persistence. No live-write approval is conveyed. Bind variables to approved synthetic fixtures; stop on an unprofiled dialog, changed label, unexpected validation, or missing permission. Do not alter built-in fixtures. Navigation assumes Sales is the starting area; stop and establish that precondition if the app remembers another area.
- `85.35.200.100.010.030` Update a goal metric description — Prerequisites: Approved synthetic @MetricRecordUrl; Description currently @MetricDescription; editing this fixture is separately authorized. Not executed. Authored expected results are test-design assertions, not observed persistence. No live-write approval is conveyed. Bind variables to approved synthetic fixtures; stop on an unprofiled dialog, changed label, unexpected validation, or missing permission. Do not alter built-in fixtures. Navigation assumes Sales is the starting area; stop and establish that precondition if the app remembers another area.

#### Add rollup fields to a goal metric in Dynamics 365 Sales (85.35.200.100.020)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: App settings
- Products: Sales
- Menu path: Sales Hub > App Settings > Performance management > Goal Metrics > Rollup Fields
- Menu item: rollupfield
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

Specify which sales records, values and dates contribute to a goal metric. Questions to ask include: Which source value should count toward achievement? Which record states qualify? Which business date places the amount in a goal period? Listen for indicators such as confusion between estimated and actual revenue, inconsistent close-date rules, and a need for separate rollup measures.

Test cases:

- `85.35.200.100.020.010` Create a rollup field from a goal metric — Prerequisites: Approved synthetic @RollupParentMetricUrl with Actual/In-progress slots occupied and Custom Rollup Field (Money) available; no existing Custom child. Not executed. Authored expected results are test-design assertions, not observed persistence. No live-write approval is conveyed. Bind variables to approved synthetic fixtures; stop on an unprofiled dialog, changed label, unexpected validation, or missing permission. Do not alter built-in fixtures. Navigation assumes Sales is the starting area; stop and establish that precondition if the app remembers another area.
- `85.35.200.100.020.020` View a goal metric rollup field — Prerequisites: Bind @RollupFieldUrl to an approved synthetic saved Actual (Money) fixture with the documented source/date values. Not executed. Authored expected results are test-design assertions, not observed persistence. No live-write approval is conveyed. Bind variables to approved synthetic fixtures; stop on an unprofiled dialog, changed label, unexpected validation, or missing permission. Do not alter built-in fixtures. Navigation assumes Sales is the starting area; stop and establish that precondition if the app remembers another area.
- `85.35.200.100.020.030` Update a goal metric rollup date field — Prerequisites: Approved synthetic @RollupFieldUrl, initially Actual Close Date; do not bind to the inspected built-in metric's child. Not executed. Authored expected results are test-design assertions, not observed persistence. No live-write approval is conveyed. Bind variables to approved synthetic fixtures; stop on an unprofiled dialog, changed label, unexpected validation, or missing permission. Do not alter built-in fixtures. Navigation assumes Sales is the starting area; stop and establish that precondition if the app remembers another area.

#### Create and configure a goal rollup query in Dynamics 365 Sales (85.35.200.100.030)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: App settings
- Products: Sales
- Menu path: Sales Hub > App Settings > Performance management > Rollup Queries
- Menu item: goalrollupquery
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

Define a reusable record scope for goal rollups only when the business needs that scope. Questions to ask include: Which records should contribute to a goal? When is the complete account population appropriate? Who approves the inclusion boundaries? Listen for indicators such as intentionally unrestricted account scope, exceptions requiring filters, and a need to share a consistent rollup population.

Test cases:

- `85.35.200.100.030.010` Create an unfiltered Account rollup query — Prerequisites: Explicit business approval for ALL accounts in the test scope; unique @QueryName; prefilled Owner is @ExpectedOwner. Stop if filtering is required. Not executed. Authored expected results are test-design assertions, not observed persistence. No live-write approval is conveyed. Bind variables to approved synthetic fixtures; stop on an unprofiled dialog, changed label, unexpected validation, or missing permission. Do not alter built-in fixtures. Navigation assumes Sales is the starting area; stop and establish that precondition if the app remembers another area.

#### Maintain goal rollup cadence settings in Dynamics 365 Sales (85.35.200.100.040)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: App settings
- Products: Sales
- Menu path: Sales Hub > App Settings > Performance management > Goal Settings
- Menu item: organization
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

Set the organization-wide refresh cadence and the interval for stopping rollups after a goal ends. Questions to ask include: How quickly must goal achievement reflect source changes? How long after a period ends should late changes affect achievement? Who approves changes to the common cadence? Listen for indicators such as late-closing sales, competing freshness expectations, and a need for consistent reporting cutoffs.

Test cases:

- `85.35.200.100.040.010` View goal rollup cadence settings — Prerequisites: Read access to Goal Settings; approved expected baselines @OriginalStopDays and @OriginalRecurrenceHours. Not executed. Authored expected results are test-design assertions, not observed persistence. No live-write approval is conveyed. Bind variables to approved synthetic fixtures; stop on an unprofiled dialog, changed label, unexpected validation, or missing permission. Do not alter built-in fixtures. Navigation assumes Sales is the starting area; stop and establish that precondition if the app remembers another area.
- `85.35.200.100.040.020` Update goal rollup cadence settings — Prerequisites: Separate approval to change organization-wide settings in an isolated test environment; capture both original values; numeric acceptance remains untested. Not executed. Authored expected results are test-design assertions, not observed persistence. No live-write approval is conveyed. Bind variables to approved synthetic fixtures; stop on an unprofiled dialog, changed label, unexpected validation, or missing permission. Do not alter built-in fixtures. Navigation assumes Sales is the starting area; stop and establish that precondition if the app remembers another area.

### Define and configure forecast management  in Dynamics 365 Sales (85.35.200.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

### Define sales teams in Dynamics 365 Business Central (85.35.200.201)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

### Select the salesperson and sales taker on a sales order in Dynamics 365 Business Central (85.35.200.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

### Define sales unit/teams and responsibilities in Dynamics 365 Supply Chain Management (85.35.200.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Organization administration > Setup > Teams
- Menu item: OMTeam
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

#### Define sales teams (Define sales unit/teams and responsibilities in Dynamics 365 Supply Chain Management) (85.35.200.400.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Organization administration > Setup > Teams
- Menu item: OMTeam
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

On the Teams page, perform the work that backs "Define sales unit/teams and responsibilities in Dynamics 365 Supply Chain Management".

Test cases:

- `85.35.200.400.100.100` Create a Teams record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `85.35.200.400.100.200` View a Teams record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `85.35.200.400.100.300` Update a Teams record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `85.35.200.400.100.400` Delete a Teams record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure responsibilities in Dynamics 365 Supply Chain Management (85.35.200.400.610)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Sales management > Responsibilities
- Menu item: smmResponsibilityGroup
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

Responsibilities define the sales-management roles that can be associated with business records and activities in Dynamics 365 Supply Chain Management. Sales administrators create a responsibility with a clear business meaning, then identify where it is applicable, including contexts such as customers, prospects, leads, opportunities, campaigns, call lists, cases, vendors, or sales units. This lets teams describe who contributes to a relationship or selling process without relying only on job titles or free text. Keep the list aligned with actual accountability, distinguish responsibilities that drive different reporting or ownership decisions, and avoid duplicates that merely use alternate wording. Validate each value on representative records and confirm that users understand when to select it. Questions to ask include which forms of accountability must be visible across the sales lifecycle, where responsibilities differ from formal positions, and who maintains changes. Listen for indicators such as unclear account ownership, responsibilities tracked in notes, duplicate role labels, inconsistent use across record types, or reporting that cannot explain who contributed to an outcome. Owner mapping requires review before publication.

Test cases:

- `85.35.200.400.610.100` Create responsibilities — Create procedure for responsibilities using the cached Responsibilities form profile.
- `85.35.200.400.610.200` Delete responsibilities — Delete procedure for responsibilities using the cached Responsibilities form profile.

#### Create and configure source types in Dynamics 365 Supply Chain Management (85.35.200.400.620)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Sales management > Source types
- Menu item: smmSourceType
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

Source types classify how leads and opportunities originate in Dynamics 365 Supply Chain Management. Sales and marketing administrators create a source type and description for each stable acquisition channel or referral category the organization needs to analyze, then maintain the available options associated with that type. The design should distinguish meaningful origins such as campaigns, events, partner referrals, web inquiries, or other approved channels without creating a new value for every individual activity. Use names that salespeople can select consistently, define ownership for changes, and align the classifications with campaign and pipeline reporting. Retire obsolete options carefully so historical records remain interpretable. Validate the values on representative leads and opportunities and confirm that reports group them as intended. Questions to ask include which acquisition channels influence investment decisions, how source information is captured before sales accepts a lead, and who resolves ambiguous origins. Listen for indicators such as free-text sources, duplicate channels, excessive use of an unknown value, missing partner attribution, or campaign results that cannot be reconciled with opportunities. Owner mapping requires review before publication.

Test cases:

- `85.35.200.400.620.100` Create source types — Create procedure for source types using the cached Source types form profile.
- `85.35.200.400.620.200` Open Add for source types — Add procedure for source types using the cached Source types form profile.
- `85.35.200.400.620.300` Open Remove for source types — Remove procedure for source types using the cached Source types form profile.

## Define sales channels (85.35.300.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Commerce
- APQC: 3.2.3 Define and manage channel strategy
- Functional area: Business process catalog > Prospect to quote

### Create brick-and-mortar sales channels in Dynamics 365 Commerce (85.35.300.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Commerce
- Menu path: Retail and Commerce > Channels > Stores > All stores
- Menu item: RetailStoreTable
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management
- References: https://learn.microsoft.com/dynamics365/commerce/Order-fulfillment-POS-setup; https://learn.microsoft.com/dynamics365/commerce/add-recommendations-control-pos-screen; https://learn.microsoft.com/dynamics365/commerce/cash-denominations; https://learn.microsoft.com/dynamics365/commerce/define-channel-specific-discounts; https://learn.microsoft.com/dynamics365/commerce/dev-itpro/retail-peripheral-simulator; https://learn.microsoft.com/dynamics365/commerce/dev-itpro/retail-store-scale-unit-configuration-installation; https://learn.microsoft.com/dynamics365/commerce/dev-itpro/retail-store-scale-unit-download-install; https://learn.microsoft.com/dynamics365/commerce/pos-application-user-language-settings; https://learn.microsoft.com/dynamics365/commerce/product-recommendations-demo-data; https://learn.microsoft.com/dynamics365/commerce/tasks/base-price-trade-agreements; https://learn.microsoft.com/dynamics365/commerce/tasks/payment-configurations-retail-statements; https://learn.microsoft.com/dynamics365/commerce/tasks/store-configurations-retail-statements; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/sales-tax-assignment-overrides

#### Create sales channels (Create brick-and-mortar sales channels in Dynamics 365 Commerce) (85.35.300.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Commerce
- Menu path: Retail and Commerce > Channels > Stores > All stores
- Menu item: RetailStoreTable
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management
- References: https://learn.microsoft.com/dynamics365/commerce/Order-fulfillment-POS-setup; https://learn.microsoft.com/dynamics365/commerce/add-recommendations-control-pos-screen; https://learn.microsoft.com/dynamics365/commerce/cash-denominations; https://learn.microsoft.com/dynamics365/commerce/define-channel-specific-discounts; https://learn.microsoft.com/dynamics365/commerce/dev-itpro/retail-peripheral-simulator; https://learn.microsoft.com/dynamics365/commerce/dev-itpro/retail-store-scale-unit-configuration-installation; https://learn.microsoft.com/dynamics365/commerce/dev-itpro/retail-store-scale-unit-download-install; https://learn.microsoft.com/dynamics365/commerce/pos-application-user-language-settings; https://learn.microsoft.com/dynamics365/commerce/product-recommendations-demo-data; https://learn.microsoft.com/dynamics365/commerce/tasks/base-price-trade-agreements; https://learn.microsoft.com/dynamics365/commerce/tasks/payment-configurations-retail-statements; https://learn.microsoft.com/dynamics365/commerce/tasks/store-configurations-retail-statements; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/sales-tax-assignment-overrides

On the Stores page, perform the work that backs "Create brick-and-mortar sales channels in Dynamics 365 Commerce".

Test cases:

- `85.35.300.200.100.100` Create a Stores record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `85.35.300.200.100.200` View a Stores record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `85.35.300.200.100.300` Update a Stores record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `85.35.300.200.100.400` Delete a Stores record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Create call center sales channels in Dynamics 365 Commerce (85.35.300.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Commerce
- Menu path: Retail and Commerce > Channels > Stores > All stores
- Menu item: RetailStoreTable
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management
- References: https://learn.microsoft.com/dynamics365/commerce/Order-fulfillment-POS-setup; https://learn.microsoft.com/dynamics365/commerce/add-recommendations-control-pos-screen; https://learn.microsoft.com/dynamics365/commerce/cash-denominations; https://learn.microsoft.com/dynamics365/commerce/define-channel-specific-discounts; https://learn.microsoft.com/dynamics365/commerce/dev-itpro/retail-peripheral-simulator; https://learn.microsoft.com/dynamics365/commerce/dev-itpro/retail-store-scale-unit-configuration-installation; https://learn.microsoft.com/dynamics365/commerce/dev-itpro/retail-store-scale-unit-download-install; https://learn.microsoft.com/dynamics365/commerce/pos-application-user-language-settings; https://learn.microsoft.com/dynamics365/commerce/product-recommendations-demo-data; https://learn.microsoft.com/dynamics365/commerce/tasks/base-price-trade-agreements; https://learn.microsoft.com/dynamics365/commerce/tasks/payment-configurations-retail-statements; https://learn.microsoft.com/dynamics365/commerce/tasks/store-configurations-retail-statements; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/sales-tax-assignment-overrides

#### Create sales channels (Create call center sales channels in Dynamics 365 Commerce) (85.35.300.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Commerce
- Menu path: Retail and Commerce > Channels > Stores > All stores
- Menu item: RetailStoreTable
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management
- References: https://learn.microsoft.com/dynamics365/commerce/Order-fulfillment-POS-setup; https://learn.microsoft.com/dynamics365/commerce/add-recommendations-control-pos-screen; https://learn.microsoft.com/dynamics365/commerce/cash-denominations; https://learn.microsoft.com/dynamics365/commerce/define-channel-specific-discounts; https://learn.microsoft.com/dynamics365/commerce/dev-itpro/retail-peripheral-simulator; https://learn.microsoft.com/dynamics365/commerce/dev-itpro/retail-store-scale-unit-configuration-installation; https://learn.microsoft.com/dynamics365/commerce/dev-itpro/retail-store-scale-unit-download-install; https://learn.microsoft.com/dynamics365/commerce/pos-application-user-language-settings; https://learn.microsoft.com/dynamics365/commerce/product-recommendations-demo-data; https://learn.microsoft.com/dynamics365/commerce/tasks/base-price-trade-agreements; https://learn.microsoft.com/dynamics365/commerce/tasks/payment-configurations-retail-statements; https://learn.microsoft.com/dynamics365/commerce/tasks/store-configurations-retail-statements; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/sales-tax-assignment-overrides

On the Stores page, perform the work that backs "Create call center sales channels in Dynamics 365 Commerce".

Test cases:

- `85.35.300.300.100.100` Create a Stores record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `85.35.300.300.100.200` View a Stores record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `85.35.300.300.100.300` Update a Stores record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `85.35.300.300.100.400` Delete a Stores record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Create online sales channels in Dynamics 365 Commerce (85.35.300.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Commerce
- Menu path: Retail and Commerce > Channels > Stores > All stores
- Menu item: RetailStoreTable
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management
- References: https://learn.microsoft.com/dynamics365/commerce/Order-fulfillment-POS-setup; https://learn.microsoft.com/dynamics365/commerce/add-recommendations-control-pos-screen; https://learn.microsoft.com/dynamics365/commerce/cash-denominations; https://learn.microsoft.com/dynamics365/commerce/define-channel-specific-discounts; https://learn.microsoft.com/dynamics365/commerce/dev-itpro/retail-peripheral-simulator; https://learn.microsoft.com/dynamics365/commerce/dev-itpro/retail-store-scale-unit-configuration-installation; https://learn.microsoft.com/dynamics365/commerce/dev-itpro/retail-store-scale-unit-download-install; https://learn.microsoft.com/dynamics365/commerce/pos-application-user-language-settings; https://learn.microsoft.com/dynamics365/commerce/product-recommendations-demo-data; https://learn.microsoft.com/dynamics365/commerce/tasks/base-price-trade-agreements; https://learn.microsoft.com/dynamics365/commerce/tasks/payment-configurations-retail-statements; https://learn.microsoft.com/dynamics365/commerce/tasks/store-configurations-retail-statements; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/sales-tax-assignment-overrides

#### Create sales channels (Create online sales channels in Dynamics 365 Commerce) (85.35.300.400.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Commerce
- Menu path: Retail and Commerce > Channels > Stores > All stores
- Menu item: RetailStoreTable
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management
- References: https://learn.microsoft.com/dynamics365/commerce/Order-fulfillment-POS-setup; https://learn.microsoft.com/dynamics365/commerce/add-recommendations-control-pos-screen; https://learn.microsoft.com/dynamics365/commerce/cash-denominations; https://learn.microsoft.com/dynamics365/commerce/define-channel-specific-discounts; https://learn.microsoft.com/dynamics365/commerce/dev-itpro/retail-peripheral-simulator; https://learn.microsoft.com/dynamics365/commerce/dev-itpro/retail-store-scale-unit-configuration-installation; https://learn.microsoft.com/dynamics365/commerce/dev-itpro/retail-store-scale-unit-download-install; https://learn.microsoft.com/dynamics365/commerce/pos-application-user-language-settings; https://learn.microsoft.com/dynamics365/commerce/product-recommendations-demo-data; https://learn.microsoft.com/dynamics365/commerce/tasks/base-price-trade-agreements; https://learn.microsoft.com/dynamics365/commerce/tasks/payment-configurations-retail-statements; https://learn.microsoft.com/dynamics365/commerce/tasks/store-configurations-retail-statements; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/sales-tax-assignment-overrides

On the Stores page, perform the work that backs "Create online sales channels in Dynamics 365 Commerce".

Test cases:

- `85.35.300.400.100.100` Create a Stores record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `85.35.300.400.100.200` View a Stores record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `85.35.300.400.100.300` Update a Stores record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `85.35.300.400.100.400` Delete a Stores record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

## Determine sales targets (85.35.400.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 3.2.3 Define and manage channel strategy
- Functional area: Business process catalog > Prospect to quote

### Create sales targets in Dynamics 365 Supply Chain Management (85.35.400.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Periodic > Sales targets
- Menu item: smmSalesTarget
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning

#### Create sales targets (Create sales targets in Dynamics 365 Supply Chain Management) (85.35.400.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Periodic > Sales targets
- Menu item: smmSalesTarget
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning

On the Update sales target page, perform the work that backs "Create sales targets in Dynamics 365 Supply Chain Management".

Test cases:

- `85.35.400.100.100.200` View a Update sales target record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `85.35.400.100.100.300` Update a Update sales target record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Create sales targets in Dynamics 365 Sales (85.35.400.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning

#### Create and configure a sales goal target in Dynamics 365 Sales (85.35.400.200.010)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: App settings
- Products: Sales
- Menu path: Sales Hub > App Settings > Performance management > Goals
- Menu item: goal
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning

Create a monetary sales goal for an authorized owner and fiscal period using an existing goal metric. Questions to ask include: How are target amounts agreed with goal owners? Which fiscal period should each target cover? How should ownership and management accountability be represented? Listen for indicators such as monetary targets, established fiscal periods, and a need to distinguish sales targets from metric definitions.

Test cases:

- `85.35.400.200.010.010` Create a monetary sales goal target — Prerequisites: Existing authorized Amount/Money @GoalMetric without stretch tracking: hard prerequisite d6689987c62153v0. Unique @GoalName; prefilled Goal Owner/Manager match approved bindings; fiscal defaults match @FiscalPeriod/@FiscalYear. Not executed. Authored expected results are test-design assertions, not observed persistence. No live-write approval is conveyed. Bind variables to approved synthetic fixtures; stop on an unprofiled dialog, changed label, unexpected validation, or missing permission. Do not alter built-in fixtures. Navigation assumes Sales is the starting area; stop and establish that precondition if the app remembers another area.

## Establish sales commission and incentive structures (85.35.500.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 3.2.3 Define and manage channel strategy
- Functional area: Business process catalog > Prospect to quote

### Establish sales person commissions in Dynamics 365 Supply Chain Management (85.35.500.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Commissions > Royalties
- Menu item: MCRRoyaltyTable
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/broker-contract

#### Set up sales commissions and royalties (Establish sales person commissions in Dynamics 365 Supply Chain Management) (85.35.500.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Commissions > Royalties
- Menu item: MCRRoyaltyTable
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/broker-contract

On the Royalty agreements page, perform the work that backs "Establish sales person commissions in Dynamics 365 Supply Chain Management".

Test cases:

- `85.35.500.100.100.100` Create a Royalty agreements record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `85.35.500.100.100.200` View a Royalty agreements record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Establish broker commissions in Dynamics 365 Supply Chain Management (85.35.500.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Commissions > Royalties
- Menu item: MCRRoyaltyTable
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/broker-contract

#### Set up sales commissions and royalties (Establish broker commissions in Dynamics 365 Supply Chain Management) (85.35.500.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Commissions > Royalties
- Menu item: MCRRoyaltyTable
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/broker-contract

On the Royalty agreements page, perform the work that backs "Establish broker commissions in Dynamics 365 Supply Chain Management".

Test cases:

- `85.35.500.200.100.100` Create a Royalty agreements record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `85.35.500.200.100.200` View a Royalty agreements record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Establish royalty commissions in Dynamics 365 Supply Chain Management (85.35.500.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Commissions > Royalties
- Menu item: MCRRoyaltyTable
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/broker-contract

#### Set up sales commissions and royalties (Establish royalty commissions in Dynamics 365 Supply Chain Management) (85.35.500.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Commissions > Royalties
- Menu item: MCRRoyaltyTable
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/broker-contract

On the Royalty agreements page, perform the work that backs "Establish royalty commissions in Dynamics 365 Supply Chain Management".

Test cases:

- `85.35.500.300.100.100` Create a Royalty agreements record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `85.35.500.300.100.200` View a Royalty agreements record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
