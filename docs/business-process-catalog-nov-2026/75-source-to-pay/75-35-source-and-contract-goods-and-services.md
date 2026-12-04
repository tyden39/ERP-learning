# Source and contract goods and services (75.35.000.000)

End-to-end process: **Source to pay** (75.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Copilot Cowork; Microsoft 365 Copilot
- APQC: 4.2 Procure materials and services
- Functional area: Business process catalog > Source to pay

This process governs the strategic and operational activities involved in identifying, engaging, evaluating, and contracting suppliers to fulfill business needs. It includes issuing requests (RFI, RFQ, RFP), evaluating supplier bids, managing procurement spend, and formalizing contracts for goods and services. The process ensures alignment with sourcing strategies, budget controls, compliance requirements, and performance expectations.

SCOPE & OUTCOMES

Scope Includes:

- Market exploration and supplier discovery
- Issuance of sourcing requests (RFI, RFQ, RFP)
- Bid evaluation and supplier selection
- Spend governance and escalation workflows
- Contracting for goods and services using Microsoft Syntex and Dynamics 365 SCM

Outcomes Include:

- Qualified supplier pool
- Competitive and compliant sourcing decisions
- Controlled procurement spend
- Digitally managed contracts with searchable metadata
- Strategic and transactional supplier relationships

TECHNOLOGY SUPPORT

- Microsoft Syntex: Automates contract classification, metadata extraction, and compliance tagging
- Dynamics 365 SCM: Manages purchase agreements, trade terms, and supplier performance
- Supplier Collaboration Portal: Facilitates bid submissions, contract uploads, and profile maintenance
- Power BI: Provides dashboards for spend analysis, bid scoring, and contract performance

ROLES & RESPONSIBILITIES

- Procurement Managers: Own sourcing strategy, issue requests, evaluate bids, and approve contracts
- Legal & Compliance: Review contract terms, ensure regulatory alignment
- Finance/AP: Monitor spend, validate pricing, enforce budget controls
- Business Stakeholders: Define requirements, participate in evaluations, and provide feedback
- Supplier Onboarding Operations: Manage portal workflows and contract intake


## Issue requests for information (75.35.010.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.2.3.1 Process/Review requisitions
- Functional area: Business process catalog > Source to pay

Initiates supplier engagement by gathering preliminary information about capabilities, products, services, and qualifications. RFIs are used to explore market options, assess supplier fit, and inform future sourcing strategies.

Scope & Outcomes

- Collects non-binding supplier data
- Assesses supplier capabilities, experience, and interest
- Informs RFQ/RFP strategy
- Outcomes include supplier profiles, capability matrices, and market insights

RFI Model

- Content: Company overview, product/service descriptions, certifications, references
- Format: Questionnaire, capability matrix, open-ended response fields
- Delivery: Supplier collaboration portal, email, or manual submission
- Evaluation: Informal review by procurement, category managers

Operating Model

- Portal-driven or manual distribution
- Responses stored in supplier profiles or sourcing folders
- No pricing or binding commitments

High-Level Process

- 1. Define RFI objectives and scope
- 2. Draft RFI template and questions
- 3. Identify target suppliers
- 4. Distribute RFI via portal or email
- 5. Collect and review responses
- 6. Document findings and inform next steps

Dynamics 365 Support

- Supplier collaboration portal for RFI distribution and response intake
- Vendor information management for storing RFI responses
- Power BI for analyzing supplier capabilities

### Manage requests for information using Dynamics 365 Supply Chain Management (75.35.010.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Requests for quotations > All RFQs
- Functional area: Functional areas > Operations > Procurement > Procurement

#### Create request for information (RFI) (75.35.010.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Requests for quotations > All RFQs
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/contract-lifecycle-management/clm-overview

From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Create an RFI document to gather supplier details; Click Save.

Test cases:

- `75.35.010.100.100.100` Create RFI header — From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Enter RFI ID, description, and due date; Click Save.
- `75.35.010.100.100.200` Add RFI lines — From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Add items or categories for information request; Click Save.

#### Invite vendors to RFI (75.35.010.100.175)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Requests for quotations > All RFQs
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/contract-lifecycle-management/clm-overview

From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Add vendors to the RFI and send invitations as needed; Click Save.

Test cases:

- `75.35.010.100.175.100` Add vendors to RFI — From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Select the RFI; Click Vendors and Add; Select vendors and assign to the RFI; Click Save.
- `75.35.010.100.175.200` Send RFI to vendors — From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Select the RFI; Click Send to distribute the RFI to selected vendors.

#### Review vendor responses (75.35.010.100.250)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Requests for quotations > All RFQs
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/contract-lifecycle-management/clm-overview

From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Collect and review vendor responses to the RFI.

Test cases:

- `75.35.010.100.250.100` Open vendor response — From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Select the RFI; Click Responses; Open the vendor response to review details.
- `75.35.010.100.250.200` Compare RFI responses — From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Select the RFI; Click Compare responses to compare vendor responses.

### Create requests for information using Dynamics 365 Business Central (75.35.010.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

Create requests for information using Dynamics 365 Business Central. This scenario describes how to create requests for information using Dynamics 365 Business Central using Business Central.

### Maintain requests for information using Dynamics 365 Supply Chain Management (75.35.010.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.30.010.100
- Functional area: Functional areas > Operations > Procurement > Procurement

The "Maintain requests for information" scenario in Dynamics 365 Supply Chain Management allows procurement teams to manage ongoing RFIs throughout their lifecycle. This includes updating RFI details, tracking supplier responses, managing deadlines, and ensuring compliance with internal policies. Dynamics 365 finance and operations apps provides tools for editing RFI content, adding supplementary questions, and communicating clarifications to suppliers. Users can monitor response status, send reminders, and escalate overdue items. The system maintains a comprehensive audit trail of all changes and communications, supporting transparency and regulatory compliance. Integration with procurement analytics enables users to evaluate supplier responses and make informed sourcing decisions. The scenario supports collaborative review and approval, ensuring that RFIs remain accurate and relevant as business needs evolve.

### Maintain requests for information using Dynamics 365 Business Central (75.35.010.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

Maintain requests for information using Dynamics 365 Business Central. This scenario describes how to maintain requests for information using Dynamics 365 Business Central using Business Central.

## Issue requests for quotation (75.35.020.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.2.3.3 Solicit supplier quotes
- Functional area: Business process catalog > Source to pay

Solicits pricing and commercial terms from qualified suppliers for specific goods or services. RFQs are typically used for tactical sourcing and standardized purchases.

Scope & Outcomes

- Requests binding pricing and delivery terms
- Compares supplier quotes
- Outcomes include quote comparisons, approved vendor selections, and purchase agreement initiation

RFQ Model

- Content: Item specifications, quantities, delivery terms, payment terms
- Format: Structured form with line items and pricing fields
- Delivery: Supplier portal, email, or integrated SCM workflows
- Evaluation: Price comparison, compliance with terms, vendor eligibility

Operating Model

- Portal-driven RFQ issuance
- Responses linked to vendor records
- May result in purchase agreement or PO creation

High-Level Process

- 1. Define RFQ scope and item specs
- 2. Select qualified suppliers
- 3. Issue RFQ via portal or SCM
- 4. Collect and validate quotes
- 5. Compare pricing and terms
- 6. Select supplier and initiate PO or agreement

Dynamics 365 Support

- SCM purchase agreement workflows
- Supplier collaboration portal for quote submission
- Trade agreements and vendor group pricing enforcement
- Analytics for quote comparison and spend tracking

### Manage sealed bids using Dynamics 365 Supply Chain Management (75.35.020.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Requests for quotations > All RFQs
- Functional area: Functional areas > Operations > Procurement > Procurement

#### Create sealed bid RFQ (75.35.020.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Requests for quotations > All RFQs
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/contract-lifecycle-management/clm-overview

From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Create an RFQ with sealed bid option enabled; Click Save.

Test cases:

- `75.35.020.100.100.100` Enable sealed bid option — From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Mark RFQ as sealed bid during creation; Click Save.
- `75.35.020.100.100.200` Add RFQ lines — From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Add items or categories to the RFQ; Click Save.

#### Invite vendors and lock bids (75.35.020.100.175)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Requests for quotations > All RFQs
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/contract-lifecycle-management/clm-overview

From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Add vendors and ensure bids remain sealed until opening date; Click Save.

Test cases:

- `75.35.020.100.175.100` Send sealed bid invitations — From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Send invitations to vendors for sealed bids; Click Save.

#### Open sealed bids (75.35.020.100.225)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Requests for quotations > All RFQs
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/contract-lifecycle-management/clm-overview

From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Unlock and review bids after submission deadline.

Test cases:

- `75.35.020.100.225.100` Open sealed bids — From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Unlock bids and review vendor submissions.
- `75.35.020.100.225.200` Compare sealed bids — From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Compare vendor bids for evaluation.

### Manage unsealed bids using Dynamics 365 Supply Chain Management (75.35.020.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Requests for quotations > All RFQs
- Functional area: Functional areas > Operations > Procurement > Procurement

The "Create Unsealed Bids" scenario in Dynamics 365 finance and operations apps allows organizations to solicit supplier proposals in a more open format, where responses may be visible to authorized users before the deadline. This approach is suitable for less formal procurement events or when transparency among stakeholders is desired. Buyers can configure bid events, invite suppliers, and monitor responses in real time. The system supports flexible bid management, enabling iterative negotiations and immediate feedback, while maintaining audit trails and compliance with organizational policies.

#### Create unsealed bid RFQ (75.35.020.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Requests for quotations > All RFQs
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/contract-lifecycle-management/clm-overview

From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Create an RFQ without sealed bid restrictions; Click Save.

Test cases:

- `75.35.020.200.100.100` Create RFQ header — From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Enter RFQ details for unsealed bid; Click Save.
- `75.35.020.200.100.200` Add RFQ lines — From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Add items or categories to the RFQ; Click Save.

#### Invite vendors and allow bid updates (75.35.020.200.175)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Requests for quotations > All RFQs
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/contract-lifecycle-management/clm-overview

From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Add vendors and allow bid revisions before deadline; Click Save.

Test cases:

- `75.35.020.200.175.100` Send unsealed bid invitations — From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Send invitations to vendors for unsealed bids; Click Save.

#### Review and compare bids (75.35.020.200.225)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Requests for quotations > All RFQs
- Alt. sequence: 75.35.010.100
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/contract-lifecycle-management/clm-overview

From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Review bids as they arrive and compare responses.

Test cases:

- `75.35.020.200.225.100` Compare unsealed bids — From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Compare vendor bids for evaluation.

### Create request for quotations using Dynamics 365 Business Central (75.35.020.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

Create request for quotations using Dynamics 365 Business Central. This scenario describes how to create request for quotations using Dynamics 365 Business Central using Business Central.

### Maintain sealed bids using Dynamics 365 Supply Chain Management (75.35.020.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.35.010.100
- Functional area: Functional areas > Operations > Procurement > Procurement

The "Maintain Sealed Bids" scenario in Dynamics 365 finance and operations apps provides tools for managing ongoing sealed bid events, including bid amendments, supplier communications, and compliance tracking. Buyers can update bid parameters, extend deadlines, and communicate clarifications to suppliers, all while preserving the integrity and confidentiality of sealed submissions. The system enforces strict access controls and maintains a comprehensive audit trail, ensuring that all changes are documented and compliant with procurement policies.

### Maintain unsealed bids using Dynamics 365 Supply Chain Management (75.35.020.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.35.010.200
- Functional area: Functional areas > Operations > Procurement > Procurement

The "Maintain Unsealed Bids" scenario in Dynamics 365 finance and operations apps enables buyers to manage open bid events, including updating requirements, communicating with suppliers, and tracking responses. The system supports iterative negotiations, real-time updates, and flexible bid management, allowing organizations to adapt procurement events as needs evolve. All changes are logged for transparency and compliance, and authorized users can monitor progress and make informed decisions throughout the bid lifecycle.

### Maintain request for quotations using Dynamics 365 Business Central (75.35.020.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

Maintain request for quotations using Dynamics 365 Business Central. This scenario describes how to maintain request for quotations using Dynamics 365 Business Central using Business Central.

## Issue requests for proposals (75.35.030.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Microsoft 365 Copilot
- APQC: 4.2.3.3 Solicit supplier quotes
- Functional area: Business process catalog > Source to pay

Used for complex sourcing needs requiring detailed proposals, including technical solutions, implementation plans, and pricing. RFPs support strategic procurement and long-term partnerships.

Scope & Outcomes

- Solicits comprehensive proposals
- Evaluates technical, commercial, and strategic fit
- Outcomes include proposal evaluations, supplier scoring, contract negotiation

RFP Model

- Content: Scope of work, evaluation criteria, timelines, pricing structure
- Format: Structured and narrative sections, attachments, compliance checklists
- Delivery: Supplier portal or CLM system
- Evaluation: Multi-criteria scoring, stakeholder review, negotiation

Operating Model

- Portal-driven or CLM-integrated RFP issuance
- Responses stored in sourcing folders
- May result in contract award or shortlist for negotiation

High-Level Process

- 1. Define RFP scope and evaluation criteria
- 2. Draft RFP document and scoring rubric
- 3. Identify strategic suppliers
- 4. Issue RFP and manage Q&A
- 5. Collect proposals and score responses
- 6. Conduct negotiations and award contract

Dynamics 365 Support

- Supplier collaboration portal for RFP distribution and intake
- CLM integration for proposal review and contract workflows
- Vendor information management for storing proposals
- Power BI dashboards for scoring and evaluation

### Manage requests for proposals using Dynamics 365 Supply Chain Management (75.35.030.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Requests for quotations > All RFQs
- Functional area: Functional areas > Operations > Procurement > Procurement

#### Create request for proposal (RFP) (75.35.030.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Requests for quotations > All RFQs
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/contract-lifecycle-management/clm-overview

From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Create an RFP document for complex sourcing needs; Click Save.

Test cases:

- `75.35.030.100.100.100` Create RFP header — From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Enter RFP ID, description, and due date; Click Save.
- `75.35.030.100.100.200` Add RFP lines — From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Add items or categories for proposal; Click Save.

#### Invite vendors to RFP (75.35.030.100.175)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Requests for quotations > All RFQs
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/contract-lifecycle-management/clm-overview

From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Add vendors and send invitations for proposals; Click Save.

Test cases:

- `75.35.030.100.175.100` Add vendors to RFP — From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Select the RFP; Click Vendors and Add; Select vendors and assign to the RFP; Click Save.
- `75.35.030.100.175.200` Send RFP to vendors — From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Send invitations for vendor proposals; Click Save.

#### Review and score proposals (75.35.030.100.250)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Requests for quotations > All RFQs
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/contract-lifecycle-management/clm-overview

From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Collect, review, and score vendor proposals.

Test cases:

- `75.35.030.100.250.100` Open vendor proposal — From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Select the RFP; Click Responses; Open the vendor proposal to review details.
- `75.35.030.100.250.200` Score vendor proposal — From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Apply scoring criteria to vendor proposals; Click Save.
- `75.35.030.100.250.300` Compare proposals — From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Compare proposals across vendors; Click Save.

### Manage requests for proposals using Dynamics 365 Business Central (75.35.030.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

Manage requests for proposals using Dynamics 365 Business Central. This scenario describes how to manage requests for proposals using Dynamics 365 Business Central using Business Central.

### Create a supplier RFP with Microsoft 365 Copilot (75.35.030.200)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://support.microsoft.com/word/copilot/draft-and-add-content-with-copilot-in-word
https://adoption.microsoft.com/scenario-library/operations/

Procurement teams use Microsoft 365 Copilot to draft a supplier request for proposal from business requirements, earlier requests for proposal, and evaluation criteria. Copilot in Word produces a structured first draft that the team reviews and refines before the request is issued to suppliers.

## Evaluate supplier bids (75.35.040.000)

- Work item type: Process
- Type: Analytical
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Copilot Cowork
- APQC: 4.2.3.2 Approve requisitions
- Functional area: Business process catalog > Source to pay

Evaluates supplier responses to RFIs, RFQs, and RFPs using structured and unstructured methods. This process supports fair, transparent, and data-driven selection of vendors based on technical, commercial, and strategic criteria. It includes use of questionnaires, scorecards, site visits, and review of one-time vendors, write-in products, and unsolicited proposals.

Scope & Outcomes

- Applies evaluation frameworks to supplier bids
- Supports scoring, validation, and stakeholder review
- Outcomes include supplier rankings, bid scorecards, sourcing decisions, and documentation of rationale

Bid Evaluation Model

- Structured Inputs

- Questionnaires and forms submitted via supplier portal
- Standardized templates for technical, commercial, and compliance criteria
- Scorecards with weighted metrics and scoring rubrics

- Unstructured Inputs

- Site visit reports
- Stakeholder feedback
- Write-in products on purchase requisitions
- Product suggestions and unsolicited proposals

- Vendor Types

- Approved vendors
- One-time vendors (used for niche or urgent needs)
- Prospective vendors from RFIs or unsolicited proposals

- Evaluation Criteria

- Price competitiveness
- Technical fit
- Delivery capability
- Compliance and certifications
- Diversity and sustainability attributes
- Risk profile and performance history

Operating Model

- Portal-driven: Suppliers submit bids, questionnaires, and documents
- Manual review: Procurement and stakeholders assess site visits, write-ins, and proposals
- Hybrid: Combines automated scoring with human judgment and qualitative review

High-Level Process

- 1. Define Evaluation Framework Set scoring criteria, weightings, and stakeholder roles

- 2. Collect Bid Responses Intake via supplier portal, email, or manual entry

- 3. Score Structured Inputs Apply scorecards to questionnaires and pricing sheets

- 4. Review Unstructured Inputs Assess site visit findings, write-in products, and proposals

- 5. Rank Suppliers Aggregate scores and feedback to generate rankings

- 6. Validate and Approve Review by category managers and sourcing leads

- 7. Document Rationale Record evaluation outcomes, scoring rationale, and sourcing decisions

- 8. Publish Results Share selected suppliers with sourcing and contract teams

Dynamics 365 Support

- Supplier collaboration portal: Bid submission, questionnaires, document uploads
- Vendor information management: Stores evaluation results, scorecards, and rationale
- Workflow automation: Routes evaluations, approvals, and notifications
- Purchasing policies: Enforce sourcing rules and vendor eligibility
- Analytics (Power BI): Visualize bid comparisons, scoring trends, and sourcing outcomes

Deliverables

- Evaluation templates and scorecards
- Site visit reports and stakeholder feedback forms
- Bid comparison dashboards
- Approved vendor list with rationale
- Documentation of sourcing decisions and audit trail

### Evaluate supplier bids using Questionnaire in Dynamics 365 Supply Chain Management (75.35.040.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Organization administration > Questionnaires > Design; Organization administration > Questionnaires > Setup; Procurement and sourcing > Requests for quotations > All RFQs
- Functional area: Functional areas > Operations > Procurement > Procurement

#### Create questionnaire for bid evaluation (75.35.040.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Organization administration
- Products: Supply Chain Management
- Menu path: Organization administration > Questionnaires > Design; Organization administration > Questionnaires > Setup
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-learning-design-questionnaires

From the main menu, navigate to Organization administration > Questionnaires > Design; Build a questionnaire with scoring for bid evaluation.

Test cases:

- `75.35.040.100.100.100` Create questionnaire — From the main menu, navigate to Organization administration > Questionnaires > Design; Add questions, answer groups, and scoring rules; Click Save.
- `75.35.040.100.100.200` Publish questionnaire — From the main menu, navigate to Organization administration > Questionnaires > Setup; Activate questionnaire for use in RFQ evaluation; Click Save.

#### Assign questionnaire to RFQ (75.35.040.100.175)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Requests for quotations > All RFQs
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/contract-lifecycle-management/clm-overview

From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Link questionnaire to RFQ for vendor evaluation; Click Save.

Test cases:

- `75.35.040.100.175.100` Assign questionnaire to RFQ — From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Attach questionnaire to RFQ header; Click Save.

#### Create and configure scoring methods in Dynamics 365 Supply Chain Management (75.35.040.100.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Request for quotation > Scoring method
- Menu item: &mi=Display:PurchRFQScoringMethod
- Functional area: Functional areas > Operations > Procurement > Procurement

Create the scoring method header using captured header controls; criteria row maintenance remains blocked because no Add or row-selection action is captured. During discovery, ask how Description, Name, and Range from should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Description, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `75.35.040.100.200.100` Create a scoring method header — Use only the captured controls and stop at the stated evidence boundary.

#### Collect and score responses (75.35.040.100.225)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Requests for quotations > All RFQs
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/contract-lifecycle-management/clm-overview

From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Gather responses and calculate scores; Click Save.

Test cases:

- `75.35.040.100.225.100` Score vendor responses — From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Apply scoring and review weighted results; Click Save.

### Evaluate supplier bids using Microsoft Forms (75.35.040.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Other; Microsoft 365
- Menu path: Microsoft Forms; Microsoft Forms > Responses; Microsoft Forms > Share
- Functional area: Functional areas > Operations > Procurement > Procurement

This scenario involves using Microsoft Forms to collect supplier bid information outside of Dynamics 365, typically for ad-hoc or less formal procurement events. Forms can be distributed via email or links, and responses are aggregated for review. Data from Forms can be imported into Dynamics 365 for further analysis and record-keeping.

#### Create Microsoft Form for bid evaluation (75.35.040.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Microsoft Forms
- Products: Other
- Menu path: Microsoft Forms; Microsoft Forms > Share
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://support.microsoft.com/en-us/office/create-a-form-with-microsoft-forms-4ffb64cc-7d5d-402f-b82e-b1d49418fd9d

From the main menu, navigate to Microsoft Forms; Build a form to collect bid evaluation feedback.

Test cases:

- `75.35.040.200.100.100` Create form — From the main menu, navigate to Microsoft Forms; Add questions and scoring logic in Forms; Click Save.
- `75.35.040.200.100.200` Share form with evaluators — From the main menu, navigate to Microsoft Forms > Share; Distribute form link to internal evaluators.

#### Collect and analyze responses (75.35.040.200.175)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Microsoft Forms
- Products: Other
- Menu path: Microsoft Forms > Responses
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://support.microsoft.com/en-us/office/create-a-form-with-microsoft-forms-4ffb64cc-7d5d-402f-b82e-b1d49418fd9d

From the main menu, navigate to Microsoft Forms > Responses; Review responses and export results.

Test cases:

- `75.35.040.200.175.100` Export evaluation results — From the main menu, navigate to Microsoft Forms > Responses; Export responses to Excel for scoring.

### Evaluate supplier bids using scorecards in Dynamics 365 Supply Chain Management (75.35.040.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Requests for quotations > All RFQs; Procurement and sourcing > Setup > RFQ scoring
- Functional area: Functional areas > Operations > Procurement > Procurement

Scorecards in Dynamics 365 allow procurement teams to define weighted criteria for supplier evaluation, such as price, quality, delivery, and compliance. As bids are received, each supplier is scored against these criteria, enabling objective, transparent selection and auditability.

#### Configure bid evaluation scorecard (75.35.040.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Requests for quotations > All RFQs; Procurement and sourcing > Setup > RFQ scoring
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Procurement and sourcing > Setup > RFQ scoring; Define scoring criteria and weights for RFQ evaluation; Click Save.

Test cases:

- `75.35.040.300.100.100` Create scoring criteria — From the main menu, navigate to Procurement and sourcing > Setup > RFQ scoring; Add criteria and assign weights; Click Save.
- `75.35.040.300.100.200` Assign scorecard to RFQ — From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Link scorecard to RFQ header; Click Save.

#### Score vendor bids (75.35.040.300.175)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Requests for quotations > All RFQs
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Apply scorecard to vendor responses; Click Save.

Test cases:

- `75.35.040.300.175.100` Enter scores for vendor — From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Score vendor response per criteria; Click Save.

### Evaluate supplier bids using site visits with tracking in Dynamics 365 Supply Chain Management (75.35.040.400)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Requests for quotations > All RFQs
- Functional area: Functional areas > Operations > Procurement > Procurement

This scenario enables procurement teams to schedule and track site visits as part of supplier evaluation. Dynamics 365 can record visit outcomes, attach notes and photos, and link findings to supplier records. Site visit data can be incorporated into overall bid scoring.

#### Schedule site visit for bid evaluation (75.35.040.400.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Requests for quotations > All RFQs
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Plan and log site visits for supplier evaluation; Click Save.

Test cases:

- `75.35.040.400.100.100` Schedule site visit — From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Add visit details and assign evaluators; Click Save.

#### Record site visit findings (75.35.040.400.150)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Requests for quotations > All RFQs
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Capture observations and attach documents; Click Save.

Test cases:

- `75.35.040.400.150.100` Upload site visit report — From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Attach findings and photos to RFQ record; Click Save.

### Evaluate supplier bids using one-time vendors in Dynamics 365 Supply Chain Management (75.35.040.500)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Requests for quotations > All RFQs; Procurement and sourcing > Vendors > All vendors
- Functional area: Functional areas > Operations > Procurement > Procurement

Dynamics 365 supports the creation and management of one-time vendors for unique or infrequent procurement needs. This scenario allows procurement teams to evaluate bids from vendors who may not be part of the regular supplier base, ensuring compliance and proper onboarding even for ad-hoc purchases.

#### Create one-time vendor for bid (75.35.040.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Vendors > All vendors
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Create a temporary vendor record for RFQ participation; Click Save.

Test cases:

- `75.35.040.500.100.100` Create one-time vendor — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Enter minimal vendor details for RFQ; Click Save.

#### Link one-time vendor to RFQ (75.35.040.500.150)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Requests for quotations > All RFQs
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Add one-time vendor to RFQ vendor list; Click Save.

Test cases:

- `75.35.040.500.150.100` Add one-time vendor to RFQ — From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Include vendor in RFQ and send invitation; Click Save.

### Evaluate supplier bids using Dynamics 365 Business Central (75.35.040.600)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

Evaluate supplier bids using Dynamics 365 Business Central. This scenario describes how to evaluate supplier bids using Dynamics 365 Business Central using Business Central.

### Review and approve product proposals in Dynamics 365 Supply Chain Management (75.35.040.700)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Product proposals; Procurement and sourcing > Purchase requisitions; Procurement and sourcing > Requests for quotations > All RFQs
- Functional area: Functional areas > Operations > Procurement > Procurement

Write-in products allow requesters to specify items not found in the standard catalog during purchase requisition creation. Dynamics 365 supports review and approval of these items, ensuring proper categorization, pricing, and compliance before procurement.

#### Review write-in products from purchase requisitions (75.35.040.700.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase requisitions
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Procurement and sourcing > Purchase requisitions; Validate and approve write-in products suggested in PRs.

Test cases:

- `75.35.040.700.100.100` Review write-in product — From the main menu, navigate to Procurement and sourcing > Purchase requisitions; Check details and approve/reject write-in item.

#### Review product suggestions from RFQ responses (75.35.040.700.150)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Requests for quotations > All RFQs
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Validate suggested products from vendor RFQ responses.

Test cases:

- `75.35.040.700.150.100` Review suggested product — From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs; Approve or reject vendor-suggested product.

#### Manually review product proposals (75.35.040.700.200)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Product proposals
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Procurement and sourcing > Product proposals; Review manually submitted product proposals; Click Save.

Test cases:

- `75.35.040.700.200.100` Approve manual product proposal — From the main menu, navigate to Procurement and sourcing > Product proposals; Approve or reject manual product proposal; Click Save.

### Review product suggestions from Request for Quotation (RFQ) responses in Dynamics 365 Supply Chain Management (75.35.040.800)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.35.040.700
- Functional area: Functional areas > Operations > Procurement > Procurement

Dynamics 365 enables suppliers to suggest alternative products or solutions in their RFQ responses. Procurement teams can review, compare, and approve these suggestions, ensuring optimal sourcing and flexibility.

### Manually review product proposals in Dynamics 365 Supply Chain Management (75.35.040.900)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.35.040.700
- Functional area: Functional areas > Operations > Procurement > Procurement

Manual review of product proposals allows procurement teams to evaluate supplier offerings that may not fit standard templates or automated scoring. Dynamics 365 supports documentation, comparison, and approval of such proposals, ensuring thorough evaluation.

### Compare supplier bids and recommend an award with Copilot Cowork (75.35.040.910)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/

Procurement teams use Copilot Cowork to compare supplier bids on cost, capability, delivery, risk, and past performance. Cowork drafts a comparison workbook in Excel and an award recommendation, then routes the recommendation for approval after the buyer reviews the results.

## Manage procurement spend (75.35.050.000)

- Work item type: Process
- Type: Governance
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.2.3.5 Expedite orders and satisfy inquiries
- Functional area: Business process catalog > Source to pay

Manages procurement spend across categories, business units, and suppliers. Includes monitoring budget adherence, handling overages, enforcing signing limits, and triggering workflow escalations. Supports proactive spend governance, policy enforcement, and financial accountability.

SCOPE & OUTCOMES

- Tracks actual vs. forecasted spend
- Flags budget overages and policy violations
- Enforces signing limits and approval hierarchies
- Escalates spend exceptions via workflows
- Provides visibility into spend by category, supplier, region, and cost center

Outcomes include:

- Controlled procurement spend
- Reduced maverick buying
- Improved budget compliance
- Spend dashboards and audit trails

SPEND MANAGEMENT MODEL

Spend Dimensions

- Category: goods/services classification
- Supplier: strategic vs. tail vendors
- Region: geography-based spend tracking
- Business Unit / Cost Center: internal allocation
- Purchase Type: PO, non-PO, contract-based

Controls

- Budget thresholds
- Signing limits by role
- Escalation workflows
- Policy flags (e.g., preferred vendor enforcement)

Exceptions

- Budget overages
- Unauthorized purchases
- Non-compliant suppliers
- Emergency buys

OPERATING MODEL

- Portal-driven: Requisitioners submit purchase requests via supplier portal or ERP
- Automated workflows: Escalate based on spend thresholds, signing limits, or policy violations
- Manual oversight: Finance and procurement review flagged transactions

HIGH-LEVEL PROCESS

- 1. Define Spend Policies

- Set signing limits, budget thresholds, preferred vendor rules

- 2. Configure Spend Controls

- Enable approval workflows, policy flags, budget checks

- 3. Monitor Spend Activity

- Track actual vs. forecasted spend across dimensions

- 4. Flag Exceptions

- Identify overages, unauthorized purchases, non-compliant vendors

- 5. Escalate for Review

- Route flagged transactions to approvers based on rules

- 6. Approve or Reject

- Approvers validate, reject, or reassign based on policy

- 7. Report & Analyze

- Generate dashboards for spend trends, violations, savings

- 8. Audit & Improve

- Review spend patterns, refine thresholds, update policies

ROLES & RESPONSIBILITIES

- Procurement: Owns spend policies, reviews exceptions
- Finance/AP: Validates budget adherence, signing limits
- Business Stakeholders: Provide input on spend needs, exceptions
- Category Managers: Monitor category-level spend, enforce sourcing rules

DYNAMICS 365 SUPPORT

- Vendor Information Management: Links spend to supplier profiles
- Purchasing Policies: Enforce spend controls, preferred vendor usage
- Workflow Automation: Escalation routing, approvals
- Analytics (Power BI): Spend dashboards, exception tracking
- Budget Integration: Forecast vs. actual spend comparison

DELIVERABLES

- Spend policy matrix
- Configured approval workflows
- Exception handling rules
- Spend dashboards by category, supplier, region
- Audit logs of approvals, escalations, violations

### Review and react to procurement budget overages in Dynamics 365 Supply Chain Management (75.35.050.100)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Budgeting > Budget register entries; Procurement and sourcing > Purchase requisitions or Purchase orders
- Menu item: $mi=BudgetTransactions
- Functional area: Functional areas > Operations > Procurement > Procurement

#### Monitor procurement budget overages (75.35.050.100.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase requisitions or Purchase orders
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Procurement and sourcing > Purchase requisitions or Purchase orders; Review budget control warnings/errors triggered during PR/PO creation.

Test cases:

- `75.35.050.100.100.100` Review budget control message — From the main menu, navigate to Procurement and sourcing > Purchase requisitions or Purchase orders; Open the budget control message on PR/PO and note the overage amount.
- `75.35.050.100.100.200` Export budget check details — From the main menu, navigate to Procurement and sourcing > Purchase requisitions or Purchase orders; Export details of failed budget check for analysis.

#### Take corrective action on overage (75.35.050.100.175)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: Budgeting
- Products: Supply Chain Management
- Menu path: Budgeting > Budget register entries; Procurement and sourcing > Purchase requisitions or Purchase orders
- Menu item: $mi=BudgetTransactions
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Procurement and sourcing > Purchase requisitions or Purchase orders; Adjust PR/PO or request budget transfer to resolve overage.

Test cases:

- `75.35.050.100.175.100` Reduce PR/PO line amount — From the main menu, navigate to Procurement and sourcing > Purchase requisitions or Purchase orders; Edit line quantity or price to fit within budget.
- `75.35.050.100.175.200` Submit budget transfer request — From the main menu, navigate to Budgeting > Budget register entries; Create a budget transfer entry and submit for approval.

### Review and react to procurement budget overages in Dynamics 365 Business Central (75.35.050.101)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

Review and react to procurement budget overages in Dynamics 365 Business Central. This scenario describes how to review and react to procurement budget overages in Dynamics 365 Business Central using Business Central.

### Review and react to procurement signing limit escalations in Dynamics 365 Supply Chain Management (75.35.050.200)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Workflow work items; Workflow work items / Notifications; Workflow work items > Approve; Workflow work items > Delegate
- Functional area: Functional areas > Operations > Procurement > Procurement

This scenario in Dynamics 365 finance and operations apps automates the enforcement of procurement signing limits based on user roles, dollar thresholds, and organizational policies. When a procurement transaction exceeds a user’s signing authority, the system triggers an escalation workflow, routing the transaction to the appropriate approver(s) for review and authorization. The process ensures compliance with delegation of authority (DOA) policies, maintains audit trails, and supports flexible configuration for different business units or legal entities.

#### Monitor signing limit escalations (75.35.050.200.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Common
- Products: Supply Chain Management
- Menu path: Workflow work items; Workflow work items / Notifications
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Procurement and sourcing > Work items assigned to me; Identify PR/PO workflows escalated due to signing limit thresholds.

Test cases:

- `75.35.050.200.100.100` Review escalation notification — From the main menu, navigate to Workflow work items / Notifications; Open workflow notification and confirm escalation reason.
- `75.35.050.200.100.200` Access escalated PR/PO — From the main menu, navigate to Workflow work items; Navigate to the escalated document from the work item.

#### Approve or reassign escalated document (75.35.050.200.175)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: Common
- Products: Supply Chain Management
- Menu path: Workflow work items > Approve; Workflow work items > Delegate
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Workflow work items > Actions; Approve, reject, or delegate escalated PR/PO.

Test cases:

- `75.35.050.200.175.100` Approve escalated PR/PO — From the main menu, navigate to Workflow work items > Approve; Approve the document after review.
- `75.35.050.200.175.200` Delegate escalated PR/PO — From the main menu, navigate to Workflow work items > Delegate; Delegate to another approver if needed.

### Review and react to procurement workflow escalations in Dynamics 365 Supply Chain Management (75.35.050.300)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Workflow work items; Workflow work items / Notifications; Workflow work items > Approve; Workflow work items > Delegate
- Functional area: Functional areas > Operations > Procurement > Procurement

In Dynamics 365 finance and operations apps, procurement workflow escalations manage exceptions and bottlenecks in the procurement process. When a workflow step (e.g., invoice approval, PO creation, vendor onboarding) is delayed or blocked, the system automatically escalates the task to designated backup approvers or managers. Escalations can be triggered by timeouts, threshold breaches, or manual intervention, ensuring timely resolution and maintaining process continuity. The system provides visibility into workflow status, tracks escalation actions, and supports audit and compliance requirements.

#### Monitor workflow escalations (75.35.050.300.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Common
- Products: Supply Chain Management
- Menu path: Workflow work items; Workflow work items / Notifications
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Procurement and sourcing > Work items assigned to me; Track escalations triggered by overdue approvals or workflow conditions.

Test cases:

- `75.35.050.300.100.100` Review workflow escalation notification — From the main menu, navigate to Workflow work items / Notifications; Open escalation notification and confirm reason.
- `75.35.050.300.100.200` Access escalated workflow document — From the main menu, navigate to Workflow work items; Navigate to the escalated PR/PO from the work item.

#### Take action on escalated workflow (75.35.050.300.175)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: Common
- Products: Supply Chain Management
- Menu path: Workflow work items > Approve; Workflow work items > Delegate
- Alt. sequence: 75.35.040.700
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Workflow work items > Actions; Approve, reject, or delegate escalated workflow items.

Test cases:

- `75.35.050.300.175.100` Approve escalated workflow item — From the main menu, navigate to Workflow work items > Approve; Approve the escalated document.
- `75.35.050.300.175.200` Delegate escalated workflow item — From the main menu, navigate to Workflow work items > Delegate; Delegate to another approver if needed.

## Contract suppliers for goods (75.35.060.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Other
- APQC: 4.2.3.5 Expedite orders and satisfy inquiries
- Functional area: Business process catalog > Source to pay

Formalizes agreements with suppliers for the provision of tangible goods. Contracts define pricing, delivery terms, quality standards, and compliance requirements. Supports structured purchase agreements and automated workflows in Dynamics 365 SCM, with document intelligence via Microsoft Syntex.

Scope & Outcomes

- Establishes binding contracts for physical goods
- Defines item-level pricing, delivery schedules, and quality expectations
- Enables automated PO generation and trade agreement enforcement
- Outcomes include searchable contracts, validated terms, and supplier performance linkage

Contracting Model

- Contract Types: Purchase agreements, master supply agreements
- Attributes: Item codes, quantities, pricing tiers, delivery terms, quality clauses
- Syntex Capabilities: AI-based metadata extraction, clause tagging, compliance classification
- SCM Features: Trade agreement setup, approved vendor lists, PO automation

Operating Model

- Portal-driven contract intake and updates
- Syntex automates classification, tagging, and metadata enrichment
- SCM binds contracts to vendor records and enforces terms during purchasing

High-Level Process

- 1. Define contract scope and item specifications
- 2. Draft using templates and clause libraries
- 3. Review and approve via procurement/legal workflows
- 4. Upload to SharePoint with Syntex tagging
- 5. Link to vendor record and trade agreement in SCM
- 6. Monitor contract usage and performance
- 7. Renew or amend as needed

Dynamics 365 Support

- Vendor Information Management
- Purchase Agreements in SCM
- Microsoft Syntex for contract processing
- Power BI dashboards for contract usage and supplier performance

### Create supplier goods contracts with Microsoft Syntex (75.35.060.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Other; SharePoint
- Menu path: Library > Automate > Power Automate flow; Library > Details pane > Compliance details; Library > New > From template (Content assembly); Library > Share; Library settings > Applied models; SharePoint admin center > Create site (Content center); SharePoint site > New > Document library; Syntex > Content assembly > New template; Syntex > Model gallery > Document processing
- Functional area: Functional areas > Operations > Procurement > Procurement

#### Configure Syntex content center and goods contract library (75.35.060.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Not applicable
- Products: Other
- Menu path: SharePoint admin center > Create site (Content center); SharePoint site > New > Document library
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/en-us/microsoft-365/documentprocessing/syntex-overview?view=o365-worldwide

From the main menu, navigate to Microsoft 365 admin center > Setup > Microsoft Syntex; Ensure Syntex is enabled and a content center/library exists for goods contracts.

Test cases:

- `75.35.060.100.100.100` Create content center site — From the main menu, navigate to SharePoint admin center > Create site (Content center); Provision a Syntex content center for models/templates.
- `75.35.060.100.100.200` Create goods contracts library — From the main menu, navigate to SharePoint site > New > Document library; Create a document library with metadata columns for goods contracts.

#### Build structured goods contract template (Content assembly) (75.35.060.100.175)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Syntex
- Products: Other
- Menu path: Library > New > From template (Content assembly); Syntex > Content assembly > New template
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/en-us/microsoft-365/documentprocessing/syntex-overview?view=o365-worldwide

From the main menu, navigate to Syntex > Content assembly > Create template; Create reusable goods contract templates with placeholders and rules.

Test cases:

- `75.35.060.100.175.100` Create goods contract template — From the main menu, navigate to Syntex > Content assembly > New template; Add placeholders, default values, and rules; publish template.
- `75.35.060.100.175.200` Generate goods contract from template — From the main menu, navigate to Library > New > From template (Content assembly); Instantiate a new goods contract DOCX/PDF with bound metadata.

#### Configure metadata extraction/classification for goods contracts (75.35.060.100.250)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Syntex
- Products: Other
- Menu path: Library settings > Applied models; Syntex > Model gallery > Document processing
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/en-us/microsoft-365/documentprocessing/syntex-overview?view=o365-worldwide

From the main menu, navigate to Syntex > Model gallery > Document processing; Train a model to extract key fields (supplier, term, amount) for goods contracts.

Test cases:

- `75.35.060.100.250.100` Train extractor for goods contract fields — From the main menu, navigate to Syntex > Model gallery > Document processing; Label samples and map fields to library columns; publish model.
- `75.35.060.100.250.200` Apply model to goods contracts library — From the main menu, navigate to Library settings > Applied models; Associate model; validate extracted fields populate columns.

#### Configure approval and retention for goods contracts (75.35.060.100.325)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Not applicable
- Products: Other
- Menu path: Library > Automate > Power Automate flow; Library > Details pane > Compliance details
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/en-us/purview/records-management

From the main menu, navigate to Power Automate > Create flow or Microsoft Purview > Records management; Add approval flow and retention/labeling for goods contracts.

Test cases:

- `75.35.060.100.325.100` Submit goods contract for approval — From the main menu, navigate to Library > Automate > Power Automate flow; Trigger approval flow; record approver outcome and comments.
- `75.35.060.100.325.200` Apply retention label to goods contract — From the main menu, navigate to Library > Details pane > Compliance details; Apply a retention label/policy to the goods contract.

#### Secure and share goods contract (75.35.060.100.400)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Not applicable
- Products: Other
- Menu path: Library > Share
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/en-us/microsoft-365/documentprocessing/syntex-overview?view=o365-worldwide

From the main menu, navigate to Library > Manage access / Share; Set permissions; share with stakeholders (view/edit).

Test cases:

- `75.35.060.100.400.100` Share goods contract with vendor team — From the main menu, navigate to Library > Share; Grant limited external/shared access per policy.

## Contract suppliers for services (75.35.070.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Other
- APQC: 4.2.3.5 Expedite orders and satisfy inquiries
- Functional area: Business process catalog > Source to pay

Establishes contracts with service providers for consulting, maintenance, logistics, or other non-tangible deliverables. Contracts focus on scope of work, milestones, SLAs, and billing terms. Uses Microsoft Syntex for document intelligence and SCM for service contract tracking.

Scope & Outcomes

- Formalizes service delivery expectations and payment terms
- Captures SLAs, resource commitments, and compliance clauses
- Supports milestone-based billing and performance monitoring
- Outcomes include searchable service contracts, validated SLAs, and audit trails

Contracting Model

- Contract Types: Statements of Work (SOW), service agreements, retainer contracts
- Attributes: Scope of work, timelines, SLAs, billing schedules, resource profiles
- Syntex Capabilities: Clause extraction, SLA tagging, compliance classification
- SCM Features: Service contract tracking, milestone billing, vendor performance linkage

Operating Model

- Portal-driven contract submission and updates
- Syntex enriches metadata and tags SLA clauses
- SCM tracks service delivery and billing milestones

High-Level Process

- 1. Define service scope and deliverables
- 2. Draft contract with SLA and billing terms
- 3. Review and approve via legal/procurement workflows
- 4. Upload to SharePoint with Syntex tagging
- 5. Link to vendor record and service tracking in SCM
- 6. Monitor service delivery and milestone completion
- 7. Renew or amend based on performance

Dynamics 365 Support

- Vendor Information Management
- Service contract tracking in SCM
- Microsoft Syntex for SLA tagging and metadata enrichment
- Power BI dashboards for service performance and billing

### Create supplier services contracts with Microsoft Syntex (75.35.070.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Other; SharePoint
- Menu path: Library > Automate > Power Automate flow; Library > Details pane > Compliance details; Library > New > From template (Content assembly); Library > Share; Library settings > Applied models; SharePoint admin center > Create site (Content center); SharePoint site > New > Document library; Syntex > Content assembly > New template; Syntex > Model gallery > Document processing
- Functional area: Functional areas > Operations > Procurement > Procurement

#### Configure Syntex content center and services contract library (75.35.070.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Not applicable
- Products: Other
- Menu path: SharePoint admin center > Create site (Content center); SharePoint site > New > Document library
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/en-us/microsoft-365/documentprocessing/syntex-overview?view=o365-worldwide

From the main menu, navigate to Microsoft 365 admin center > Setup > Microsoft Syntex; Ensure Syntex is enabled and a content center/library exists for services contracts.

Test cases:

- `75.35.070.100.100.100` Create content center site — From the main menu, navigate to SharePoint admin center > Create site (Content center); Provision a Syntex content center for models/templates.
- `75.35.070.100.100.200` Create services contracts library — From the main menu, navigate to SharePoint site > New > Document library; Create a document library with metadata columns for services contracts.

#### Build structured services contract template (Content assembly) (75.35.070.100.175)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Syntex
- Products: Other
- Menu path: Library > New > From template (Content assembly); Syntex > Content assembly > New template
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/en-us/microsoft-365/documentprocessing/syntex-overview?view=o365-worldwide

From the main menu, navigate to Syntex > Content assembly > Create template; Create reusable services contract templates with placeholders and rules.

Test cases:

- `75.35.070.100.175.100` Create services contract template — From the main menu, navigate to Syntex > Content assembly > New template; Add placeholders, default values, and rules; publish template.
- `75.35.070.100.175.200` Generate services contract from template — From the main menu, navigate to Library > New > From template (Content assembly); Instantiate a new services contract DOCX/PDF with bound metadata.

#### Configure metadata extraction/classification for services contracts (75.35.070.100.250)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Syntex
- Products: Other
- Menu path: Library settings > Applied models; Syntex > Model gallery > Document processing
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/en-us/microsoft-365/documentprocessing/syntex-overview?view=o365-worldwide

From the main menu, navigate to Syntex > Model gallery > Document processing; Train a model to extract key fields (supplier, term, amount) for services contracts.

Test cases:

- `75.35.070.100.250.100` Train extractor for services contract fields — From the main menu, navigate to Syntex > Model gallery > Document processing; Label samples and map fields to library columns; publish model.
- `75.35.070.100.250.200` Apply model to services contracts library — From the main menu, navigate to Library settings > Applied models; Associate model; validate extracted fields populate columns.

#### Configure approval and retention for services contracts (75.35.070.100.325)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Not applicable
- Products: Other
- Menu path: Library > Automate > Power Automate flow; Library > Details pane > Compliance details
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/en-us/purview/records-management

From the main menu, navigate to Power Automate > Create flow or Microsoft Purview > Records management; Add approval flow and retention/labeling for services contracts.

Test cases:

- `75.35.070.100.325.100` Submit services contract for approval — From the main menu, navigate to Library > Automate > Power Automate flow; Trigger approval flow; record approver outcome and comments.
- `75.35.070.100.325.200` Apply retention label to services contract — From the main menu, navigate to Library > Details pane > Compliance details; Apply a retention label/policy to the services contract.

#### Secure and share services contract (75.35.070.100.400)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Not applicable
- Products: Other
- Menu path: Library > Share
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/en-us/microsoft-365/documentprocessing/syntex-overview?view=o365-worldwide

From the main menu, navigate to Library > Manage access / Share; Set permissions; share with stakeholders (view/edit).

Test cases:

- `75.35.070.100.400.100` Share services contract with vendor team — From the main menu, navigate to Library > Share; Grant limited external/shared access per policy.
