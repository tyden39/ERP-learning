# Manage project financials (80.50.000.000)

End-to-end process: **Project to profit** (80.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Project Operations
- APQC: 9.2 Perform revenue accounting
- Functional area: Business process catalog > Project to profit
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/project-to-profit-manage-project-financials-overview

The manage project financials business process area focuses on managing the financial data that is associated with project-related activities. It involves generating, processing, and reviewing invoices according to contractual arrangements. It also involves tracking payments, managing project budgets, adjusting project transactions, and recognizing project revenue. The manage project financials business process ensures the accuracy of the financial data that is linked to the project. In this way, it also ensures a healthy cash flow for your organization.

Manage project financials is an essential step in the project to profit end-to-end business process flow. Maintaining a structured and well-defined approach to project financial management is critical for preventing financial risks and payment delays. It also helps ensure control and successful completion of project tasks in your organization.

The manage project financials business process should be outlined and incorporated into the overall implementation during the planning phase. The planning phase typically occurs at the project's launch. It involves setting project goals, defining project scope, and developing a detailed project plan.


## Correct project transactions (80.50.030.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.2.5 Manage and process adjustments/deductions
- Functional area: Business process catalog > Project to profit

### Adjust project transactions (in mass) in Dynamics 365 Project Operations for manufacturing (80.50.030.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

This scenario enables users to perform mass adjustments to project transactions within Dynamics 365 Project Operations for stocked/production-based deployments. It allows finance and project accounting teams to select multiple posted transactions—such as costs, revenues, or hours—and apply bulk corrections or reclassifications. This is typically used to address systemic errors, allocation changes, or to comply with updated project structures or financial dimensions. The process ensures auditability by tracking all adjustments and maintaining a clear history of original and adjusted entries.

#### Manage projects (Adjust project transactions (in mass) in Dynamics 365 Project Operations for manufacturing) (80.50.030.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Adjust project transactions (in mass) in Dynamics 365 Project Operations for manufacturing".

Test cases:

- `80.50.030.100.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.030.100.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.030.100.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.030.100.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Create adjustments in Dynamics 365 Project Operations for manufacturing (80.50.030.150)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

This scenario covers the creation of individual or batch adjustments to project transactions in Dynamics 365 Project Operations for stocked/production-based deployments. Adjustments may include correcting transaction amounts, changing project or task associations, or updating financial dimensions. The process is designed to ensure that all changes are properly documented, reversible, and compliant with internal controls and audit requirements.

#### Manage projects (Create adjustments in Dynamics 365 Project Operations for manufacturing) (80.50.030.150.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Create adjustments in Dynamics 365 Project Operations for manufacturing".

Test cases:

- `80.50.030.150.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.030.150.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.030.150.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.030.150.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Create correction journals (in mass) to adjust posted transactions in Dynamics 365 Project Operations (80.50.030.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

Correction journals in Dynamics 365 F\&O allow users to create mass journal entries to correct previously posted project transactions. This process is essential for rectifying errors that affect multiple transactions, such as misapplied costs or revenues, and ensures that corrections are processed efficiently and in compliance with accounting standards.

#### Manage projects (Create correction journals (in mass) to adjust posted transactions in Dynamics 365 Project Operations) (80.50.030.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Create correction journals (in mass) to adjust posted transactions in Dynamics 365 Project Operations".

Test cases:

- `80.50.030.200.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.030.200.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.030.200.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.030.200.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Create entry journals to adjust posted transactions in Dynamics 365 Project Operations (80.50.030.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

Entry journals provide a mechanism for users to manually adjust posted project transactions by creating new journal entries. This scenario supports both routine and ad hoc corrections, ensuring that all adjustments are properly documented and traceable.

#### Manage projects (Create entry journals to adjust posted transactions in Dynamics 365 Project Operations) (80.50.030.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Create entry journals to adjust posted transactions in Dynamics 365 Project Operations".

Test cases:

- `80.50.030.300.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.030.300.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.030.300.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.030.300.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Create entry journals to adjust posted transactions in Dynamics 365 Business Central (80.50.030.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Project financials

Store packing materials in most efficient manner, to make packaging, storage and shipping efficient.

### Allocate transactions from header project to sub projects in Dynamics 365 Project Operations for manufacturing (80.50.030.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

Store packing materials in most efficient manner, to make packaging, storage and shipping efficient.

#### Manage projects (Allocate transactions from header project to sub projects in Dynamics 365 Project Operations for manufacturing) (80.50.030.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Allocate transactions from header project to sub projects in Dynamics 365 Project Operations for manufacturing".

Test cases:

- `80.50.030.400.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.030.400.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.030.400.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.030.400.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Allocate/distribute project transactions to financial dimensions in Dynamics 365 Project Operations (80.50.030.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

This scenario allows for the allocation or distribution of project transactions to various financial dimensions (such as department, cost center, or region) in Dynamics 365 Project Operations for lite and resource non-stocked deployments. It supports granular financial reporting and compliance with internal accounting policies.

#### Manage projects (Allocate/distribute project transactions to financial dimensions in Dynamics 365 Project Operations) (80.50.030.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Allocate/distribute project transactions to financial dimensions in Dynamics 365 Project Operations".

Test cases:

- `80.50.030.500.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.030.500.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.030.500.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.030.500.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Allocate/distribute project transactions to financial dimensions in Dynamics 365 Project Operations for manufacturing (80.50.030.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

Similar to the previous scenario, this process supports the allocation and distribution of project transactions to financial dimensions in stocked/production-based deployments. It ensures that all project-related financial activity is accurately reflected in the organization’s financial structure.

#### Manage projects (Allocate/distribute project transactions to financial dimensions in Dynamics 365 Project Operations for manufacturing) (80.50.030.600.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Allocate/distribute project transactions to financial dimensions in Dynamics 365 Project Operations for manufacturing".

Test cases:

- `80.50.030.600.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.030.600.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.030.600.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.030.600.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

## Convert projects to fixed assets (80.50.040.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- APQC: 9.4.2 Perform capital project accounting
- Functional area: Business process catalog > Project to profit

The “Convert projects to fixed assets” process in Dynamics 365 finance and operations apps allows organizations to capitalize completed project costs as fixed assets. This process supports the transfer of accumulated project expenditures (such as construction, equipment installation, or internal development) into the fixed asset register. Dynamics 365 finance and operations apps automates asset creation, allocation of costs, depreciation schedule setup, and compliance with accounting standards. The process ensures that only eligible costs are capitalized, with full traceability from project transactions to asset records.

### Estimate and eliminate a project into a fixed asset in Dynamics 365 Finance (80.50.040.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Project management and accounting > Projects > Project quotations
- Menu item: SalesQuotationsListPage_Proj
- Functional area: Functional areas > Finance > Accounts receivable > Project financials

In Dynamics 365 Finance, the “Estimate and eliminate a project into a fixed asset” scenario enables organizations to capitalize project costs by transferring the value of completed projects into the fixed asset register. This process typically involves running an elimination (capitalization) estimate to preview the financial impact, followed by the elimination process itself, which moves eligible project costs from work-in-progress (WIP) accounts to fixed asset accounts. The system supports automated asset creation, allocation of costs to one or more assets, and ensures compliance with accounting standards for capitalization. This scenario is essential for organizations that construct assets internally—such as buildings, equipment, or infrastructure—where project expenditures must be recognized as capital assets upon completion.

#### Manage project quotations (Estimate and eliminate a project into a fixed asset in Dynamics 365 Finance) (80.50.040.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Project management and accounting > Projects > Project quotations
- Menu item: SalesQuotationsListPage_Proj
- Functional area: Functional areas > Finance > Accounts receivable > Project financials

On the Project quotations page, perform the work that backs "Estimate and eliminate a project into a fixed asset in Dynamics 365 Finance".

Test cases:

- `80.50.040.100.100.100` Create a Project quotations record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.040.100.100.200` View a Project quotations record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Manually create journal entries and fixed assets to eliminate project costs in Dynamics 365 Finance (80.50.040.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

This scenario describes the manual process of capitalizing project costs by creating journal entries and fixed asset records in Dynamics 365 Finance. When automated elimination is not feasible—such as for complex or atypical projects—users can manually create general ledger journals to transfer project costs from WIP to fixed asset accounts. Simultaneously, fixed asset records are created or updated to reflect the capitalized value. This approach provides flexibility for handling exceptions, partial capitalizations, or unique accounting requirements, while maintaining full auditability and compliance with internal policies.

#### Manage projects (Manually create journal entries and fixed assets to eliminate project costs in Dynamics 365 Finance) (80.50.040.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Manually create journal entries and fixed assets to eliminate project costs in Dynamics 365 Finance".

Test cases:

- `80.50.040.200.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.040.200.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.040.200.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.040.200.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Convert a portion of a project into a fixed asset and expense the remaining balance in Dynamics 365 Finance (80.50.040.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

This scenario supports the partial capitalization of project costs in Dynamics 365 Finance, allowing organizations to convert only a portion of a project’s expenditures into a fixed asset, while expensing the remainder. This is common when projects include both capitalizable and non-capitalizable activities (e.g., a project that includes both equipment installation and routine maintenance). The system enables users to allocate costs between asset and expense accounts, ensuring accurate financial reporting and compliance with capitalization policies.

#### Manage projects (Convert a portion of a project into a fixed asset and expense the remaining balance in Dynamics 365 Finance) (80.50.040.300.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Finance
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Convert a portion of a project into a fixed asset and expense the remaining balance in Dynamics 365 Finance".

Test cases:

- `80.50.040.300.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.040.300.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.040.300.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.040.300.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

## Invoice project milestones (80.50.050.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.2.2 Invoice customer
- Functional area: Business process catalog > Project to profit

The “Invoice project milestones” process in Dynamics 365 finance and operations apps enables organizations to generate customer invoices based on the achievement of predefined project milestones. Milestone billing supports contractual arrangements where payments are tied to deliverables, phases, or completion percentages. Dynamics 365 finance and operations apps automates milestone tracking, invoice generation, approval workflows, and integration with revenue recognition. The process ensures that milestone achievement is validated, supporting documentation is attached, and invoices are generated in accordance with contract terms.

### Invoice project milestones in Dynamics 365 Project Operations Core (80.50.050.010)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Finance > Accounts receivable > Project financials

In Dynamics 365 Project Operations (lite deployment), invoicing project milestones enables organizations to bill customers based on the achievement of predefined project milestones. Milestones are configured within the project contract and are linked to specific deliverables or phases. When a milestone is reached, the system allows users to generate an invoice for the agreed-upon amount, ensuring that billing aligns with contractual obligations and project progress. This process supports streamlined, milestone-based billing for professional services and project-based organizations, providing transparency and control over revenue recognition.

### Invoice project milestones in Dynamics 365 Business Central (80.50.050.011)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Project financials

Sort inventory by transportation requirements, sizing and freight restrictions

### Invoice project milestones in Dynamics 365 Project Operations Integrated with ERP (80.50.050.020)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project invoices
- Menu item: ProjInvoiceListPage
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/thailand/apac-tha-substitution-and-adjustment-invoices

Sort inventory by transportation requirements, sizing and freight restrictions

#### Manage project invoices (Invoice project milestones in Dynamics 365 Project Operations Integrated with ERP) (80.50.050.020.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project invoices
- Menu item: ProjInvoiceListPage
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/thailand/apac-tha-substitution-and-adjustment-invoices

On the Project invoices page, perform the work that backs "Invoice project milestones in Dynamics 365 Project Operations Integrated with ERP".

Test cases:

- `80.50.050.020.100.200` View a Project invoices record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Invoice project milestones in Dynamics 365 Project Operations for manufacturing (80.50.050.030)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project invoices
- Menu item: ProjInvoiceListPage
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/thailand/apac-tha-substitution-and-adjustment-invoices

For stocked/production-based deployments, milestone invoicing in Dynamics 365 Project Operations enables organizations to bill customers as key production or delivery milestones are achieved. Milestones may be tied to manufacturing stages, delivery of goods, or completion of installation. The system supports automated invoice generation upon milestone completion, ensuring that billing is synchronized with production progress and contractual terms.

#### Manage project invoices (Invoice project milestones in Dynamics 365 Project Operations for manufacturing) (80.50.050.030.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project invoices
- Menu item: ProjInvoiceListPage
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/thailand/apac-tha-substitution-and-adjustment-invoices

On the Project invoices page, perform the work that backs "Invoice project milestones in Dynamics 365 Project Operations for manufacturing".

Test cases:

- `80.50.050.030.100.200` View a Project invoices record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Credit project milestones in Dynamics 365 Project Operations Core (80.50.050.040)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Finance > Accounts receivable > Project financials

Crediting project milestones in Dynamics 365 Project Operations (lite deployment) allows organizations to issue credit notes for previously invoiced milestones. This may be required due to project changes, customer disputes, or corrections. The system supports full or partial crediting of milestone invoices, ensuring accurate financial records and customer account management.

### Credit project milestones in Dynamics 365 Business Central (80.50.050.041)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Project financials

Define characteristics including refrigeration, bin size and weight restrictions

### Credit project milestones in Dynamics 365 Project Operations Integrated with ERP (80.50.050.050)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

Define characteristics including refrigeration, bin size and weight restrictions

#### Manage projects (Credit project milestones in Dynamics 365 Project Operations Integrated with ERP) (80.50.050.050.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Credit project milestones in Dynamics 365 Project Operations Integrated with ERP".

Test cases:

- `80.50.050.050.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.050.050.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.050.050.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.050.050.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Credit project milestones in Dynamics 365 Project Operations for manufacturing (80.50.050.060)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

For stocked/production-based deployments, crediting project milestones allows organizations to issue credits for milestone invoices linked to production or delivery events. This may be necessary due to returns, cancellations, or corrections. The system ensures that inventory, production, and financial records are updated accordingly.

#### Manage projects (Credit project milestones in Dynamics 365 Project Operations for manufacturing) (80.50.050.060.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Credit project milestones in Dynamics 365 Project Operations for manufacturing".

Test cases:

- `80.50.050.060.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.050.060.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.050.060.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.050.060.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

## Invoice project transactions (80.50.055.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Project Operations
- APQC: 9.2.2 Invoice customer
- Functional area: Business process catalog > Project to profit

The “Invoice project transactions” process in Dynamics 365 finance and operations apps supports the generation of customer invoices based on actual project transactions, such as time, materials, expenses, and subcontractor costs. Dynamics 365 finance and operations apps provides flexible billing rules, markup calculations, grouping, and approval workflows. The process ensures that all billable transactions are validated, supporting documentation is attached, and invoices are generated in compliance with contract terms. Integration with accounts receivable and revenue recognition ensures end-to-end financial control.

### Invoice project transactions in Dynamics 365 Project Operations Core (80.50.055.010)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Finance > Accounts receivable > Project financials

In Dynamics 365 Project Operations (lite deployment), invoicing project transactions enables organizations to bill customers for project-related activities such as time, expenses, and fees. The system supports the selection and grouping of eligible transactions, application of billing rules, and generation of customer invoices. This process is designed for professional services and project-based organizations that require flexible, transaction-based billing without inventory or production management. The solution ensures accurate, timely invoicing and supports integration with revenue recognition and accounts receivable.

### Invoice project transactions in Dynamics 365 Business Central (80.50.055.011)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Project financials

Define characteristics including refrigeration, bin size and weight restrictions

### Invoice project transactions in Dynamics 365 Project Operations Integrated with ERP (80.50.055.020)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project invoices
- Menu item: ProjInvoiceListPage
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/thailand/apac-tha-substitution-and-adjustment-invoices

Define characteristics including refrigeration, bin size and weight restrictions

#### Manage project invoices (Invoice project transactions in Dynamics 365 Project Operations Integrated with ERP) (80.50.055.020.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project invoices
- Menu item: ProjInvoiceListPage
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/thailand/apac-tha-substitution-and-adjustment-invoices

On the Project invoices page, perform the work that backs "Invoice project transactions in Dynamics 365 Project Operations Integrated with ERP".

Test cases:

- `80.50.055.020.100.200` View a Project invoices record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Invoice project transactions in Dynamics 365 Project Operations for manufacturing (80.50.055.030)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project invoices
- Menu item: ProjInvoiceListPage
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/thailand/apac-tha-substitution-and-adjustment-invoices

For stocked/production-based deployments, invoicing project transactions in Dynamics 365 Project Operations enables organizations to bill customers for project-related activities that may include inventory consumption, production, and delivery events. The system supports the selection of eligible transactions, application of billing rules, and generation of invoices that reflect both service and material components. This ensures that billing is synchronized with project progress and contractual terms.

#### Manage project invoices (Invoice project transactions in Dynamics 365 Project Operations for manufacturing) (80.50.055.030.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project invoices
- Menu item: ProjInvoiceListPage
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/thailand/apac-tha-substitution-and-adjustment-invoices

On the Project invoices page, perform the work that backs "Invoice project transactions in Dynamics 365 Project Operations for manufacturing".

Test cases:

- `80.50.055.030.100.200` View a Project invoices record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Credit project transactions in Dynamics 365 Project Operations Core (80.50.055.040)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Finance > Accounts receivable > Project financials

Crediting project transactions in Dynamics 365 Project Operations (lite deployment) allows organizations to issue credit notes for previously invoiced project transactions. This may be required due to billing errors, customer disputes, or project changes. The system supports full or partial credits, ensuring accurate financial records and customer account management

### Credit project transactions in Dynamics 365 Business Central (80.50.055.041)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Project financials

Establish capacity, sizes and dimentions of locations, bins and zones

### Credit project transactions in Dynamics 365 Project Operations Integrated with ERP (80.50.055.050)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

Establish capacity, sizes and dimentions of locations, bins and zones

#### Manage projects (Credit project transactions in Dynamics 365 Project Operations Integrated with ERP) (80.50.055.050.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Credit project transactions in Dynamics 365 Project Operations Integrated with ERP".

Test cases:

- `80.50.055.050.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.055.050.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.055.050.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.055.050.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Credit project transactions in Dynamics 365 Project Operations for manufacturing (80.50.055.060)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

For stocked/production-based deployments, crediting project transactions allows organizations to issue credits for invoices linked to production or delivery events. This may be necessary due to returns, cancellations, or corrections. The system ensures that inventory, production, and financial records are updated accordingly.

#### Manage projects (Credit project transactions in Dynamics 365 Project Operations for manufacturing) (80.50.055.060.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Credit project transactions in Dynamics 365 Project Operations for manufacturing".

Test cases:

- `80.50.055.060.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.055.060.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.055.060.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.055.060.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Pre-review and approve project entries using Approvals Agent in Dynamics 365 Project Operations (80.50.055.100)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Project Operations
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/project-operations/approvals/approvals-agent-intro

Project and finance managers use the Approvals Agent in Dynamics 365 Project Operations to pre-review time, expense, and material entries against an approval policy. The agent marks compliant entries as ready for approval and flags others for review, and it can approve, reject, or reassign entries according to its configured mode.

## Recognize project revenue (80.50.060.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.3.2.4 Process period end adjustments
- Functional area: Business process catalog > Project to profit
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/project-to-profit-recognize-project-revenue

The “Recognize project revenue” process in Dynamics 365 finance and operations apps enables organizations to record revenue in accordance with project progress, contract terms, and accounting standards (e.g., percentage of completion, completed contract, milestone-based). Dynamics 365 finance and operations apps automates revenue recognition calculations, supports multiple recognition methods, and provides audit trails and approval workflows. The process ensures that revenue is recognized accurately and timely, with full traceability to project transactions and billing events.

### Recognize revenue during invoicing for fixed price contracts in Dynamics 365 Project Operations Integrated with ERP (80.50.060.050)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project contracts
- Menu item: ProjProjectContractsListPage
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing

In Dynamics 365 Project Operations (resource non-stocked deployment), revenue recognition for fixed price contracts during invoicing enables organizations to recognize revenue as invoices are generated for project milestones or deliverables. The system automatically matches revenue recognition to the invoiced amount, ensuring compliance with accounting standards and providing real-time visibility into earned revenue. This approach is ideal for professional services and project-based organizations that bill customers based on fixed price agreements, aligning revenue recognition with billing events.

#### Manage project contracts (Recognize revenue during invoicing for fixed price contracts in Dynamics 365 Project Operations Integrated with ERP) (80.50.060.050.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project contracts
- Menu item: ProjProjectContractsListPage
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing

On the Project contracts page, perform the work that backs "Recognize revenue during invoicing for fixed price contracts in Dynamics 365 Project Operations Integrated with ERP".

Test cases:

- `80.50.060.050.100.100` Create a Project contracts record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.060.050.100.200` View a Project contracts record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.060.050.100.300` Update a Project contracts record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.060.050.100.400` Delete a Project contracts record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use the Completed contract billing method to recognize revenue in Dynamics 365 Project Operations for manufacturing (80.50.060.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project contracts
- Menu item: ProjProjectContractsListPage
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing

The Completed Contract billing method in Dynamics 365 Project Operations (integrated/stocked deployment) allows organizations to defer revenue recognition until a project or contract is fully completed. Revenue is recognized in full only when all contractual obligations are met, and the project is formally closed. This method is commonly used in industries where project outcomes are uncertain or where revenue should not be recognized until final acceptance by the customer.

#### Manage project contracts (Use the Completed contract billing method to recognize revenue in Dynamics 365 Project Operations for manufacturing) (80.50.060.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project contracts
- Menu item: ProjProjectContractsListPage
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing

On the Project contracts page, perform the work that backs "Use the Completed contract billing method to recognize revenue in Dynamics 365 Project Operations for manufacturing".

Test cases:

- `80.50.060.100.100.100` Create a Project contracts record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.060.100.100.200` View a Project contracts record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.060.100.100.300` Update a Project contracts record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.060.100.100.400` Delete a Project contracts record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Accrue revenue in Dynamics 365 Business Central (80.50.060.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Project financials

Accrue revenue

### Use the Percent completion billing method to recognize revenue in Dynamics 365 Project Operations Integrated with ERP (80.50.060.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project invoices
- Menu item: ProjInvoiceListPage
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/thailand/apac-tha-substitution-and-adjustment-invoices

The Percent Completion billing method in Dynamics 365 Project Operations (resource non-stocked deployment) enables organizations to recognize revenue based on the percentage of project completion. Revenue is recognized proportionally as work is performed and milestones are achieved, providing a more accurate reflection of earned revenue over the project lifecycle. The system supports various methods for calculating percent completion, including cost-to-cost, effort expended, or milestone achievement.

#### Manage project invoices (Use the Percent completion billing method to recognize revenue in Dynamics 365 Project Operations Integrated with ERP) (80.50.060.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project invoices
- Menu item: ProjInvoiceListPage
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/thailand/apac-tha-substitution-and-adjustment-invoices

On the Project invoices page, perform the work that backs "Use the Percent completion billing method to recognize revenue in Dynamics 365 Project Operations Integrated with ERP".

Test cases:

- `80.50.060.200.100.200` View a Project invoices record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Estimate costs and revenues in Dynamics 365 Business Central (80.50.060.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Project financials

Estimate costs and revenues

### Use the Time and material billing method to recognize revenue in Dynamics 365 Project Operations Integrated with ERP (80.50.060.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project invoices
- Menu item: ProjInvoiceListPage
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/thailand/apac-tha-substitution-and-adjustment-invoices

The Time and Material (T&M) billing method in Dynamics 365 Project Operations (resource non-stocked deployment) allows organizations to recognize revenue as billable time and expenses are incurred and invoiced. Revenue is recognized in real time, matching the value of approved project transactions. This method is ideal for service-based projects where billing is based on actual work performed and costs incurred.

#### Manage project invoices (Use the Time and material billing method to recognize revenue in Dynamics 365 Project Operations Integrated with ERP) (80.50.060.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project invoices
- Menu item: ProjInvoiceListPage
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/thailand/apac-tha-substitution-and-adjustment-invoices

On the Project invoices page, perform the work that backs "Use the Time and material billing method to recognize revenue in Dynamics 365 Project Operations Integrated with ERP".

Test cases:

- `80.50.060.300.100.200` View a Project invoices record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Plan cost and revenue management in Dynamics 365 Business Central (80.50.060.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Project financials

Consuming consigned (non-owned inventory) on sales - marking items as non-inventory

### Use the Contract line-based billing method to recognize revenue in Dynamics 365 Project Operations Integrated with ERP (80.50.060.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project contracts
- Menu item: ProjProjectContractsListPage
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing

Consuming consigned (non-owned inventory) on sales - marking items as non-inventory

#### Manage project contracts (Use the Contract line-based billing method to recognize revenue in Dynamics 365 Project Operations Integrated with ERP) (80.50.060.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project contracts
- Menu item: ProjProjectContractsListPage
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing

On the Project contracts page, perform the work that backs "Use the Contract line-based billing method to recognize revenue in Dynamics 365 Project Operations Integrated with ERP".

Test cases:

- `80.50.060.400.100.100` Create a Project contracts record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.060.400.100.200` View a Project contracts record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.060.400.100.300` Update a Project contracts record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.060.400.100.400` Delete a Project contracts record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Reconcile revenue in Dynamics 365 Business Central (80.50.060.401)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Project financials

Consuming consigned (non-owned inventory) on return orders.  Typicaly no treturned to inventory, adjusted out with a credit

### Correct recognized revenue in Dynamics 365 Project Operations Integrated with ERP (80.50.060.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

Consuming consigned (non-owned inventory) on return orders.  Typicaly no treturned to inventory, adjusted out with a credit

#### Manage projects (Correct recognized revenue in Dynamics 365 Project Operations Integrated with ERP) (80.50.060.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Correct recognized revenue in Dynamics 365 Project Operations Integrated with ERP".

Test cases:

- `80.50.060.500.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.060.500.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.060.500.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.50.060.500.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Reverse accrued revenue in Dynamics 365 Business Central (80.50.060.501)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Project financials

Consuming consigned (non-owned inventory) on production levels - returning to vendor or requesting credit
