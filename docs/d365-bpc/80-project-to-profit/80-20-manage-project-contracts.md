# Manage project contracts (80.20.000.000)

End-to-end process: **Project to profit** (80.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 3.5 Develop and manage sales plans
- Functional area: Business process catalog > Project to profit
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/project-to-profit-manage-project-contracts-overview

Project contracts serve as a legally binding agreement between a project provider and a client in the project sales process. It outlines the scope, deliverables, timelines, costs, and terms of the project. This document ensures both parties' expectations are aligned, mitigates potential conflicts, and provides a framework for successful project execution. It acts as a safeguard, promoting transparency and accountability throughout the project's lifecycle.

Effective project contract management faces multifaceted challenges. Navigating complex legal frameworks, ensuring compliance with evolving regulations, and managing diverse stakeholder expectations strains seamless execution. Ambiguities in contract terms and obligations often lead to disputes, demanding meticulous communication and documentation. Integrating digital tools for efficient tracking while fostering clear vendor-client collaboration remains vital. Addressing these challenges fosters successful project delivery, minimizing risks and optimizing outcomes.

Modern trends in project contract management include a shift towards digitalization and automation, with the integration of contract lifecycle management (CLM) software. The adoption of AI-powered tools for contract analysis and risk assessment, increased emphasis on data security and privacy compliance within contracts, growing integration of blockchain for transparent and tamper-proof contract records, and the utilization of collaborative cloud platforms for real-time updates and communication. These trends aim to enhance efficiency, accuracy, and collaboration while mitigating legal and operational risks in project contract management.

In conclusion, the project contract stands as the cornerstone of the project sales process, encapsulating terms, deliverables, timelines, and expectations. It safeguards interests, ensuring a clear understanding between parties. Its meticulous formulation cultivates trust, minimizes disputes, and paves the way for successful project execution, fostering enduring client relationships.


## Estimate project contracts (80.20.010.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 3.5.3 Develop and manage sales proposals, bids, and quotes
- Functional area: Business process catalog > Project to profit
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/project-to-profit-estimate-project-contracts

### Create and estimate project contracts in Dynamics 365 Project Operations Core (80.20.010.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Operations > Project delivery > Project setup

In the Lite Deployment of Dynamics 365 Project Operations, users can create and estimate project contracts for professional services and internal projects that do not require complex resource or inventory management. The system enables the creation of project contract records, estimation of costs and revenues using standardized templates, and the assignment of high-level budgets. Estimation is typically focused on labor, expenses, and simple billing arrangements, with streamlined workflows for review and approval. The process is tightly integrated with project accounting and billing in Dynamics 365 Finance, ensuring that estimates flow directly into project setup and financial tracking.

### Create and estimate project contracts in Dynamics 365 Business Central (80.20.010.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Project delivery > Project setup

### Create and estimate project contracts in Dynamics 365 Project Operations Integrated with ERP (80.20.010.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project contracts
- Menu item: ProjProjectContractsListPage
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing

The Resource Non-Stocked Deployment supports project contracts that require advanced resource management but do not involve inventory or production. Users can create project contracts, estimate costs and revenues based on detailed resource assignments, and forecast utilization. The system supports skills-based resource planning, labor cost estimation, and profitability analysis. Estimates are linked to project schedules and resource plans, enabling dynamic updates as project details evolve.

#### Manage project contracts (Create and estimate project contracts in Dynamics 365 Project Operations Integrated with ERP) (80.20.010.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project contracts
- Menu item: ProjProjectContractsListPage
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing

On the Project contracts page, perform the work that backs "Create and estimate project contracts in Dynamics 365 Project Operations Integrated with ERP".

Test cases:

- `80.20.010.200.100.100` Create a Project contracts record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.20.010.200.100.200` View a Project contracts record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.20.010.200.100.300` Update a Project contracts record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.20.010.200.100.400` Delete a Project contracts record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Create and estimate project contracts in Dynamics 365 Project Operations for manufacturing (80.20.010.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project contracts
- Menu item: ProjProjectContractsListPage
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing

The Stocked/Production-Based Deployment enables estimation of project contracts that involve inventory, production, and material requirements. Users can create detailed estimates that include labor, materials, equipment, and production costs. The system integrates with supply chain and production modules, supporting material requirement planning, procurement, and manufacturing cost estimation. Estimates are linked to project BOMs (Bill of Materials) and production schedules, providing a comprehensive view of project costs and profitability.

#### Manage project contracts (Create and estimate project contracts in Dynamics 365 Project Operations for manufacturing) (80.20.010.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project contracts
- Menu item: ProjProjectContractsListPage
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing

On the Project contracts page, perform the work that backs "Create and estimate project contracts in Dynamics 365 Project Operations for manufacturing".

Test cases:

- `80.20.010.300.100.100` Create a Project contracts record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.20.010.300.100.200` View a Project contracts record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.20.010.300.100.300` Update a Project contracts record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.20.010.300.100.400` Delete a Project contracts record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use Microsoft Project to create and estimate projects (80.20.010.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Operations > Project delivery > Project setup

Microsoft Project can be used to create detailed project schedules and estimates, which can then be integrated with Dynamics 365 Project Operations. Users can develop work breakdown structures, assign resources, and estimate costs and durations in Microsoft Project. These estimates can be imported into Dynamics 365 finance and operations apps, where they are linked to project contracts, budgets, and financial tracking. This approach supports advanced scheduling and estimation needs, particularly for complex or long-duration projects.

### Import project contracts from a third-party solutions into Dynamics 365 Project Operations (80.20.010.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project contracts
- Menu item: ProjProjectContractsListPage
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing

Dynamics 365 Project Operations supports the import of project contracts and estimates from third-party solutions. This enables organizations to leverage existing estimation tools or legacy systems while consolidating project management and financial tracking in Dynamics 365 finance and operations apps. The import process includes mapping contract data, cost breakdowns, and schedules to Dynamics 365 entities, ensuring data integrity and traceability.

#### Manage project contracts (Import project contracts from a third-party solutions into Dynamics 365 Project Operations) (80.20.010.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project contracts
- Menu item: ProjProjectContractsListPage
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing

On the Project contracts page, perform the work that backs "Import project contracts from a third-party solutions into Dynamics 365 Project Operations".

Test cases:

- `80.20.010.500.100.100` Create a Project contracts record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.20.010.500.100.200` View a Project contracts record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.20.010.500.100.300` Update a Project contracts record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.20.010.500.100.400` Delete a Project contracts record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Create project contracts using Microsoft Syntex (80.20.010.600)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Operations > Project delivery > Project setup

Microsoft Syntex leverages AI to automate the extraction and creation of project contract records from unstructured documents (e.g., PDFs, scanned contracts). Syntex can identify key contract terms, pricing, and deliverables, and automatically generate structured contract records in Dynamics 365 F\&O. This accelerates contract setup, reduces manual data entry, and improves accuracy.

## Negotiate project contracts (80.20.040.000)

- Work item type: Process
- Type: Master data
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 3.5.3 Develop and manage sales proposals, bids, and quotes
- Functional area: Business process catalog > Project to profit
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/project-to-profit-negotiate-project-contracts

The “Negotiate project contracts” process in Dynamics 365 F\&O facilitates structured negotiation of contract terms, pricing, deliverables, and risk allocations with customers. The system supports version control of contract drafts, tracks negotiation history, and enables collaboration among internal stakeholders (legal, finance, operations). Dynamics 365 F\&O allows for the simulation of different contract scenarios, impact analysis on profitability, and automated routing of contract drafts for internal review and approval. Integration with document management and e-signature platforms streamlines the negotiation-to-signature process.

### Negotiate project contracts in Dynamics 365 Project Operations Core (80.20.040.100)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Operations > Project delivery > Project setup

In the Lite Deployment of Dynamics 365 Project Operations, the negotiation of project contracts is streamlined for professional services and internal projects that do not require complex resource or inventory management. The system enables users to create contract drafts, track negotiation iterations, and collaborate with internal stakeholders (such as legal, finance, and operations) through configurable workflows. Version control, audit trails, and approval routing are built in, ensuring that all changes and decisions are documented. Integration with document management and e-signature platforms supports a seamless transition from negotiation to contract execution.

### Define project pricing in Dynamics 365 Business Central (80.20.040.101)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Project delivery > Project setup

### Negotiate project contracts in Dynamics 365 Project Operations Integrated with ERP (80.20.040.200)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project contracts
- Menu item: ProjProjectContractsListPage
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing

Set Up Service Items for Subcontract Quality Testing

#### Manage project contracts (Negotiate project contracts in Dynamics 365 Project Operations Integrated with ERP) (80.20.040.200.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project contracts
- Menu item: ProjProjectContractsListPage
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing

On the Project contracts page, perform the work that backs "Negotiate project contracts in Dynamics 365 Project Operations Integrated with ERP".

Test cases:

- `80.20.040.200.100.100` Create a Project contracts record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.20.040.200.100.200` View a Project contracts record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.20.040.200.100.300` Update a Project contracts record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.20.040.200.100.400` Delete a Project contracts record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Negotiate project contracts in Dynamics 365 Project Operations for manufacturing (80.20.040.300)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project contracts
- Menu item: ProjProjectContractsListPage
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing

The Stocked/Production-Based Deployment enables negotiation of project contracts that involve inventory, production, and material requirements. The system supports negotiation of terms related to material supply, production schedules, pricing, and risk allocation. Users can model different contract scenarios, assess the impact on supply chain and production, and route drafts for multi-level internal review. Integration with supply chain and procurement modules ensures that negotiated terms are actionable and traceable throughout the project lifecycle.

#### Manage project contracts (Negotiate project contracts in Dynamics 365 Project Operations for manufacturing) (80.20.040.300.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project contracts
- Menu item: ProjProjectContractsListPage
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing

On the Project contracts page, perform the work that backs "Negotiate project contracts in Dynamics 365 Project Operations for manufacturing".

Test cases:

- `80.20.040.300.100.100` Create a Project contracts record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.20.040.300.100.200` View a Project contracts record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.20.040.300.100.300` Update a Project contracts record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.20.040.300.100.400` Delete a Project contracts record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Negotiate project contracts using Microsoft Syntex (80.20.040.400)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Operations > Project delivery > Project setup

Microsoft Syntex leverages AI to automate the extraction, review, and negotiation of contract terms from unstructured documents (e.g., PDFs, scanned contracts). Syntex can identify key clauses, suggest revisions, and track negotiation iterations. The system integrates with Dynamics 365 F\&O to create structured contract records, route drafts for review, and maintain a full audit trail of negotiation steps. This accelerates negotiation, reduces manual effort, and improves accuracy.

## Finalize project contracts (80.20.050.000)

- Work item type: Process
- Type: Master data
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 3.5.3 Develop and manage sales proposals, bids, and quotes
- Functional area: Business process catalog > Project to profit

The “Finalize project contracts” process in Dynamics 365 finance and operations apps encompasses the formal acceptance and execution of negotiated contracts. This includes capturing final terms, pricing, deliverables, and compliance requirements. Dynamics 365 finance and operations apps supports automated contract approval workflows, digital signatures, and the generation of contract records linked to projects, customers, and financial dimensions. The system ensures that only approved contracts proceed to project setup and billing, maintaining compliance and auditability.

### Finalize project contracts in Dynamics 365 Project Operations Core (80.20.050.100)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Operations > Project delivery > Project setup

In the Lite Deployment of Dynamics 365 Project Operations, the finalization of project contracts is focused on professional services and internal projects that do not require complex resource or inventory management. The process includes capturing the final contract terms, pricing, deliverables, and compliance requirements. Dynamics 365 finance and operations apps provides automated approval workflows, digital signature integration, and the creation of contract records linked to projects and customers. Once finalized, contracts are locked for changes and become the basis for project setup, billing, and compliance tracking.

### Finalize project contracts in Dynamics 365 Project Operations Integrated with ERP (80.20.050.200)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project contracts
- Menu item: ProjProjectContractsListPage
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing

The Resource Non-Stocked Deployment supports the finalization of project contracts that require advanced resource management but do not involve inventory or production. The process includes capturing detailed resource assignments, deliverables, and pricing structures. Dynamics 365 finance and operations apps enables multi-level approval workflows, resource allocation validation, and integration with HR and resource management systems. Finalized contracts are linked to project schedules and resource plans, ensuring alignment between contractual commitments and operational execution.

#### Manage project contracts (Finalize project contracts in Dynamics 365 Project Operations Integrated with ERP) (80.20.050.200.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project contracts
- Menu item: ProjProjectContractsListPage
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing

On the Project contracts page, perform the work that backs "Finalize project contracts in Dynamics 365 Project Operations Integrated with ERP".

Test cases:

- `80.20.050.200.100.100` Create a Project contracts record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.20.050.200.100.200` View a Project contracts record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.20.050.200.100.300` Update a Project contracts record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.20.050.200.100.400` Delete a Project contracts record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Finalize project contracts in Dynamics 365 Project Operations for manufacturing (80.20.050.300)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project contracts
- Menu item: ProjProjectContractsListPage
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing

The Stocked/Production-Based Deployment enables the finalization of project contracts that involve inventory, production, and material requirements. The process includes capturing detailed material requirements, production schedules, and supplier commitments. Dynamics 365 finance and operations apps supports integration with supply chain and procurement systems, automated approval workflows for procurement and production, and compliance tracking for contractual obligations. Finalized contracts are linked to project BOMs, procurement plans, and production schedules.

#### Manage project contracts (Finalize project contracts in Dynamics 365 Project Operations for manufacturing) (80.20.050.300.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project contracts
- Menu item: ProjProjectContractsListPage
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing

On the Project contracts page, perform the work that backs "Finalize project contracts in Dynamics 365 Project Operations for manufacturing".

Test cases:

- `80.20.050.300.100.100` Create a Project contracts record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.20.050.300.100.200` View a Project contracts record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.20.050.300.100.300` Update a Project contracts record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.20.050.300.100.400` Delete a Project contracts record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Finalize project contracts using Microsoft Syntex (80.20.050.400)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Operations > Project delivery > Project setup

Microsoft Syntex leverages AI to automate the extraction and finalization of project contract records from unstructured documents (e.g., PDFs, scanned contracts). Syntex can identify key contract terms, pricing, and deliverables, and automatically generate structured contract records in Dynamics 365 F\&O. The process includes automated approval workflows, digital signature integration, and compliance checks. Syntex accelerates contract finalization, reduces manual data entry, and improves accuracy.

## Maintain project contracts (80.20.060.000)

- Work item type: Process
- Type: Master data
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 3.5.3 Develop and manage sales proposals, bids, and quotes
- Functional area: Business process catalog > Project to profit

The “Maintain project contracts” process in Dynamics 365 finance and operations apps enables ongoing management of contract records, including amendments, renewals, and compliance tracking. The system supports version control, audit trails, and automated notifications for key contract milestones (e.g., renewal dates, compliance checks). Users can initiate and track contract changes, ensuring all modifications are reviewed and approved before implementation. Dynamics 365 finance and operations apps also provides reporting on contract performance, obligations, and risks.

### Maintain project contracts in Dynamics 365 Project Operations Core (80.20.060.100)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Operations > Project delivery > Project setup

### Maintain project contracts in Dynamics 365 Business Central (80.20.060.101)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Project delivery > Project setup

Setting up specific production orders

### Maintain project contracts in Dynamics 365 Project Operations Integrated with ERP (80.20.060.200)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project contracts
- Menu item: ProjProjectContractsListPage
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing

#### Manage project contracts (Maintain project contracts in Dynamics 365 Project Operations Integrated with ERP) (80.20.060.200.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project contracts
- Menu item: ProjProjectContractsListPage
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing

On the Project contracts page, perform the work that backs "Maintain project contracts in Dynamics 365 Project Operations Integrated with ERP".

Test cases:

- `80.20.060.200.100.100` Create a Project contracts record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.20.060.200.100.200` View a Project contracts record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.20.060.200.100.300` Update a Project contracts record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.20.060.200.100.400` Delete a Project contracts record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Maintain project contracts in Dynamics 365 Project Operations for manufacturing (80.20.060.300)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project contracts
- Menu item: ProjProjectContractsListPage
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing

#### Manage project contracts (Maintain project contracts in Dynamics 365 Project Operations for manufacturing) (80.20.060.300.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project contracts
- Menu item: ProjProjectContractsListPage
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing

On the Project contracts page, perform the work that backs "Maintain project contracts in Dynamics 365 Project Operations for manufacturing".

Test cases:

- `80.20.060.300.100.100` Create a Project contracts record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.20.060.300.100.200` View a Project contracts record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.20.060.300.100.300` Update a Project contracts record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.20.060.300.100.400` Delete a Project contracts record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Maintain project contracts using Microsoft Syntex (80.20.060.400)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Operations > Project delivery > Project setup

## Process project change requests (80.20.100.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 3.5.3 Develop and manage sales proposals, bids, and quotes
- Functional area: Business process catalog > Project to profit

### Process project change requests in Dynamics 365 Project Operations Core (80.20.100.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Operations > Project delivery > Project setup

In the Lite Deployment of Dynamics 365 Project Operations, processing project change requests focuses on professional services and internal projects with straightforward contract structures. The process enables users to submit, review, approve, and implement changes to project contracts, such as scope adjustments, pricing updates, or schedule modifications. Dynamics 365 finance and operations apps provides configurable change request forms, automated routing for impact assessment and approval, and integration with project budgets and billing. All approved changes are versioned and linked to the original contract, ensuring traceability and compliance.

### Process project change requests in Dynamics 365 Business Central (80.20.100.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Project delivery > Project setup

Using routes for production manufacturing

### Process project change requests in Dynamics 365 Project Operations Integrated with ERP (80.20.100.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

Using routes for production manufacturing

#### Manage projects (Process project change requests in Dynamics 365 Project Operations Integrated with ERP) (80.20.100.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Process project change requests in Dynamics 365 Project Operations Integrated with ERP".

Test cases:

- `80.20.100.200.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.20.100.200.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.20.100.200.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.20.100.200.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Process project change requests in Dynamics 365 Project Operations for manufacturing (80.20.100.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

The Stocked/Production-Based Deployment enables the processing of project change requests for projects involving inventory, production, and material requirements. The process includes managing changes to material requirements, production schedules, and supplier commitments. Dynamics 365 finance and operations apps supports integration with supply chain and procurement systems, automated approval workflows for procurement and production changes, and compliance tracking for contractual obligations. All changes are versioned and linked to project BOMs, procurement plans, and production schedules.

#### Manage projects (Process project change requests in Dynamics 365 Project Operations for manufacturing) (80.20.100.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Process project change requests in Dynamics 365 Project Operations for manufacturing".

Test cases:

- `80.20.100.300.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.20.100.300.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.20.100.300.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.20.100.300.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Process project change requests using Microsoft Syntex (80.20.100.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Operations > Project delivery > Project setup

Microsoft Syntex leverages AI to automate the extraction and processing of project change requests from unstructured documents (e.g., PDFs, scanned change orders). Syntex can identify key change details, impact areas, and required approvals, and automatically generate structured change request records in Dynamics 365 finance and operations apps. The process includes automated approval workflows, digital signature integration, and compliance checks. Syntex accelerates change management, reduces manual data entry, and improves accuracy.

## Define project stakeholders (80.20.200.000)

- Work item type: Process
- Type: Master data
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 3.5.3 Develop and manage sales proposals, bids, and quotes
- Functional area: Business process catalog > Project to profit

The “Define project stakeholders” process in Dynamics 365 finance and operations apps involves identifying and recording all internal and external parties with a vested interest in the project contract. This includes customers, subcontractors, regulatory bodies, and internal stakeholders. Dynamics 365 finance and operations apps supports stakeholder mapping, role assignment, and automated notifications for key contract events. Stakeholder information is linked to contract and project records, supporting communication, compliance, and reporting.

### Perform project specific skill gap analysis using Dynamics 365 Human Resources (80.20.200.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Human Resources
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

This process consists of three main steps.
- 1. Define worker skills
- 2. Define skill requirements for projects
- 3. Perform a skill gap analysis

#### Plan and manage the project (Perform project specific skill gap analysis using Dynamics 365 Human Resources) (80.20.200.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

On the Project management page, perform the work that backs "Perform project specific skill gap analysis using Dynamics 365 Human Resources".

Test cases:

- `80.20.200.100.100.200` View a Project management record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Define bookable resources and characteristics in Dynamics 365 Project Operations (80.20.200.200)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

#### Plan and manage the project (Define bookable resources and characteristics in Dynamics 365 Project Operations) (80.20.200.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

On the Project management page, perform the work that backs "Define bookable resources and characteristics in Dynamics 365 Project Operations".

Test cases:

- `80.20.200.200.100.200` View a Project management record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Define bookable resources and characteristics in Dynamics 365 Business Central (80.20.200.201)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Project delivery > Project setup

manufacturing businesses, particularly those with complex production processes, food and beverage companies, pharmaceutical manufacturers, cosmetics brands, medical device companies, and any organization with a strong focus on quality control and compliance across different project phases

### Define worker skills in Dynamics 365 Human Resources and use Dual Write to sync to bookable resources in the Dataverse (80.20.200.300)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup

manufacturing businesses, particularly those with complex production processes, food and beverage companies, pharmaceutical manufacturers, cosmetics brands, medical device companies, and any organization with a strong focus on quality control and compliance across different project phases

#### Plan and manage the project (Define worker skills in Dynamics 365 Human Resources and use Dual Write to sync to bookable resources in the Dataverse) (80.20.200.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup

On the Project management page, perform the work that backs "Define worker skills in Dynamics 365 Human Resources and use Dual Write to sync to bookable resources in the Dataverse".

Test cases:

- `80.20.200.300.100.200` View a Project management record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Define project resources and skills in Dynamics 365 Project Operations for manufacturing (80.20.200.400)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

In the Stocked/Production-Based Deployment of Dynamics 365 Project Operations, organizations can define project resources (labor, equipment, materials) and their associated skills or attributes. The system supports the creation of detailed resource catalogs, assignment of skills and certifications, and integration with supply chain and production planning. Resources are matched to project requirements based on skills, availability, and material needs, supporting complex, high-value projects.

#### Plan and manage the project (Define project resources and skills in Dynamics 365 Project Operations for manufacturing) (80.20.200.400.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

On the Project management page, perform the work that backs "Define project resources and skills in Dynamics 365 Project Operations for manufacturing".

Test cases:

- `80.20.200.400.100.200` View a Project management record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Define project stakeholders in Microsoft Project (80.20.200.500)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Microsoft 365
- Functional area: Functional areas > Operations > Project delivery > Project setup

### Define project stakeholders in Dynamics 365 Business Central (80.20.200.501)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Project delivery > Project setup

Using production routing  as part of manufacturing
