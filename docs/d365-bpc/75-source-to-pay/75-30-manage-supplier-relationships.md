# Manage supplier relationships (75.30.000.000)

End-to-end process: **Source to pay** (75.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.2 Procure materials and services
- Functional area: Business process catalog > Source to pay
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/procure-to-pay-manage-vendor-relationships-overview

This article explains how to use the manage vendor relationships business process in Dynamics 365 Commerce, Finance, Project Operations, and Supply Chain Management. This process is part of the procure to pay end-to-end process. It helps you find, select, and evaluate vendors for your business needs.

The manage vendor relationships business process area is an essential part of the procure to pay process in Dynamics 365 Supply Chain Management. Dynamics 365 includes a comprehensive set of capabilities to help you streamline vendor management. You can use it to:

- Search for potential vendors based on product type, location, price, and other criteria.
- Approve qualified vendors and create vendor records with all the relevant information.
- Update vendor records as needed, such as changing bank accounts or payment terms.
- Monitor vendor performance using various metrics, such as delivery time, quality, and compliance.
- Collaborate with vendors through a centralized platform that shows purchase orders, invoices, and consignment stock.

The manage vendor relationships business process area helps you optimize your supply chain operations and achieve better business outcomes. You should implement it at the start of your Dynamics 365 Supply Chain Management implementation. It's a foundational process for any organization.


## Discover suppliers (75.30.010.000)

- Work item type: Process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 4.2.2 Select suppliers and develop/maintain contracts
- Functional area: Business process catalog > Source to pay

Develop supplier segments organizes the vendor base into meaningful groups so procurement can target sourcing strategies, enforce policies, track supplier diversity, and optimize buying outcomes across categories, regions, and business units.

This process supports both portal-driven segmentation (via supplier collaboration) and manual maintenance in the ERP, and it explicitly includes supplier diversity attributes and purchasing demographics.

Scope and outcomes The process defines the segmentation framework, enriches suppliers with the attributes that place them into segments, and keeps those segments current as suppliers onboard, update certifications, or performance shifts. Outcomes include clear segment definitions (e.g., strategic vs. transactional), validated diversity classifications, visibility into purchasing demographics (who buys from whom, where, and for what), and segment-specific playbooks for sourcing, risk, and performance management.

Segmentation model (what to capture)

- Business identity: legal entity, parent/child relationships, tax IDs, NAICS/industry, geography.
- Commercial markers: category fit, price lists/trade agreements, contract status, capacity/lead times, delivery lanes.
- Risk and compliance: sanctions/KYC status, insurance, sustainability/ESG attestations, cybersecurity posture.
- Performance: on‑time delivery, quality metrics, responsiveness, dispute rate, claim history.
- Diversity: minority‑owned, women‑owned, veteran‑owned, disability‑owned, LGBTQ+‑owned, small/disadvantaged business, indigenous, local/regional designations; certification bodies; effective/expiry dates.
- Purchasing demographics: spend by business unit/region/cost center, category mix, order frequency, average PO value, tail vs. strategic spend share.

Data sources (how it gets populated)

- Supplier collaboration portal self‑service forms for profile, certifications, banking, sustainability and diversity disclosures, with evidence uploads and dates.
- Manual entry in system for vendor groups, classifications, category assignments, and policy flags when portal is not in scope.
- Controlled imports (CSV/cXML/API) from supplier registries (e.g., diversity certifiers), CLM systems, and performance data from receiving/quality modules.

Operating model

- Portal‑driven segmentation: suppliers submit/maintain profile and certifications; workflows validate and place suppliers into segments automatically based on rules.
- Manual in‑system segmentation: procurement analysts assign vendor groups, risk scores, diversity flags, and category memberships directly in ERP when collaboration is unavailable or during transition.
- Hybrid: start manual to establish baseline, then transition segments to portal upkeep; keep critical attributes under workflow (e.g., bank changes, diversity certification).

High‑level process

- 1.  Define segment taxonomy and rules

- Set the canonical list of segments (e.g., strategic, preferred, qualified, tail), diversity attributes, and risk tiers; publish the decision rules and data dictionary.

- 2.  Configure master data and security

- Create vendor groups/classes, category associations, mandatory attributes, and approval workflows. Set role‑based access for who can view/change sensitive fields.

- 3.  Enable the supplier collaboration portal

- Publish onboarding questionnaires, required documents, and self‑service profile pages for diversity, sustainability, and banking; map each field to ERP attributes.

- 4.  Collect and validate data

- Intake portal submissions and imports; validate certifications (issuer, number, effective/expiry), run basic KYC/sanctions checks, and flag missing or expired evidence.

- 5.  Apply segmentation rules

- Assign segment, risk tier, and diversity status based on rules (e.g., spend thresholds, category fit, performance, certifications). Record effective dates and rationale.

- 6.  Enrich with purchasing demographics

- Link historic and rolling spend by BU/region/category to the supplier record; compute purchase frequency, order size, and tail‑spend indicators to refine segment placement.

- 7.  Approve and publish segments

- Route changes through workflow for procurement/category manager approval; publish segments to sourcing, requisitioning policies, and supplier performance dashboards.

- 8.  Govern usage in downstream processes

- Bind segments to policies (e.g., RFQ routing to “preferred,” auto‑blocks for “not qualified,” diversity‑spend targets in analytics, guided buying recommendations).

- 9.  Monitor and refresh

- Schedule reviews for expiring certifications, material performance shifts, M&A events; automatically notify suppliers via portal to update expiring documents.

- 10. Improve the model

- Review segment drift vs. outcomes (savings, risk incidents, diversity‑spend attainment); refine rules and thresholds; retire unused attributes.

Roles and responsibilities

- Procurement/category manager: owns taxonomy, thresholds, and approvals; resolves exceptions.
- Supplier onboarding/operations: validates submissions, runs checks, and manages workflows.
- Diversity & inclusion lead (or ESG): defines accepted certification bodies and target reporting.
- Risk/compliance: maintains KYC/sanctions rules, approves sensitive changes.
- Finance/AP: verifies banking and tax data; ensures SoD and auditability.
- Business stakeholders: supply purchasing demographics and feedback on supplier fit.

Dynamics 365 support

- Vendor information management and vendor groups/classifications for segments, risk, and policies.
- Supplier collaboration portal for self‑service profile maintenance, confirmations, and document upload.
- Purchasing policies that reference vendor groups/segments to allow/deny categories or enforce RFQs.
- Trade agreements and approved vendor list to bind segments to price/contract usage.
- Analytics via Power BI/Microsoft Fabric to report diversity spend, segment performance, tail spend, and purchasing demographics.

Supplier diversity and purchasing demographics (practical guidance)

- Diversity capture: model diversity as structured fields with certification authority, certificate ID, effective/expiry, and attach artifacts; differentiate self‑attested vs. certified.
- Targets and tracking: define percentage goals (e.g., percent of addressable spend to certified diverse suppliers) by category and region; monitor progress monthly.
- Purchasing demographics: publish a quarterly heatmap showing who buys from which segments by business unit and location; use it to rebalance work to diverse/preferred suppliers without increasing risk.
- Guardrails: enforce evidence-on-file rules for diversity claims and auto‑expire designations upon certificate expiry; route reinstatement through validation workflow.

Operational controls and KPIs

- Controls: maker‑checker for profile changes; workflow approvals for risk/diversity flags; automated reminders for expiring certifications; audit trails for attribute changes.
- KPIs: percent of spend through preferred/strategic segments; diverse‑supplier spend attainment; number of active diverse suppliers by category/region; average time to validate new supplier; share of tail spend; policy violations avoided; data completeness score for vendor profiles.

Deliverables

- Segmentation taxonomy and data dictionary.
- Configured vendor groups/classifications and workflows.
- Onboarding questionnaires and document lists (portal).
- Diversity certification playbook and accepted issuers list.
- Dashboards: diversity spend, purchasing demographics, segment performance.

### Analyze supplier risk in Dynamics 365 Supply Chain Management (75.30.010.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Inquiries > Supply risk assessment; Procurement and sourcing > Workspaces > Supply risk assessment
- Functional area: Functional areas > Operations > Procurement > Procurement

#### Access supply risk assessment workspace (75.30.010.100.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Workspaces > Supply risk assessment
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Access the workspace to analyze supplier risk.

Test cases:

- `75.30.010.100.100.100` Open supply risk assessment workspace — From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Open the workspace and confirm tiles/KPIs load.

#### Analyze embedded supplier performance report (75.30.010.100.200)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Workspaces > Supply risk assessment
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Open the performance report to review OTIF and related KPIs.

Test cases:

- `75.30.010.100.200.100` Analyze OTIF KPIs — From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Review on-time, in-full, and OTIF KPIs; Slice by vendor, product, or region as needed.
- `75.30.010.100.200.200` Filter performance by vendor group — From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Filter performance reports by vendor group as needed.

#### Analyze embedded risk assessment report (75.30.010.100.300)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Workspaces > Supply risk assessment
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Open the risk assessment report to review planned purchase risk breakdown.

Test cases:

- `75.30.010.100.300.100` Select master plan filter — From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Select the master plan filter to scope planned orders and recalculate visuals.
- `75.30.010.100.300.200` Identify topâ€‘risk products — From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Use the risk overview to find the top high-risk products by quantity or amount.
- `75.30.010.100.300.300` Analyze planned purchase risk breakdown — From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Drill into item groups to view detailed planned purchase risk breakdown.

#### View integrated risk and performance report (75.30.010.100.400)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Inquiries > Supply risk assessment
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Procurement and sourcing > Inquiries > Supply risk assessment; Open the integrated risk and performance report as needed.

Test cases:

- `75.30.010.100.400.100` Open integrated report — From the main menu, navigate to Procurement and sourcing > Inquiries > Supply risk assessment; Launch the integrated report and confirm slicers load.

#### Compare vendor locations and supply flow (75.30.010.100.500)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Workspaces > Supply risk assessment
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Use maps and flow views to compare past vs planned supply origins and routes.

Test cases:

- `75.30.010.100.500.100` Compare vendor locations on maps — From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; View side-by-side geographic heat maps to compare past vs planned supply.
- `75.30.010.100.500.200` Compare supply flow routes — From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Review source-to-delivery flow and filter by delivery methods for at-risk items.

#### Share and export insights (75.30.010.100.600)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Workspaces > Supply risk assessment
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Export visuals/data for stakeholder review or mitigation planning.

Test cases:

- `75.30.010.100.600.100` Export report view — From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Open the desired report; Click Export to export the report view to Excel or PDF.

### Register as vendor on the portal in Dynamics 365 Supply Chain Management (75.30.010.200)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Bank accounts; Certificates; Company profile; Procurement and sourcing > Setup > Approved vendor list; Procurement and sourcing > Vendor collaboration > Contacts/Users; Procurement and sourcing > Vendor collaboration > Global vendors; Procurement and sourcing > Vendor collaboration > Registration requests; Procurement and sourcing > Vendors > All vendors; Supplier Engagement app > Global vendors
- Menu item: $mi=BankAccountTableListPage
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Register as vendor in the Vendor portal. Setup a vendor record to use vendor portal.  To complete a vendor request, a vendor contact person must complete the prospective vendor registration wizard. In the Vendor request configurations form, you can create profiles that specify required fields and visible fields in the prospective vendor registration wizard. The vendor registration wizard will start out by asking the prospective vendor user which country/region the vendor is doing business in. This information determines the applicable configuration. If no specific configuration is defined for a country/region, a default configuration will be used. Prospective vendor registration request list page – Based on the information that is provided in the prospective vendor registration request, a procurement professional decides whether the vendor should be onboarded. The procurement professional views the incoming request on the Prospective vendor registration requests list page.

#### Register on supplier portal (75.30.010.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

From the supplier portal, click Register to begin the registration process; Enter required company and contact information; Submit the registration request for review.

Test cases:

- `75.30.010.200.100.100` Open registration page — From the supplier portal, click Register to open the registration page.
- `75.30.010.200.100.200` Submit registration request — From the supplier portal, complete the registration form and click Submit to send the request for approval.

#### Review and approve registration request (75.30.010.200.175)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Vendor collaboration > Registration requests
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

From the main menu, navigate to Procurement and sourcing > Vendor collaboration > Registration requests; Review and approve or reject registration requests as needed.

Test cases:

- `75.30.010.200.175.100` Review registration request — From the main menu, navigate to Procurement and sourcing > Vendor collaboration > Registration requests; Select the registration request to review.
- `75.30.010.200.175.200` Approve registration request — From the main menu, navigate to Procurement and sourcing > Vendor collaboration > Registration requests; Select the request and click Approve.
- `75.30.010.200.175.300` Reject registration request — From the main menu, navigate to Procurement and sourcing > Vendor collaboration > Registration requests; Select the request and click Reject.

#### Create and configure vendor request configuration in Dynamics 365 Finance (75.30.010.200.210)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Procurement and sourcing > Setup > Vendors > Vendor request configurations
- Menu item: VendProspectiveVendorRegistrationConfig
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Use the captured Vendor request configurations surface to create and configure vendor request configuration in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `75.30.010.200.210.100` Create vendor request configuration — Prerequisite: open the cached Vendor request configurations page and perform one profile-supported objective: Create vendor request configuration. Do not infer continuation beyond captured controls.
- `75.30.010.200.210.200` View vendor request configuration — Prerequisite: open the cached Vendor request configurations page and perform one profile-supported objective: View vendor request configuration. Do not infer continuation beyond captured controls.
- `75.30.010.200.210.300` Copy configuration — Prerequisite: open the cached Vendor request configurations page and perform one profile-supported objective: Copy configuration. Do not infer continuation beyond captured controls.
- `75.30.010.200.210.400` Delete vendor request configuration — Prerequisite: open the cached Vendor request configurations page and perform one profile-supported objective: Delete vendor request configuration. Do not infer continuation beyond captured controls.

#### Invite vendor user and assign portal access (75.30.010.200.275)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Vendor collaboration > Contacts/Users
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

From the main menu, navigate to Procurement and sourcing > Vendor collaboration > Contacts/Users; Invite vendor users and assign portal roles as needed.

Test cases:

- `75.30.010.200.275.100` Invite vendor user — From the main menu, navigate to Procurement and sourcing > Vendor collaboration > Contacts/Users; Click Invite to send a portal invitation to the vendor user.
- `75.30.010.200.275.200` Assign portal role — From the main menu, navigate to Procurement and sourcing > Vendor collaboration > Contacts/Users; Assign the appropriate portal role(s) to the vendor user and click Save.

#### Complete onboarding data on portal (75.30.010.200.350)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Cash and bank management
- Products: Supply Chain Management
- Menu path: Bank accounts; Certificates; Company profile
- Menu item: $mi=BankAccountTableListPage
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

From the supplier portal, log in and complete onboarding data such as company profile, certificates, and bank account information.

Test cases:

- `75.30.010.200.350.100` Update company profile — From the supplier portal, navigate to Company profile; Update company details and click Save.
- `75.30.010.200.350.200` Upload certificates — From the supplier portal, navigate to Certificates; Click Upload to add new certificates and click Save.
- `75.30.010.200.350.300` Add bank account — From the supplier portal, navigate to Bank accounts; Click Add to enter bank account details and click Save.

#### Qualify global vendor (75.30.010.200.400)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Vendor collaboration > Global vendors
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

From the main menu, navigate to Procurement and sourcing > Vendor collaboration > Global vendors; Qualify the vendor as needed and click Save.

Test cases:

- `75.30.010.200.400.100` Qualify global vendor — From the main menu, navigate to Procurement and sourcing > Vendor collaboration > Global vendors; Change status to Qualified after due diligence.
- `75.30.010.200.400.200` Disqualify global vendor — From the main menu, navigate to Procurement and sourcing > Vendor collaboration > Global vendors; Change status to Disqualified as needed.

#### Create vendor record in back office (75.30.010.200.550)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Vendors > All vendors
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Click New to create a vendor record; Enter required details and click Save.

Test cases:

- `75.30.010.200.550.100` Create vendor — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Click New to create a vendor; Enter required details and click Save.
- `75.30.010.200.550.200` Add vendor banking — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Navigate to Bank accounts; Click Add and enter bank account details; Click Save.

#### Flag vendor as prospective (not approved) (75.30.010.200.625)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Vendors > All vendors
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Set the vendor status to Prospective (not approved); Click Save.

Test cases:

- `75.30.010.200.625.100` Put vendor on hold — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Vendor hold; Set the hold type and click Save.
- `75.30.010.200.625.200` Submit vendor for approval — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Submit for approval.

#### Maintain approved vendor list (optional) (75.30.010.200.700)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Approved vendor list
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/approve-vendors-specific-products

From the main menu, navigate to Procurement and sourcing > Setup > Approved vendor list; Add, edit, or remove approved vendors as needed; Click Save.

Test cases:

- `75.30.010.200.700.100` Add approved vendor list record — From the main menu, navigate to Procurement and sourcing > Setup > Approved vendor list; Click New to add a vendor to the approved list; Enter vendor details and click Save.
- `75.30.010.200.700.200` Remove approved vendor list record — From the main menu, navigate to Procurement and sourcing > Setup > Approved vendor list; Select the vendor to remove; Click Delete and confirm deletion.

#### Create global vendor prospect (Dataverse) (75.30.010.200.775)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Supplier Engagement app
- Products: Supply Chain Management
- Menu path: Supplier Engagement app > Global vendors
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

From the main menu, navigate to Supplier Engagement app > Global vendors; Click New to create a global vendor prospect; Enter core company data and click Save.

Test cases:

- `75.30.010.200.775.100` Create global vendor prospect — From the main menu, navigate to Supplier Engagement app > Global vendors; Enter core company data to create a prospect; Click Save.
- `75.30.010.200.775.200` Qualify global vendor prospect — From the main menu, navigate to Supplier Engagement app > Global vendors; Enter core company data to create prospect; Change status to Qualified after due diligence; Click Save.

## Onboard new suppliers (75.30.020.000)

- Work item type: Process
- Type: Master data
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.2.2 Select suppliers and develop/maintain contracts
- Functional area: Business process catalog > Source to pay

This process governs the onboarding of new suppliers following successful application approval. It ensures vendors are properly qualified, set up in the system, and ready for transactional engagement. It includes account creation, contact and banking details setup, vendor demographic enrichment, legal entity replication, and qualification workflows.

Scope and Outcomes

- Converts approved applications into vendor accounts
- Captures and validates supplier contact and banking details
- Copies vendor profiles across legal entities
- Maintains and updates vendor demographics
- Qualifies suppliers for sourcing and purchasing
- Outcomes include active vendor records, validated banking and tax data, enriched demographics, and qualified sourcing-ready suppliers

Onboarding Model

Business Identity Legal name, registration details, tax IDs, NAICS codes, geography, parent/child relationships

Contact Information Primary contacts, email, phone, address, role-based access

Banking Details Bank name, account number, routing code, currency, country, verification status

Demographics Industry, category fit, delivery lanes, capacity, lead times

Compliance Insurance, ESG attestations, cybersecurity posture, sanctions/KYC status

Certifications Diversity, quality, environmental credentials, effective/expiry dates

Performance History If applicable, includes legacy data on delivery, quality, responsiveness

Legal Entity Replication Copy vendor records to other legal entities with mapped attributes and controls

Data Sources

- Supplier collaboration portal: onboarding forms, document uploads, certifications
- Manual entry: ERP-based vendor setup for non-portal suppliers
- Controlled imports: CSV, cXML, API from registries, certifiers, CLM systems
- Performance data: receiving, quality, and finance modules

Operating Model

- Portal-driven onboarding: suppliers submit profiles, documents, certifications
- Manual onboarding: procurement teams create vendor records directly in ERP
- Hybrid: initial manual setup followed by portal-based updates and maintenance

High-Level Process

- 1. Approve Application Validate supplier application and convert to vendor record

- 2. Create Vendor Account Generate vendor ID, assign vendor group, set up legal entity associations

- 3. Capture Contact and Banking Details Enter and verify contact info, banking data, tax details

- 4. Enrich Vendor Profile Add demographics, certifications, compliance attributes

- 5. Replicate Across Legal Entities Copy vendor data to relevant entities with mapped fields and controls

- 6. Qualify Vendor Assign category memberships, risk scores, diversity flags

- 7. Publish Vendor Record Make vendor available for sourcing, RFQs, purchasing

- 8. Monitor and Maintain Schedule reviews for expiring certifications, update profiles, notify suppliers

Roles and Responsibilities

- Procurement/category manager: owns onboarding criteria, approvals, vendor group assignments
- Supplier onboarding operations: validates submissions, manages workflows
- Risk/compliance: maintains KYC/sanctions rules, approves sensitive changes
- Diversity & inclusion lead: defines certification bodies, reporting targets
- Finance/AP: verifies banking and tax data, ensures SoD and auditability
- Business stakeholders: provide feedback on supplier fit and purchasing needs

Dynamics 365 Support

- Vendor information management: vendor groups, classifications, segments
- Supplier collaboration portal: self-service onboarding, document uploads
- Workflow automation: approvals, validations, notifications
- Purchasing policies: enforce sourcing rules, RFQ eligibility
- Analytics: dashboards for onboarding throughput, diversity attainment, vendor performance

Deliverables

- Configured vendor groups, classifications, workflows
- Onboarding questionnaires, document lists
- Diversity certification playbook, accepted issuers list
- Dashboards: onboarding metrics, diversity spend, vendor performance

### Add vendor bank accounts in Dynamics 365 Supply Chain Management (75.30.020.100)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.30.020.500
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

### Add vendor bank accounts in Dynamics 365 Business Central (75.30.020.101)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

From the vendor card, update vendor back accounts if using ACH for payments.

### Add vendor contacts in Dynamics 365 Supply Chain Management (75.30.020.200)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.30.020.500
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Add vendor contacts to vendor records (direct or global address book)

You can store contacts for a vendor. These contacts can then be used on documents such as purchase orders or requests for quotation (RFQs).

To add contacts for a vendor, on the All vendors page, on the Vendor tab, in the Set up group, select Contacts > Add contacts.

You can create vendor contacts from scratch. Alternatively, you can copy details from another person who is already registered in Supply Chain Management, and edit the information as you require.

### Add vendor contacts in Dynamics 365 Business Central (75.30.020.201)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Add new emails or point of contact persons for each vendor

### Approve a vendor registration from the vendor collaboration portal in Dynamics 365 Supply Chain Management (75.30.020.300)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Vendor on-boarding: Approve a vendor registration When a vendor request is approved, a vendor account is created, and the status Approved appears on both the initial prospective vendor registration request and the vendor request. Before you approve a vendor request, on the New vendor page, on the General FastTab, select Vendor group to select a vendor group.

### Approve a vendor registration in Dynamics 365 Business Central (75.30.020.301)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Approval workflows. Approve a vendor registration in Dynamics 365 Business Central. This scenario describes how to approve a vendor registration in Dynamics 365 Business Central using Business Central.

### Copy a vendor to another legal entity in Dynamics 365 Business Central (75.30.020.401)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Create a new vendor using a template/ or copy function

### Maintain vendors in Dynamics 365 Supply Chain Management (75.30.020.500)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Accounts payable
- Products: Supply Chain Management
- Menu path: Accounts payable > Vendors > All vendors; Procurement and sourcing > Vendors > All vendors; Supplier Engagement app > Global vendors > Contacts/Users
- Menu item: $mi=VendTableListPage
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Manually create a vendor record. When you create a vendor account, you enter information about the vendor. This information is used to automatically enter data in documents and to track activity that involves the vendor. For example, you can configure the following information for a vendor: Assign a vendor group. Every vendor must be assigned to a vendor group. The vendors in a vendor group have parameters that they share. For example, they might have the same terms of payment. Configure the vendor for catalog import. Vendors can provide a file that contains the catalog of their items and services. This file can be uploaded so that your workers can order from the vendor. Assign the vendor to procurement categories. Allow an existing vendor to do business with another legal entity in your organization. Put a vendor on hold for specific types of transactions. Set up banking information for the vendor, so that you can send payments electronically. Set up tax, delivery, invoice, and payment information for the vendor. By default, these settings are copied to new documents that you create for the vendor. Set up default financial dimensions that are used to automatically post transactions with the vendor to financial accounts. To speed up the process of creating vendor accounts, you can create templates. To create a template, on the Vendor page, on the Action Pane, select Options > Record info. Then select Company accounts template. Company account templates are shared with other users. You can also create a user template for your own use. You can't delete a vendor that is associated with other records, such as contacts or products

#### Manage vendor details (75.30.020.500.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Vendors > All vendors
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Add, edit, or delete vendor details as needed; Click Save.

Test cases:

- `75.30.020.500.100.100` [NEG] Delete vendor with transactions — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor with transactions; Attempt to delete; System will prevent deletion if transactions exist.
- `75.30.020.500.100.200` Create vendor manually — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Click New to create a vendor; Enter required details and click Save.
- `75.30.020.500.100.300` Delete a vendor with no transactions — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor with no transactions; Click Delete and confirm deletion.
- `75.30.020.500.100.400` Edit vendor details — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Edit, update details, and click Save.
- `75.30.020.500.100.500` Create a vendor using a template — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Click New and select a template; Enter required details and click Save.
- `75.30.020.500.100.600` Copy a vendor to another legal entity — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Copy to legal entity; Choose the target legal entity and confirm.

#### Manage vendor addresses (75.30.020.500.200)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Vendors > All vendors
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Manage addresses as needed; Click Save.

Test cases:

- `75.30.020.500.200.100` Add a new vendor address — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Addresses and Add; Enter address details and click Save.
- `75.30.020.500.200.200` Edit a vendor address — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Addresses; Select the address to edit; Click Edit, update details, and click Save.
- `75.30.020.500.200.300` Map a vendor address — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Addresses; Select the address and click Map to view on map.
- `75.30.020.500.200.400` Remove a vendor address — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Addresses; Select the address to remove; Click Delete and confirm deletion.
- `75.30.020.500.200.500` Define the default address for a vendor — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Addresses; Select the address and set as default; Click Save.
- `75.30.020.500.200.600` Make future changes to an address — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Addresses; Select the address; Schedule future changes as needed; Click Save.

#### Manage vendor contact information (75.30.020.500.300)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Vendors > All vendors
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Manage contact information as needed; Click Save.

Test cases:

- `75.30.020.500.300.100` Add contact information to a vendor — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Contact information and Add; Enter details and click Save.
- `75.30.020.500.300.200` Remove contact information from a vendor — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Contact information; Select the contact to remove; Click Delete and confirm deletion.
- `75.30.020.500.300.300` Edit contact information on a vendor — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Contact information; Select the contact to edit; Click Edit, update details, and click Save.

#### Manage vendor contact person information (75.30.020.500.400)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Vendors > All vendors; Supplier Engagement app > Global vendors > Contacts/Users
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Manage contact person information as needed; Click Save.

Test cases:

- `75.30.020.500.400.100` Add a contact person to a vendor — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Contact persons and Add; Enter details and click Save.
- `75.30.020.500.400.200` Add a vendor portal user contact to a vendor — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Contact persons and Add; Choose Portal user as the contact type; Enter details and click Save.
- `75.30.020.500.400.300` Deactivate a contact person — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Contact persons; Select the contact to deactivate; Click Deactivate and confirm.
- `75.30.020.500.400.400` Deactivate a vendor portal user — From the main menu, navigate to Supplier Engagement app > Global vendors > Contacts/Users; Select the portal user; Click Deactivate and confirm.
- `75.30.020.500.400.500` Define default contact persons roles for a vendor — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Contact persons; Set default roles for each contact as needed; Click Save.

#### Manage vendor bank accounts (75.30.020.500.500)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Vendors > All vendors
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Manage bank accounts as needed; Click Save.

Test cases:

- `75.30.020.500.500.100` Create a new vendor bank account — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Bank accounts and Add; Enter bank account details and click Save.
- `75.30.020.500.500.200` Enable and test a vendor bank account for prenotes — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Bank accounts; Enable prenotes and test as required; Click Save.
- `75.30.020.500.500.300` Deactive a vendor bank account — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Bank accounts; Select the account to deactivate; Click Deactivate and confirm.

#### Manage vendor document preferences (75.30.020.500.600)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Vendors > All vendors
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Manage document preferences as needed; Click Save.

Test cases:

- `75.30.020.500.600.100` Define Summary updates settings for a vendor — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Document preferences; Update summary settings as needed; Click Save.
- `75.30.020.500.600.200` Create Advanced notes for a vendor — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Document preferences; Update advanced notes as needed; Click Save.
- `75.30.020.500.600.300` Define Print management settings for a vendor — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Document preferences; Configure print management as needed; Click Save.

#### Maintain vendor business classifications (75.30.020.500.700)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Vendors > All vendors
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Manage business classifications as needed; Click Save.

Test cases:

- `75.30.020.500.700.100` Add business classifications to a vendor — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Business classifications and Add; Enter details and click Save.
- `75.30.020.500.700.200` Remove business classifications from a vendor — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Business classifications; Select the classification to remove; Click Delete and confirm.

#### Create and configure vendor group in Dynamics 365 Finance (75.30.020.500.720)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Accounts payable > Setup > Vendor groups
- Menu item: VendGroup
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Use the captured Vendor groups surface to create and configure vendor group in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `75.30.020.500.720.100` View vendor group — Prerequisite: open the cached Vendor groups page and perform one profile-supported objective: View vendor group. Do not infer continuation beyond captured controls.
- `75.30.020.500.720.200` Item posting — Prerequisite: open the cached Vendor groups page and perform one profile-supported objective: Item posting. Do not infer continuation beyond captured controls.
- `75.30.020.500.720.300` Default account setup — Prerequisite: open the cached Vendor groups page and perform one profile-supported objective: Default account setup. Do not infer continuation beyond captured controls.
- `75.30.020.500.720.400` Default financial dimensions — Prerequisite: open the cached Vendor groups page and perform one profile-supported objective: Default financial dimensions. Do not infer continuation beyond captured controls.
- `75.30.020.500.720.500` Deferral defaults — Prerequisite: open the cached Vendor groups page and perform one profile-supported objective: Deferral defaults. Do not infer continuation beyond captured controls.

#### Maintain responsibilities on vendors (75.30.020.500.800)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Vendors > All vendors
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Manage responsibilities as needed; Click Save.

Test cases:

- `75.30.020.500.800.100` Add responsibilities to a vendor — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Responsibilities and Add; Enter details and click Save.
- `75.30.020.500.800.200` Remove responsibilities from a vendor — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Responsibilities; Select the responsibility to remove; Click Delete and confirm.
- `75.30.020.500.800.300` Edit responsibilities on a vendor — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Responsibilities; Select the responsibility to edit; Click Edit, update details, and click Save.

#### Maintain tax information on vendors (75.30.020.500.850)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

This system process covers how to maintain tax information on vendors as part of the Maintain vendors in Dynamics 365 Supply Chain Management scenario in Supply Chain Management. It groups the related fields and actions a user completes for this task.

#### Manage vendors´ LATAM tax and legal attributes (75.30.020.500.900)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Accounts payable
- Products: Supply Chain Management
- Menu path: Accounts payable > Vendors > All vendors
- Menu item: $mi=VendTableListPage
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-tax-legal-attributes

Managing vendor tax and legal attributes in LATAM is essential to ensure compliance with local fiscal legislation. These attributes enable you to capture and maintain country-specific regulatory information, including tax identifications at different levels, permitted transactional fiscal documents, taxpayer classifications, and additional configurable concepts that can be manually defined to meet local legal requirements.

Test cases:

- `75.30.020.500.900.100` Add a vendor´s LATAM tax and legal attributes — Managing vendor tax and legal attributes in LATAM is essential to ensure compliance with local fiscal legislation. These attributes enable you to capture and maintain country-specific regulatory information, including tax identifications at different levels, permitted transactional fiscal documents, taxpayer classifications, and additional configurable concepts that can be manually defined to meet local legal requirements.
- `75.30.020.500.900.200` Edit a vendor´s LATAM tax and legal attributes — Managing vendor tax and legal attributes in LATAM is essential to ensure compliance with local fiscal legislation. These attributes enable you to capture and maintain country-specific regulatory information, including tax identifications at different levels, permitted transactional fiscal documents, taxpayer classifications, and additional configurable concepts that can be manually defined to meet local legal requirements.

### Create vendors manually in Dynamics 365 Business Central (75.30.020.501)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Manually create vendors and update information

### Maintain vendor demographics in Dynamics 365 Supply Chain Management (75.30.020.600)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.30.020.500
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Maintain vendor demographics in the vendor record for reporting.

Some companies require tracking of vendors based on their demographics. Purchases may be allocated for specific vendor groups (minority owned, woman owned, service veteran owned, HUBZone enterprise, etc.) or simply to report against.

### Maintain vendor demographics in Dynamics 365 Business Central (75.30.020.601)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Can be used as a posting group category or dimension

### Validate and qualify a vendor in Dynamics 365 Supply Chain Management (75.30.020.700)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Module: Accounts payable
- Products: Supply Chain Management
- Menu path: Accounts payable > Vendors > All vendors; Accounts receivable > Customers > All customers; Organization administration > Setup > Intercompany accounting; Organization administration > Setup > Intercompany trading relationships; Procurement and sourcing > Purchase orders > All purchase orders; Procurement and sourcing > Setup > Intercompany agreements; Procurement and sourcing > Vendors > All vendors; Supplier Engagement app > Global vendors > Contacts/Users > Invite; Supplier Engagement app > Global vendors > Contacts/Users > Roles; Supplier Engagement app > Global vendors > Qualify; Supplier Engagement app > Global vendors > Release vendor; Supplier Engagement app > Registration requests; Supplier Engagement app > Registration requests > Actions > Check duplicates; Supplier Engagement app > Registration requests > Approve; Supplier Engagement app > Registration requests > Banking; Supplier Engagement app > Registration requests > Certificates; Supplier Engagement app > Registration requests > Company; Supplier Engagement app > Registration requests > Reject; Supplier Engagement app > Registration requests > Request info; Supplier Engagement app > Registration requests > Tax
- Menu item: $mi=CustTableListPage; &mi=Display:VendTableListPage
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/accounts-payable-overview; https://learn.microsoft.com/dynamics365/finance/accounts-payable/vendor-copy; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/import-letter-credit; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-compensation-customer-vendor-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/europe/eur-00015-registration-vendor-vat-id; https://learn.microsoft.com/dynamics365/finance/localizations/europe/set-up-vendor-iso20022-credit-transfers; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-details; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-experience; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-preparation; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-establishments-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-registration-numbers-setup-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00003-naf-codes-siret-numbers; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/latam-mex-diot-declaration-statement; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/mx-00008-vendor-registration-ids; https://learn.microsoft.com/dynamics365/finance/localizations/iceland/create-vendor-account-attach-invoice-declaration-category; https://learn.microsoft.com/dynamics365/finance/localizations/japan/settle-vendor-consolidated-invoices-settle-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/japan/setup-payment-fee-japan; https://learn.microsoft.com/dynamics365/finance/localizations/japan/vendor-master-po; https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/emea-gbr-cis-construction-industry-scheme; https://learn.microsoft.com/dynamics365/finance/localizations/usa/noam-usa-form-1099-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/accounts-payable-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/one-time-vendors-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/plan-one-time-vendors-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/procurement-sourcing-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/add-certification-type-vendor-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/inventory/consignment; https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/vendors-landed-cost-settings; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/supplier-requested-confirmed-dates; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/supply-chain-calendars-master-planning; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-agent-supplier-com-follow-up; https://learn.microsoft.com/dynamics365/supply-chain/procurement/set-up-vendor-accounts; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/approve-vendors-specific-procurement-categories; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/approve-vendors-specific-products; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-vendor-account; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-vendor-bank-account; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/trade-agreement-export-posted-lines

To validate and qualify a vendor in Dynamics 365 Supply Chain Management, you need to create a vendor record, gather necessary documentation to verify their credentials, assess their capabilities against your company's requirements (including quality, price, delivery time, compliance), and then approve them as a qualified vendor for specific products or services within the system, utilizing features like vendor groups, item-vendor relations, and vendor qualification workflows Key steps involved: * Vendor Approval Process: * Create a Vendor Record: * Define Qualification Criteria: * Conduct Vendor Evaluation: * Assign Vendor Groups: * Set up Item-Vendor Relations:

#### Validate applicant information (75.30.020.700.100)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: Supplier Engagement app
- Products: Supply Chain Management
- Menu path: Supplier Engagement app > Registration requests > Actions > Check duplicates; Supplier Engagement app > Registration requests > Banking; Supplier Engagement app > Registration requests > Certificates; Supplier Engagement app > Registration requests > Company; Supplier Engagement app > Registration requests > Tax
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Supplier Engagement app > Registration requests; Review profile fields, contacts, addresses, tax IDs, banking, and certificates for completeness and compliance.

Test cases:

- `75.30.020.700.100.100` Validate company profile — From the main menu, navigate to Supplier Engagement app > Registration requests > Company; Verify legal name, DUNS/registration numbers, and address data.
- `75.30.020.700.100.200` Validate tax details — From the main menu, navigate to Supplier Engagement app > Registration requests > Tax; Confirm tax registration/VAT and tax exemption documents.
- `75.30.020.700.100.300` Validate certificates — From the main menu, navigate to Supplier Engagement app > Registration requests > Certificates; Check uploaded certifications (e.g., ISO, insurance) and expiry dates.
- `75.30.020.700.100.400` Validate banking — From the main menu, navigate to Supplier Engagement app > Registration requests > Banking; Verify banking details for format and completeness.
- `75.30.020.700.100.500` Run duplicate check — From the main menu, navigate to Supplier Engagement app > Registration requests > Actions > Check duplicates; Check for duplicate parties/vendors before approval.

#### Decide request outcome (75.30.020.700.200)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: Supplier Engagement app
- Products: Supply Chain Management
- Menu path: Supplier Engagement app > Registration requests > Approve; Supplier Engagement app > Registration requests > Reject; Supplier Engagement app > Registration requests > Request info
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Supplier Engagement app > Registration requests; Approve, request more information, or reject the registration.

Test cases:

- `75.30.020.700.200.200` Request additional information — From the main menu, navigate to Supplier Engagement app > Registration requests > Request info; Return the request to the applicant with questions or required fixes.
- `75.30.020.700.200.500` Approve registration — From the main menu, navigate to Supplier Engagement app > Registration requests > Approve; Approve the request and create a global vendor prospect.
- `75.30.020.700.200.600` Reject registration — From the main menu, navigate to Supplier Engagement app > Registration requests > Reject; Reject the request and capture the reason code.

#### Qualify global vendor (75.30.020.700.250)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: Supplier Engagement app
- Products: Supply Chain Management
- Menu path: Supplier Engagement app > Global vendors > Qualify
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Supplier Engagement app > Global vendors > Qualify; Change status to Qualified after due diligence.

Test cases:

- `75.30.020.700.250.100` Qualify global vendor — From the main menu, navigate to Supplier Engagement app > Global vendors > Qualify; Change status to Qualified after due diligence.

#### Approve global vendor and release to legal entities (75.30.020.700.300)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: Supplier Engagement app
- Products: Supply Chain Management
- Menu path: Supplier Engagement app > Global vendors > Release vendor
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

From the main menu, navigate to Supplier Engagement app > Global vendors > Approve; Approve vendor to proceed to legal entity release.

Test cases:

- `75.30.020.700.300.100` Release vendor to legal entity — From the main menu, navigate to Supplier Engagement app > Global vendors > Release vendor; Select legal entity, vendor group, and number sequence; confirm vendor created.

#### Verify vendor master in back office (75.30.020.700.450)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Confirm vendor exists and is usable in SCM.

#### Identify counterpart legal entities (75.30.020.700.500)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

From the main menu, navigate to Organization administration > Setup > Organization > Legal entities; Identify and review counterpart legal entities as needed.

#### Create intercompany vendor (receiving company) (75.30.020.700.550)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Vendors > All vendors
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Click New to create an intercompany vendor for the receiving company; Enter details and click Save.

Test cases:

- `75.30.020.700.550.100` Create intercompany vendor — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Click New to create an intercompany vendor; Enter details and click Save.

#### Create intercompany customer (selling company) (75.30.020.700.600)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Accounts receivable
- Products: Supply Chain Management
- Menu path: Accounts receivable > Customers > All customers
- Menu item: $mi=CustTableListPage
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

From the main menu, navigate to Accounts receivable > Customers > All customers; Click New to create an intercompany customer for the selling company; Enter details and click Save.

Test cases:

- `75.30.020.700.600.100` Create intercompany customer — From the main menu, navigate to Accounts receivable > Customers > All customers; Click New to create an intercompany customer; Enter details and click Save.

#### Configure intercompany trading relationship (75.30.020.700.650)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Supply Chain Management
- Menu path: Organization administration > Setup > Intercompany trading relationships
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

From the main menu, navigate to Organization administration > Setup > Intercompany trading relationships; Configure trading relationships as needed; Click Save.

Test cases:

- `75.30.020.700.650.100` Link vendor and customer as partners — From the main menu, navigate to Organization administration > Setup > Intercompany trading relationships; Link the vendor and customer as partners; Click Save.

#### Configure intercompany accounting (75.30.020.700.700)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Supply Chain Management
- Menu path: Organization administration > Setup > Intercompany accounting
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/intercompany-accounting-setup

From the main menu, navigate to Organization administration > Setup > Intercompany accounting; Configure intercompany accounting settings as needed; Click Save.

Test cases:

- `75.30.020.700.700.100` Map ledger postings for intercompany — From the main menu, navigate to Organization administration > Setup > Intercompany accounting; Map ledger postings for intercompany transactions; Click Save.

#### Maintain intercompany agreements (optional) (75.30.020.700.750)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Intercompany agreements
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

From the main menu, navigate to Procurement and sourcing > Setup > Intercompany agreements; Add, edit, or delete intercompany agreements as needed; Click Save.

Test cases:

- `75.30.020.700.750.100` Create intercompany sales agreement — From the main menu, navigate to Procurement and sourcing > Setup > Intercompany agreements; Click New to create a new sales agreement; Enter details and click Save.
- `75.30.020.700.750.200` Update intercompany agreement — From the main menu, navigate to Procurement and sourcing > Setup > Intercompany agreements; Select the agreement to update; Click Edit, update details, and click Save.

#### Validate information flow across the chain (75.30.020.700.800)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

From the main menu, navigate to Procurement and sourcing > Intercompany procurement; Validate that information flows correctly across the intercompany chain.

#### Review vendor registration queue (75.30.020.700.850)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase orders > All purchase orders
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Supplier Engagement app > Registration requests; Review the queue of new vendor registration submissions.

Test cases:

- `75.30.020.700.850.100` Create intercompany PO/SO chain — From the main menu, navigate to Procurement and sourcing > Purchase orders > All purchase orders; Create a purchase order and link to an intercompany sales order; Confirm the chain is established.
- `75.30.020.700.850.200` Use direct delivery (optional) — From the main menu, navigate to Procurement and sourcing > Purchase orders > All purchase orders; Create a direct delivery purchase order as needed; Confirm direct delivery is enabled.

#### Maintain data/value mappings (75.30.020.700.875)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: Organization administration
- Products: Supply Chain Management
- Menu path: Organization administration > Setup > Intercompany trading relationships
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

From the main menu, navigate to Organization administration > Setup > Intercompany trading relationships; Maintain data and value mappings for intercompany transactions; Click Save.

Test cases:

- `75.30.020.700.875.100` Update value mappings — From the main menu, navigate to Organization administration > Setup > Intercompany trading relationships; Select the mapping to update; Click Edit, update details, and click Save.

#### Review intercompany procurement KPIs (75.30.020.700.900)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Organization administration > Setup > Intercompany trading relationships; Supplier Engagement app > Registration requests
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

From the main menu, navigate to Procurement and sourcing > Inquiries > Intercompany procurement KPIs; Review KPIs as needed.

Test cases:

- `75.30.020.700.900.100` Deactivate intercompany relationship — From the main menu, navigate to Organization administration > Setup > Intercompany trading relationships; Select the relationship to deactivate; Click Deactivate and confirm.
- `75.30.020.700.900.200` Open registration requests — From the main menu, navigate to Supplier Engagement app > Registration requests; Open the registration queue and confirm new submissions are listed.

#### Enable vendor collaboration (75.30.020.700.950)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Accounts payable
- Products: Supply Chain Management
- Menu path: Accounts payable > Vendors > All vendors
- Menu item: &mi=Display:VendTableListPage
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors; https://learn.microsoft.com/dynamics365/finance/accounts-payable/accounts-payable-overview; https://learn.microsoft.com/dynamics365/finance/accounts-payable/vendor-copy; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/import-letter-credit; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-compensation-customer-vendor-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/europe/eur-00015-registration-vendor-vat-id; https://learn.microsoft.com/dynamics365/finance/localizations/europe/set-up-vendor-iso20022-credit-transfers; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-details; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-experience; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-preparation; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-establishments-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-registration-numbers-setup-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00003-naf-codes-siret-numbers; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/latam-mex-diot-declaration-statement; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/mx-00008-vendor-registration-ids; https://learn.microsoft.com/dynamics365/finance/localizations/iceland/create-vendor-account-attach-invoice-declaration-category; https://learn.microsoft.com/dynamics365/finance/localizations/japan/settle-vendor-consolidated-invoices-settle-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/japan/setup-payment-fee-japan; https://learn.microsoft.com/dynamics365/finance/localizations/japan/vendor-master-po; https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/emea-gbr-cis-construction-industry-scheme; https://learn.microsoft.com/dynamics365/finance/localizations/usa/noam-usa-form-1099-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/accounts-payable-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/one-time-vendors-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/plan-one-time-vendors-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/procurement-sourcing-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/add-certification-type-vendor-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/inventory/consignment; https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/vendors-landed-cost-settings; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/supplier-requested-confirmed-dates; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/supply-chain-calendars-master-planning; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-agent-supplier-com-follow-up; https://learn.microsoft.com/dynamics365/supply-chain/procurement/set-up-vendor-accounts; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/approve-vendors-specific-procurement-categories; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/approve-vendors-specific-products; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-vendor-account; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-vendor-bank-account; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/trade-agreement-export-posted-lines

From the main menu, navigate to Accounts payable > Vendors > All vendors; Select the vendor; Set Collaboration activation to Active; Click Save.

Test cases:

- `75.30.020.700.950.100` Enable vendor collaboration access — From the main menu, navigate to Accounts payable > Vendors > All vendors; Select the vendor; Set Collaboration activation to Active (PO not autoâ€‘confirmed or autoâ€‘confirmed on accept); Click Save.

#### Provision portal users and roles (75.30.020.700.975)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Supplier Engagement app
- Products: Supply Chain Management
- Menu path: Supplier Engagement app > Global vendors > Contacts/Users > Invite; Supplier Engagement app > Global vendors > Contacts/Users > Roles
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

From the main menu, navigate to Supplier Engagement app > Global vendors > Contacts/Users; Invite, assign roles to, and deactivate vendor users as needed.

Test cases:

- `75.30.020.700.975.100` Invite vendor user — From the main menu, navigate to Supplier Engagement app > Global vendors > Contacts/Users > Invite; Create a user and send invitation email.
- `75.30.020.700.975.200` Assign portal role — From the main menu, navigate to Supplier Engagement app > Global vendors > Contacts/Users > Roles; Grant appropriate portal access role(s) to the user.

## Manage active suppliers (75.30.030.000)

- Work item type: Process
- Type: Master data
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.2.2 Select suppliers and develop/maintain contracts
- Functional area: Business process catalog > Source to pay

Manages the full lifecycle of active suppliers from onboarding through relationship termination. Includes maintaining vendor records, updating banking and contact details, managing electronic ordering channels, monitoring performance, enforcing compliance, and executing offboarding procedures.

Scope & Outcomes

- Ensures supplier data remains current and accurate
- Supports transactional readiness and compliance
- Enables collaboration and performance tracking
- Facilitates controlled supplier offboarding
- Outcomes include enriched vendor profiles, validated banking and tax data, active ordering channels, performance insights, and clean termination records

Supplier Management Model Business Identity Legal name, registration details, tax IDs, NAICS codes, geography, parent/child relationships

Contacts & Access Primary contacts, email, phone, address, role-based access, notification preferences

Banking & Payment Bank name, account number, routing code, currency, country, verification status, payment terms

Demographics & Commercial Markers Category fit, delivery lanes, capacity, lead times, pricing structures, trade agreements, contract status

Compliance & Certifications Insurance, ESG attestations, cybersecurity posture, sanctions/KYC status, diversity certifications, effective/expiry dates

Performance Delivery timeliness, quality metrics, responsiveness, dispute rate, claim history

Ordering Channels EDI/cXML setup, catalog integration, punchout configuration, approved vendor list bindings

Lifecycle Status Active, paused, terminated, reason codes, termination date, reinstatement eligibility

Data Sources

- Supplier collaboration portal: profile updates, document uploads, certifications
- ERP: vendor master updates, payment terms, ordering setup
- Controlled imports: CSV/cXML/API from supplier systems, CLM, performance modules
- Manual entry: vendor group changes, policy flags, offboarding triggers

Operating Model

- Portal-driven updates: suppliers maintain profiles, submit certifications, request changes
- ERP maintenance: procurement teams manage sensitive fields, enforce workflows
- Hybrid: portal for routine updates, ERP for critical attributes and offboarding

High-Level Process

- 1. Maintain Vendor Profile Update contact, banking, tax, and demographic data Validate certifications and compliance attributes

- 2. Manage Ordering Channels Configure EDI/cXML, catalogs, punchout setups Bind vendors to approved lists and trade agreements

- 3. Monitor Performance & Compliance Track delivery, quality, responsiveness Flag issues, initiate corrective actions

- 4. Pause or Restrict Vendor Apply status changes, restrict categories, enforce RFQ exclusions

- 5. Terminate Relationship Record termination reason, date, supporting documents Disable ordering channels, notify stakeholders

- 6. Review & Refresh Schedule periodic reviews of vendor profiles, certifications, performance Notify suppliers of expiring documents, request updates

Roles & Responsibilities

- Procurement manager: owns vendor group assignments, ordering setup, offboarding approvals
- Supplier onboarding operations: validates updates, manages workflows
- Risk & compliance: maintains KYC/sanctions rules, approves sensitive changes
- Diversity & inclusion lead: monitors certification validity, reporting targets
- Finance/AP: verifies banking and tax data, ensures auditability
- Business stakeholders: provide feedback on supplier fit and performance

Dynamics 365 Support

- Vendor information management: profile updates, banking, tax, compliance
- Supplier collaboration portal: self-service updates, document uploads
- Workflow automation: approvals, validations, notifications
- Purchasing policies: enforce sourcing rules, RFQ eligibility
- Analytics: dashboards for performance, diversity spend, lifecycle status

Deliverables

- Updated vendor profiles with validated attributes
- Active ordering channels and approved vendor lists
- Performance dashboards and compliance reports
- Offboarding records with audit trail
- Diversity spend and lifecycle status metrics

### Manage vendor relationship in Dynamics 365 Supply Chain Management (75.30.030.100)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Accounts payable
- Products: Supply Chain Management
- Menu path: Accounts payable > Vendors > All vendors; Procurement and sourcing > Catalogs > External catalogs; Procurement and sourcing > Purchase orders or Accounts payable > Invoices; Procurement and sourcing > Setup > Approved vendor list; Procurement and sourcing > Vendors > All vendors; Supplier Engagement app > Global vendors > Approve/Retire; Supplier Engagement app > Global vendors > Contacts/Users; Supplier Engagement app > Global vendors > Contacts/Users > Roles
- Menu item: &mi=Display:CatExternalCatalog; &mi=Display:VendTableListPage
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/accounts-payable-overview; https://learn.microsoft.com/dynamics365/finance/accounts-payable/vendor-copy; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/import-letter-credit; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-compensation-customer-vendor-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/europe/eur-00015-registration-vendor-vat-id; https://learn.microsoft.com/dynamics365/finance/localizations/europe/set-up-vendor-iso20022-credit-transfers; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-details; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-experience; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-preparation; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-establishments-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-registration-numbers-setup-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00003-naf-codes-siret-numbers; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/latam-mex-diot-declaration-statement; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/mx-00008-vendor-registration-ids; https://learn.microsoft.com/dynamics365/finance/localizations/iceland/create-vendor-account-attach-invoice-declaration-category; https://learn.microsoft.com/dynamics365/finance/localizations/japan/settle-vendor-consolidated-invoices-settle-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/japan/setup-payment-fee-japan; https://learn.microsoft.com/dynamics365/finance/localizations/japan/vendor-master-po; https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/emea-gbr-cis-construction-industry-scheme; https://learn.microsoft.com/dynamics365/finance/localizations/usa/noam-usa-form-1099-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/accounts-payable-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/one-time-vendors-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/plan-one-time-vendors-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/procurement-sourcing-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/add-certification-type-vendor-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/inventory/consignment; https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/vendors-landed-cost-settings; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/supplier-requested-confirmed-dates; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/supply-chain-calendars-master-planning; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-agent-supplier-com-follow-up; https://learn.microsoft.com/dynamics365/supply-chain/procurement/set-up-vendor-accounts; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/approve-vendors-specific-procurement-categories; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/approve-vendors-specific-products; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-vendor-account; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-vendor-bank-account; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/trade-agreement-export-posted-lines

#### Pause vendor relationship (75.30.030.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Accounts payable > Vendors > All vendors; Procurement and sourcing > Setup > Approved vendor list; Procurement and sourcing > Vendors > All vendors; Supplier Engagement app > Global vendors > Contacts/Users > Roles
- Menu item: &mi=Display:VendTableListPage
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/accounts-payable-overview; https://learn.microsoft.com/dynamics365/finance/accounts-payable/vendor-copy; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/import-letter-credit; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-compensation-customer-vendor-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/europe/eur-00015-registration-vendor-vat-id; https://learn.microsoft.com/dynamics365/finance/localizations/europe/set-up-vendor-iso20022-credit-transfers; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-details; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-experience; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-preparation; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-establishments-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-registration-numbers-setup-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00003-naf-codes-siret-numbers; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/latam-mex-diot-declaration-statement; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/mx-00008-vendor-registration-ids; https://learn.microsoft.com/dynamics365/finance/localizations/iceland/create-vendor-account-attach-invoice-declaration-category; https://learn.microsoft.com/dynamics365/finance/localizations/japan/settle-vendor-consolidated-invoices-settle-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/japan/setup-payment-fee-japan; https://learn.microsoft.com/dynamics365/finance/localizations/japan/vendor-master-po; https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/emea-gbr-cis-construction-industry-scheme; https://learn.microsoft.com/dynamics365/finance/localizations/usa/noam-usa-form-1099-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/accounts-payable-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/one-time-vendors-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/plan-one-time-vendors-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/procurement-sourcing-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/add-certification-type-vendor-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/inventory/consignment; https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/vendors-landed-cost-settings; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/supplier-requested-confirmed-dates; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/supply-chain-calendars-master-planning; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-agent-supplier-com-follow-up; https://learn.microsoft.com/dynamics365/supply-chain/procurement/set-up-vendor-accounts; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/approve-vendors-specific-procurement-categories; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/approve-vendors-specific-products; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-vendor-account; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-vendor-bank-account; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/trade-agreement-export-posted-lines

From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Vendor hold and set the appropriate hold type; Click Save.

Test cases:

- `75.30.030.100.100.100` Set vendor hold (all) — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Vendor hold; Set hold type to All; Click Save.
- `75.30.030.100.100.200` Set vendor hold (ordering) — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Vendor hold; Set hold type to Ordering; Click Save.
- `75.30.030.100.100.300` Disable vendor collaboration — From the main menu, navigate to Accounts payable > Vendors > All vendors; Select the vendor; Set Collaboration activation to Inactive; Click Save.
- `75.30.030.100.100.400` Remove portal role for a vendor user — From the main menu, navigate to Supplier Engagement app > Global vendors > Contacts/Users > Roles; Remove portal role(s) to block access; Click Save.
- `75.30.030.100.100.500` Restrict approved vendor list — From the main menu, navigate to Procurement and sourcing > Setup > Approved vendor list; Remove vendor from Approved vendor list to prevent item/category supply; Click Save.

#### Create and configure customer and vendor balance netting in Dynamics 365 Finance (75.30.030.100.210)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Payments > Netting > Customer and vendor balance netting
- Menu item: NettingOverview
- Functional area: Functional areas > Operations > Procurement > Procurement

Use the captured Customer and vendor balance netting surface to create and configure customer and vendor balance netting in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `75.30.030.100.210.100` View customer and vendor balance netting — Prerequisite: open the cached Customer and vendor balance netting page and perform one profile-supported objective: View customer and vendor balance netting. Do not infer continuation beyond captured controls.
- `75.30.030.100.210.200` Create netting — Prerequisite: open the cached Customer and vendor balance netting page and perform one profile-supported objective: Create netting. Do not infer continuation beyond captured controls.
- `75.30.030.100.210.300` Automatic netting — Prerequisite: open the cached Customer and vendor balance netting page and perform one profile-supported objective: Automatic netting. Do not infer continuation beyond captured controls.
- `75.30.030.100.210.400` Netting history — Prerequisite: open the cached Customer and vendor balance netting page and perform one profile-supported objective: Netting history. Do not infer continuation beyond captured controls.

#### End vendor relationship (75.30.030.100.250)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Catalogs > External catalogs; Procurement and sourcing > Purchase orders or Accounts payable > Invoices; Procurement and sourcing > Setup > Approved vendor list; Supplier Engagement app > Global vendors > Approve/Retire; Supplier Engagement app > Global vendors > Contacts/Users
- Menu item: &mi=Display:CatExternalCatalog
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/source-to-pay-manage-vendor-relationships-overview

From the main menu, navigate to Supplier Engagement app > Global vendors; Retire the global vendor and revoke access as needed.

Test cases:

- `75.30.030.100.250.100` Approve vendor retirement — From the main menu, navigate to Supplier Engagement app > Global vendors > Approve/Retire; Approve or retire the global vendor.
- `75.30.030.100.250.200` Revoke portal access and deactivate users — From the main menu, navigate to Supplier Engagement app > Global vendors > Contacts/Users; Remove all vendor portal users/roles as needed.
- `75.30.030.100.250.300` Remove from approved vendor list — From the main menu, navigate to Procurement and sourcing > Setup > Approved vendor list; Remove vendor/category approvals as needed; Click Save.
- `75.30.030.100.250.400` Disable external catalog eligibility — From the main menu, navigate to Procurement and sourcing > Catalogs > External catalogs; Deactivate mapped external catalogs for the vendor as needed.
- `75.30.030.100.250.500` Verify no open documents — From the main menu, navigate to Procurement and sourcing > Purchase orders or Accounts payable > Invoices; Check and resolve open POs/invoices; Confirm no pending transactions.

#### Reinstate vendor relationship (75.30.030.100.400)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Accounts payable > Vendors > All vendors; Procurement and sourcing > Setup > Approved vendor list; Procurement and sourcing > Vendors > All vendors
- Menu item: &mi=Display:VendTableListPage
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/accounts-payable-overview; https://learn.microsoft.com/dynamics365/finance/accounts-payable/vendor-copy; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/import-letter-credit; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-compensation-customer-vendor-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/europe/eur-00015-registration-vendor-vat-id; https://learn.microsoft.com/dynamics365/finance/localizations/europe/set-up-vendor-iso20022-credit-transfers; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-details; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-experience; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-preparation; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-establishments-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-registration-numbers-setup-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00003-naf-codes-siret-numbers; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/latam-mex-diot-declaration-statement; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/mx-00008-vendor-registration-ids; https://learn.microsoft.com/dynamics365/finance/localizations/iceland/create-vendor-account-attach-invoice-declaration-category; https://learn.microsoft.com/dynamics365/finance/localizations/japan/settle-vendor-consolidated-invoices-settle-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/japan/setup-payment-fee-japan; https://learn.microsoft.com/dynamics365/finance/localizations/japan/vendor-master-po; https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/emea-gbr-cis-construction-industry-scheme; https://learn.microsoft.com/dynamics365/finance/localizations/usa/noam-usa-form-1099-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/accounts-payable-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/one-time-vendors-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/plan-one-time-vendors-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/procurement-sourcing-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/add-certification-type-vendor-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/inventory/consignment; https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/vendors-landed-cost-settings; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/supplier-requested-confirmed-dates; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/supply-chain-calendars-master-planning; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-agent-supplier-com-follow-up; https://learn.microsoft.com/dynamics365/supply-chain/procurement/set-up-vendor-accounts; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/approve-vendors-specific-procurement-categories; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/approve-vendors-specific-products; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-vendor-account; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-vendor-bank-account; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/trade-agreement-export-posted-lines

From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Release holds and restore collaboration/approvals as needed; Click Save.

Test cases:

- `75.30.030.100.400.100` Release vendor holds — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Vendor hold; Remove All/Ordering holds; Click Save.
- `75.30.030.100.400.200` Enable vendor collaboration — From the main menu, navigate to Accounts payable > Vendors > All vendors; Select the vendor; Set Collaboration activation to Active; Click Save.
- `75.30.030.100.400.300` Restore AVL/category approvals — From the main menu, navigate to Procurement and sourcing > Setup > Approved vendor list; Re-add vendor to the Approved vendor list as needed; Click Save.

#### Create and configure supplementary item - vendor group in Dynamics 365 Finance (75.30.030.100.820)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Supplementary items > Supplementary item - vendor groups
- Menu item: SuppItemGroup_Vend
- Functional area: Functional areas > Operations > Procurement > Procurement

Use the captured Supplementary item - vendor groups surface to create and configure supplementary item - vendor group in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `75.30.030.100.820.100` Create supplementary item - vendor group — Prerequisite: open the cached Supplementary item - vendor groups page and perform one profile-supported objective: Create supplementary item - vendor group. Do not infer continuation beyond captured controls.
- `75.30.030.100.820.200` View supplementary item - vendor group — Prerequisite: open the cached Supplementary item - vendor groups page and perform one profile-supported objective: View supplementary item - vendor group. Do not infer continuation beyond captured controls.
- `75.30.030.100.820.300` Supplementary purchase items — Prerequisite: open the cached Supplementary item - vendor groups page and perform one profile-supported objective: Supplementary purchase items. Do not infer continuation beyond captured controls.
- `75.30.030.100.820.400` Delete supplementary item - vendor group — Prerequisite: open the cached Supplementary item - vendor groups page and perform one profile-supported objective: Delete supplementary item - vendor group. Do not infer continuation beyond captured controls.

### End vendor relationship in Dynamics 365 Business Central (75.30.030.101)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

End vendor relationship in Dynamics 365 Business Central. This scenario describes how to end vendor relationship in Dynamics 365 Business Central using Business Central.

### Manage collaboration channels in Dynamics 365 Supply Chain Management (75.30.030.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Accounts payable
- Products: Supply Chain Management
- Menu path: Accounts payable > Vendors > All vendors; Procurement and sourcing > Purchase orders; Supplier Engagement app > Global vendors > Contacts/Users > Invite; Supplier Engagement app > Global vendors > Contacts/Users > Roles; Vendor collaboration > Purchase orders for review
- Menu item: &mi=Display:VendTableListPage
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/accounts-payable-overview; https://learn.microsoft.com/dynamics365/finance/accounts-payable/vendor-copy; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/import-letter-credit; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-compensation-customer-vendor-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/europe/eur-00015-registration-vendor-vat-id; https://learn.microsoft.com/dynamics365/finance/localizations/europe/set-up-vendor-iso20022-credit-transfers; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-details; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-experience; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-preparation; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-establishments-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-registration-numbers-setup-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00003-naf-codes-siret-numbers; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/latam-mex-diot-declaration-statement; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/mx-00008-vendor-registration-ids; https://learn.microsoft.com/dynamics365/finance/localizations/iceland/create-vendor-account-attach-invoice-declaration-category; https://learn.microsoft.com/dynamics365/finance/localizations/japan/settle-vendor-consolidated-invoices-settle-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/japan/setup-payment-fee-japan; https://learn.microsoft.com/dynamics365/finance/localizations/japan/vendor-master-po; https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/emea-gbr-cis-construction-industry-scheme; https://learn.microsoft.com/dynamics365/finance/localizations/usa/noam-usa-form-1099-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/accounts-payable-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/one-time-vendors-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/plan-one-time-vendors-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/procurement-sourcing-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/add-certification-type-vendor-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/inventory/consignment; https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/vendors-landed-cost-settings; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/supplier-requested-confirmed-dates; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/supply-chain-calendars-master-planning; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-agent-supplier-com-follow-up; https://learn.microsoft.com/dynamics365/supply-chain/procurement/set-up-vendor-accounts; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/approve-vendors-specific-procurement-categories; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/approve-vendors-specific-products; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-vendor-account; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-vendor-bank-account; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/trade-agreement-export-posted-lines

Manage collaboration channels In Dynamics 365 Supply Chain Management, "managing collaboration channels" primarily refers to the process of setting up and controlling how you communicate and share information with external vendors, particularly through the "Vendor Collaboration" module, allowing them to access relevant details like purchase orders, updates, and confirmations directly within the system, facilitating smoother collaboration throughout the supply chain. This often includes features within the vendor portal to send messages, notifications, and updates directly to vendors, often integrated with email functionality.

#### Configure vendor collaboration settings (75.30.030.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Accounts payable
- Products: Supply Chain Management
- Menu path: Accounts payable > Vendors > All vendors
- Menu item: &mi=Display:VendTableListPage
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors; https://learn.microsoft.com/dynamics365/finance/accounts-payable/accounts-payable-overview; https://learn.microsoft.com/dynamics365/finance/accounts-payable/vendor-copy; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/import-letter-credit; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-compensation-customer-vendor-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/europe/eur-00015-registration-vendor-vat-id; https://learn.microsoft.com/dynamics365/finance/localizations/europe/set-up-vendor-iso20022-credit-transfers; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-details; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-experience; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-preparation; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-establishments-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-registration-numbers-setup-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00003-naf-codes-siret-numbers; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/latam-mex-diot-declaration-statement; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/mx-00008-vendor-registration-ids; https://learn.microsoft.com/dynamics365/finance/localizations/iceland/create-vendor-account-attach-invoice-declaration-category; https://learn.microsoft.com/dynamics365/finance/localizations/japan/settle-vendor-consolidated-invoices-settle-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/japan/setup-payment-fee-japan; https://learn.microsoft.com/dynamics365/finance/localizations/japan/vendor-master-po; https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/emea-gbr-cis-construction-industry-scheme; https://learn.microsoft.com/dynamics365/finance/localizations/usa/noam-usa-form-1099-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/accounts-payable-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/one-time-vendors-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/plan-one-time-vendors-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/procurement-sourcing-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/add-certification-type-vendor-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/inventory/consignment; https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/vendors-landed-cost-settings; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/supplier-requested-confirmed-dates; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/supply-chain-calendars-master-planning; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-agent-supplier-com-follow-up; https://learn.microsoft.com/dynamics365/supply-chain/procurement/set-up-vendor-accounts; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/approve-vendors-specific-procurement-categories; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/approve-vendors-specific-products; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-vendor-account; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-vendor-bank-account; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/trade-agreement-export-posted-lines

From the main menu, navigate to Accounts payable > Vendors > All vendors; Enable/disable collaboration per vendor and set PO autoâ€‘confirm as needed; Click Save.

Test cases:

- `75.30.030.200.100.100` Enable collaboration (not autoâ€‘confirmed) — From the main menu, navigate to Accounts payable > Vendors > All vendors; Set activation to Active (PO not autoâ€‘confirmed); Click Save.
- `75.30.030.200.100.200` Enable collaboration (autoâ€‘confirmed) — From the main menu, navigate to Accounts payable > Vendors > All vendors; Set activation to Active (PO autoâ€‘confirmed on accept); Click Save.
- `75.30.030.200.100.300` Disable collaboration — From the main menu, navigate to Accounts payable > Vendors > All vendors; Turn off collaboration for the vendor; Click Save.

#### Manage portal users and roles (75.30.030.200.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Supplier Engagement app
- Products: Supply Chain Management
- Menu path: Supplier Engagement app > Global vendors > Contacts/Users > Invite; Supplier Engagement app > Global vendors > Contacts/Users > Roles
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

From the main menu, navigate to Supplier Engagement app > Global vendors > Contacts/Users; Invite, assign roles to, and deactivate vendor users as needed.

Test cases:

- `75.30.030.200.200.100` Invite vendor user — From the main menu, navigate to Supplier Engagement app > Global vendors > Contacts/Users > Invite; Create a user and send invitation email.
- `75.30.030.200.200.200` Assign portal role — From the main menu, navigate to Supplier Engagement app > Global vendors > Contacts/Users > Roles; Grant appropriate portal access role(s) to the user.
- `75.30.030.200.200.300` Deactivate portal user — From the main menu, navigate to Supplier Engagement app > Global vendors > Contacts/Users > Roles; Remove access for a user as needed.

#### Configure price/amount visibility on POs (75.30.030.200.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Accounts payable
- Products: Supply Chain Management
- Menu path: Accounts payable > Vendors > All vendors
- Menu item: &mi=Display:VendTableListPage
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors; https://learn.microsoft.com/dynamics365/finance/accounts-payable/accounts-payable-overview; https://learn.microsoft.com/dynamics365/finance/accounts-payable/vendor-copy; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/import-letter-credit; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-compensation-customer-vendor-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/europe/eur-00015-registration-vendor-vat-id; https://learn.microsoft.com/dynamics365/finance/localizations/europe/set-up-vendor-iso20022-credit-transfers; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-details; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-experience; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-preparation; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-establishments-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-registration-numbers-setup-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00003-naf-codes-siret-numbers; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/latam-mex-diot-declaration-statement; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/mx-00008-vendor-registration-ids; https://learn.microsoft.com/dynamics365/finance/localizations/iceland/create-vendor-account-attach-invoice-declaration-category; https://learn.microsoft.com/dynamics365/finance/localizations/japan/settle-vendor-consolidated-invoices-settle-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/japan/setup-payment-fee-japan; https://learn.microsoft.com/dynamics365/finance/localizations/japan/vendor-master-po; https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/emea-gbr-cis-construction-industry-scheme; https://learn.microsoft.com/dynamics365/finance/localizations/usa/noam-usa-form-1099-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/accounts-payable-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/one-time-vendors-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/plan-one-time-vendors-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/procurement-sourcing-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/add-certification-type-vendor-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/inventory/consignment; https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/vendors-landed-cost-settings; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/supplier-requested-confirmed-dates; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/supply-chain-calendars-master-planning; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-agent-supplier-com-follow-up; https://learn.microsoft.com/dynamics365/supply-chain/procurement/set-up-vendor-accounts; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/approve-vendors-specific-procurement-categories; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/approve-vendors-specific-products; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-vendor-account; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-vendor-bank-account; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/trade-agreement-export-posted-lines

From the main menu, navigate to Accounts payable > Vendors > All vendors; Control whether PO prices/amounts show to the vendor; Click Save.

Test cases:

- `75.30.030.200.300.100` Show prices and amounts to vendor — From the main menu, navigate to Accounts payable > Vendors > All vendors; Turn on price/amount visibility for the vendor; Click Save.
- `75.30.030.200.300.200` Hide prices and amounts from vendor — From the main menu, navigate to Accounts payable > Vendors > All vendors; Turn off price/amount visibility for the vendor; Click Save.

#### Review vendor collaboration user setup in Dynamics 365 Finance and Operations (75.30.030.200.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Vendors > Supplier Engagement > Portal users
- Menu item: VRMPortalUser
- Functional area: Functional areas > Operations > Procurement > Procurement

Use the cached Vendor collaboration users surface to review vendor collaboration user setup in Dynamics 365 Finance and Operations. Stay within profile-confirmed controls and stop at uncaptured dialog boundaries.

Test cases:

- `75.30.030.200.310.100` View vendor collaboration user — ## Scoped supplied inputs  | Input | Type | Exact source binding / scope | | --- | --- | --- | | `@company` | string | Explicit legal entity/access context; never default to a captured sample or change shared setup scope. | | `@id` | string: exact supplied UI value | **ID** (rendered label; not metadata property `UserId` as a selector). Required when named in the approved operation; omission leaves the existing value unchanged. Source marks this input mandatory. | | `@email` | string: exact supplied UI value | **Email** (rendered label; not metadata property `networkAlias` as a selector). Required when named in the approved operation; omission leaves the existing value unchanged. | | `@actionParameters` | string: exact supplied UI value | **Action parameters** (rendered label; not metadata property `ActionParameters` as a selector). Required when named in the approved operation; omission leaves the existing value unchanged. | | `@entraidguid` | GUID string | **EntraIdGuid** (rendered label; not metadata property `EntraIdGuid` as a selector). Required when named in the approved operation; omission leaves the existing value unchanged. | | `@provider` | string: exact supplied UI value | **Provider** (rendered label; not metadata property `networkDomain` as a selector). Required when named in the approved operation; omission leaves the existing value unchanged. | | `@language` | string: exact supplied UI value | **Language** (rendered label; not metadata property `LanguageId` as a selector). Required when named in the approved operation; omission leaves the existing value unchanged. Source marks this input mandatory. | | `@actionName` | string: exact supplied UI value | **Action name** (rendered label; not metadata property `ActionName` as a selector). Required when named in the approved operation; omission leaves the existing value unchanged. | | `@enabled` | string: supplied rendered option of Boolean | **Enabled** (rendered label; not metadata property `Enabled` as a selector). Required when named in the approved operation; omission leaves the existing value unchanged. | | `@expectedValues` | object of field-label-to-supplied-value pairs | Compare only source-visible labels in this operation. Unknown labels are rejected rather than invented. |  ### View vendor collaboration user  Menu path: `Procurement and sourcing > Vendors > Supplier Engagement > Portal users` Menu item: `VRMPortalUser`  Expected result: The exact requested context is reviewed and supplied expected values are compared with displayed values without changing business data.  - 1. Open `VRMPortalUser` (Display) using `Procurement and sourcing > Vendors > Supplier Engagement > Portal users` in the explicitly supplied `@company` context. Confirm the page caption `Vendor collaboration users` and requested scope before continuing. - 2. Review only the source-visible page/tab in the requested scope; do not invent a record grid or selector. - 3. Match the supplied `@userID` (string), `@email` (string), `@vendorAccount` (string) against the source-visible identity/vendor columns where present, require a unique match, and compare the rendered Name, Alias, Vendor account and Vendor name with `@expectedValues`. UserId/networkAlias metadata is not authority for an invented UI selector, provisioning action or permission grant.

#### Validate PO collaboration flow (75.30.030.200.375)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase orders; Vendor collaboration > Purchase orders for review
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

From the main menu, navigate to Procurement and sourcing > Purchase orders; Verify send/accept/change behaviors in the portal as needed.

Test cases:

- `75.30.030.200.375.100` Send PO for confirmation — From the main menu, navigate to Procurement and sourcing > Purchase orders; Send an Approved PO; Confirm vendor sees it in External review.
- `75.30.030.200.375.200` Process vendor acceptance with changes — From the main menu, navigate to Vendor collaboration > Purchase orders for review; Validate change proposals and versioning as needed.

### Manage electronic ordering channels in Dynamics 365 Supply Chain Management (75.30.030.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Catalogs > External catalogs
- Menu item: &mi=Display:CatExternalCatalog
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Manage electronic ordering channels "Managing electronic ordering channels" refers to the capability to receive and process customer orders electronically through various digital platforms like online stores, marketplaces, mobile apps, or EDI (Electronic Data Interchange). This allows for automated order intake and fulfillment across multiple channels, possibly managed through the "Intelligent Order Management" feature.

#### Configure external catalog connection (75.30.030.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Catalogs > External catalogs
- Menu item: &mi=Display:CatExternalCatalog
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/set-up-external-catalog-for-punchout

From the main menu, navigate to Procurement and sourcing > Catalogs > External catalogs; Set up punchout (cXML/OCI) endpoints and credentials as needed; Click Save.

Test cases:

- `75.30.030.300.100.100` Create external catalog — From the main menu, navigate to Procurement and sourcing > Catalogs > External catalogs; Click New to create a new external catalog; Enter details and click Save.
- `75.30.030.300.100.200` Map procurement categories — From the main menu, navigate to Procurement and sourcing > Catalogs > External catalogs; Map categories between catalog and internal hierarchy as needed; Click Save.
- `75.30.030.300.100.300` Configure setup request message — From the main menu, navigate to Procurement and sourcing > Catalogs > External catalogs; Edit/validate cXML setup message as needed; Click Save.

#### Activate external catalog (75.30.030.300.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Catalogs > External catalogs
- Menu item: &mi=Display:CatExternalCatalog
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/set-up-external-catalog-for-punchout

From the main menu, navigate to Procurement and sourcing > Catalogs > External catalogs; Select the external catalog; Click Activate to make the catalog available for requisitioning; Click Save.

Test cases:

- `75.30.030.300.200.100` Validate punchout session — From the main menu, navigate to Procurement and sourcing > Catalogs > External catalogs; Select the external catalog; Launch punchout; Add items and return to requisition; Validate items return to requisition with correct pricing.

#### Maintain catalog mappings and access (75.30.030.300.250)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Catalogs > External catalogs
- Menu item: &mi=Display:CatExternalCatalog
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/set-up-external-catalog-for-punchout

From the main menu, navigate to Procurement and sourcing > Catalogs > External catalogs; Adjust mappings, allowed categories, and buyer access as needed; Click Save.

Test cases:

- `75.30.030.300.250.100` Update external catalog mapping — From the main menu, navigate to Procurement and sourcing > Catalogs > External catalogs; Modify category mappings and reâ€‘validate; Click Save.
- `75.30.030.300.250.200` Deactivate external catalog — From the main menu, navigate to Procurement and sourcing > Catalogs > External catalogs; Disable catalog availability; Click Save.

### Manage electronic ordering channels in Dynamics 365 Business Central (75.30.030.301)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

ACH setup?. Manage electronic ordering channels in Dynamics 365 Business Central. This scenario describes how to manage electronic ordering channels in Dynamics 365 Business Central using Business Central.

### Pause vendor relationship in Dynamics 365 Supply Chain Management (75.30.030.400)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.30.030.600
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Pause vendor relationship

In Dynamics 365 Supply Chain Management, "pausing a vendor relationship" means putting a temporary hold on all business activities with a specific vendor, preventing new purchase orders from being placed with them while still maintaining the vendor record in the system. This could be done due to quality issues, contract negotiations, or other reasons requiring a temporary suspension of order.

Potential courses of action may include the use of vendor holds.

### Pause vendor relationship in Dynamics 365 Business Central (75.30.030.401)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Can be blocked temporarily if no business is conducted with this vendor

### Remove vendor contacts in Dynamics 365 Supply Chain Management (75.30.030.500)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.30.030.600
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Remove vendor contacts.

Refers to the procedure for removing vendor contacts when personnel changes at a supplier.

### Remove vendor contacts in Dynamics 365 Business Central (75.30.030.501)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Update or remove contacts associated with that vendor card

### Update vendor details in Dynamics 365 Supply Chain Management (75.30.030.600)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Accounts payable
- Products: Supply Chain Management
- Menu path: Accounts payable > Vendors > All vendors; Procurement and sourcing > Setup > Approved vendor list; Procurement and sourcing > Vendors > All vendors; Supplier Engagement app > Global vendors > Certificates
- Menu item: $mi=VendTableListPage
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Edit / Update vendor record details. Vendor record maintenance.

#### Maintain vendor addresses and contacts (75.30.030.600.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Vendors > All vendors
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Manage addresses and contacts as needed; Click Save.

Test cases:

- `75.30.030.600.100.100` Add vendor address — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Addresses and Add; Enter address details and click Save.
- `75.30.030.600.100.200` Update vendor address — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Addresses; Select the address to update; Click Edit, update details, and click Save.
- `75.30.030.600.100.300` Remove vendor contact — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Contact information; Select the contact to remove; Click Delete and confirm.

#### Maintain vendor tax registration (75.30.030.600.200)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Vendors > All vendors
- Alt. sequence: 75.30.030.600
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Manage tax registration numbers as needed; Click Save.

Test cases:

- `75.30.030.600.200.100` Add tax registration number — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Tax information and Add; Enter registration number and click Save.
- `75.30.030.600.200.200` Update tax registration — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Tax information; Select the registration to update; Click Edit, update details, and click Save.

#### Maintain vendor bank accounts (75.30.030.600.275)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Vendors > All vendors
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Manage bank accounts as needed; Click Save.

Test cases:

- `75.30.030.600.275.100` Add vendor bank account — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Bank accounts and Add; Enter bank account details and click Save.
- `75.30.030.600.275.200` Update vendor bank account — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Bank accounts; Select the account to update; Click Edit, update details, and click Save.

#### Maintain defaults and classifications (75.30.030.600.350)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Vendors > All vendors
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Update payment terms, method of payment, vendor group, and classifications as needed; Click Save.

Test cases:

- `75.30.030.600.350.100` Update payment terms — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Payment defaults; Change terms and validate on new POs; Click Save.
- `75.30.030.600.350.200` Change method of payment — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Payment defaults; Update default method of payment; Click Save.

#### Maintain category approvals (AVL) (75.30.030.600.425)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Approved vendor list
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/approve-vendors-specific-products

From the main menu, navigate to Procurement and sourcing > Setup > Approved vendor list; Add or remove vendor approvals at item/category level as needed; Click Save.

Test cases:

- `75.30.030.600.425.100` Add approved vendor entry — From the main menu, navigate to Procurement and sourcing > Setup > Approved vendor list; Approve vendor for an item/category; Click New; Enter details and click Save.
- `75.30.030.600.425.200` Remove approved vendor entry — From the main menu, navigate to Procurement and sourcing > Setup > Approved vendor list; Select the entry to remove; Click Delete and confirm.

#### Maintain vendor certifications (portal) (75.30.030.600.500)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Supplier Engagement app
- Products: Supply Chain Management
- Menu path: Supplier Engagement app > Global vendors > Certificates
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

From the main menu, navigate to Supplier Engagement app > Global vendors > Certificates; Track certifications and expirations managed by suppliers; Click Save.

Test cases:

- `75.30.030.600.500.100` Update certification record — From the main menu, navigate to Supplier Engagement app > Global vendors > Certificates; Add/edit certification and expiry; Click Save.

#### Manage vendors´ LATAM tax and legal attributes (75.30.030.600.600)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Accounts payable
- Products: Supply Chain Management
- Menu path: Accounts payable > Vendors > All vendors
- Menu item: $mi=VendTableListPage
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-tax-legal-attributes

Managing vendor tax and legal attributes in LATAM is essential to ensure compliance with local fiscal legislation. These attributes enable you to capture and maintain country-specific regulatory information, including tax identifications at different levels, permitted transactional fiscal documents, taxpayer classifications, and additional configurable concepts that can be manually defined to meet local legal requirements.

Test cases:

- `75.30.030.600.600.100` Add a vendor´s LATAM tax and legal attributes — Managing vendor tax and legal attributes in LATAM is essential to ensure compliance with local fiscal legislation. These attributes enable you to capture and maintain country-specific regulatory information, including tax identifications at different levels, permitted transactional fiscal documents, taxpayer classifications, and additional configurable concepts that can be manually defined to meet local legal requirements.
- `75.30.030.600.600.200` Edit a vendor´s LATAM tax and legal attributes — Managing vendor tax and legal attributes in LATAM is essential to ensure compliance with local fiscal legislation. These attributes enable you to capture and maintain country-specific regulatory information, including tax identifications at different levels, permitted transactional fiscal documents, taxpayer classifications, and additional configurable concepts that can be manually defined to meet local legal requirements.

### Update vendor details in Dynamics 365 Business Central (75.30.030.601)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Update through thr vendor card. Update vendor details in Dynamics 365 Business Central. This scenario describes how to update vendor details in Dynamics 365 Business Central using Business Central.

## Evaluate supplier performance (75.30.040.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.2.2 Select suppliers and develop/maintain contracts
- Functional area: Business process catalog > Source to pay

Evaluates supplier performance across strategic and operational dimensions using defined KPIs, stakeholder feedback, and transactional data. Covers quality, delivery, pricing, compliance, and service metrics. Supports continuous improvement, risk mitigation, and sourcing decisions.

Scope & Outcomes Monitors supplier effectiveness post-onboarding through structured reviews and analytics. Identifies trends, anomalies, and non-conformances. Outcomes include performance dashboards, supplier scorecards, risk flags, and improvement plans.

Performance Evaluation Model

- Delivery Metrics

- % In Full, On Time (IFOT)
- Delivery lead time variance
- Missed delivery windows
- Quality Metrics

- Failed quality inspections
- Non-conformance reports
- Warranty claims / service issues
- Pricing & Commercial Trends

- Price variance analysis
- Unexpected cost increases
- Contract compliance
- Forecast vs Actuals

- Order forecast accuracy
- Volume adherence
- Stakeholder Feedback

- Internal surveys (procurement, operations)
- External surveys (supplier self-assessment)
- Risk & Compliance

- Recall incidents
- Sanctions / KYC status changes
- Insurance / ESG / cybersecurity posture
- Service & Support

- Responsiveness
- Dispute resolution rate
- Claim history

Data Sources

- ERP receiving and quality modules
- Supplier collaboration portal (self-assessments, service logs)
- CLM systems (contract compliance)
- Manual entry (non-conformance reports, survey results)
- Controlled imports (CSV, cXML, API from performance systems)

Operating Model

- Portal-driven performance updates and surveys
- ERP-based transactional data capture
- Hybrid model for manual and automated inputs

High-Level Process

- 1. Define KPIs & Thresholds

- Set performance metrics by category, region, business unit
- 2. Configure Data Capture

- Enable ERP modules, portal forms, survey templates
- 3. Collect Performance Data

- Intake from transactions, surveys, supplier inputs
- 4. Analyze & Score

- Compute KPIs, identify anomalies, flag risks
- 5. Review & Validate

- Procurement reviews scorecards, confirms issues
- 6. Publish Dashboards

- Share performance insights with sourcing teams
- 7. Trigger Actions

- Initiate improvement plans, pause sourcing, escalate issues
- 8. Monitor & Refresh

- Schedule reviews, notify suppliers, update metrics

Roles & Responsibilities

- Procurement manager: owns KPI definitions, reviews performance, triggers actions
- Supplier onboarding / operations: manages portal inputs, validates data
- Risk / compliance: monitors sanctions, KYC, ESG, cybersecurity
- Diversity & inclusion: tracks diversity performance metrics
- Finance / AP: validates pricing, payment terms, cost anomalies
- Business stakeholders: provide feedback on supplier fit and service

Dynamics 365 Support

- Vendor information management: stores performance attributes
- Supplier collaboration portal: collects surveys, service logs
- Workflow automation: routes reviews, flags issues
- Purchasing policies: enforce sourcing restrictions based on performance
- Analytics (Power BI / Microsoft Fabric): visualize KPIs, trends, risk indicators

Deliverables

- Supplier scorecards
- Performance dashboards
- Non-conformance logs
- Survey results
- Recall reports
- Improvement plans
- Risk flags and escalation records

### Configure supplier performance model and KPIs in Dynamics 365 Supply Chain Management (75.30.040.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: General ledger > Dimensions; Organization administration > Calendars; Procurement and sourcing > Setup > Policies; Procurement and sourcing > Setup > Vendors > Vendor evaluation criteria; Procurement and sourcing > Setup > Vendors > Vendor evaluation criterion groups; Product information management > Released products; Reporting parameters or workspace filters
- Menu item: &mi=Display:VendReviewCriterion; &mi=Display:VendReviewCriterionGroup
- Functional area: Functional areas > Operations > Item management > Product information management

#### Configure KPI scope and periods (75.30.040.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Supply Chain Management
- Menu path: Organization administration > Calendars; Reporting parameters or workspace filters
- Functional area: Functional areas > Operations > Item management > Product information management

From the main menu, navigate to Organization administration > Calendars or Master planning > Setup > Periods; Define analysis periods and calendars used for supplier KPIs; Click Save.

Test cases:

- `75.30.040.100.100.100` Set KPI periods — From the main menu, navigate to Organization administration > Calendars; Select fiscal or custom periods for KPI reporting; Click Save.
- `75.30.040.100.100.200` Set analysis date ranges — From the main menu, navigate to Reporting parameters or workspace filters; Configure start and end dates used in performance analysis; Click Save.

#### Configure dimensions for analysis (75.30.040.100.175)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Supply Chain Management
- Menu path: General ledger > Dimensions; Product information management > Released products
- Functional area: Functional areas > Operations > Item management > Product information management

From the main menu, navigate to General ledger > Dimensions or Product information management > Product dimensions; Choose financial and product dimensions for slicing supplier KPIs; Click Save.

Test cases:

- `75.30.040.100.175.100` Select financial dimensions — From the main menu, navigate to General ledger > Dimensions; Enable and order financial dimensions for reporting; Click Save.
- `75.30.040.100.175.200` Select product dimensions — From the main menu, navigate to Product information management > Released products; Enable item, variant, site, and warehouse for analysis; Click Save.

#### Configure data foundations for receipts (75.30.040.100.250)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Policies
- Functional area: Functional areas > Operations > Item management > Product information management

From the main menu, navigate to Procurement and sourcing > Setup > Policies; Ensure receipt and confirmation policies capture data for on time and in full measures; Click Save.

Test cases:

- `75.30.040.100.250.100` Set receipt posting policy — From the main menu, navigate to Procurement and sourcing > Setup > Policies; Confirm product receipt is posted with dates and quantities required for KPIs; Click Save.

#### Configure evaluation criteria and groups (75.30.040.100.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Vendors > Vendor evaluation criteria; Procurement and sourcing > Setup > Vendors > Vendor evaluation criterion groups
- Menu item: &mi=Display:VendReviewCriterion; &mi=Display:VendReviewCriterionGroup
- Functional area: Functional areas > Operations > Item management > Product information management

From the main menu, navigate to Procurement and sourcing > Setup > Vendors > Vendor evaluation criteria; Define optional qualitative criteria to augment KPI scoring; Click Save.

Test cases:

- `75.30.040.100.300.100` Create evaluation criterion — From the main menu, navigate to Procurement and sourcing > Setup > Vendors > Vendor evaluation criteria; Click New to create a criterion; Define scoring scale and click Save.
- `75.30.040.100.300.200` Create evaluation group — From the main menu, navigate to Procurement and sourcing > Setup > Vendors > Vendor evaluation criterion groups; Click New to create a group; Add criteria and click Save.

#### Create and configure financial period close workspace in Dynamics 365 Supply Chain Management (75.30.040.100.310)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: General ledger
- Products: Supply Chain Management
- Menu path: General ledger > Period close > Financial period close workspace
- Menu item: &mi=Display:LedgerPeriodCloseProjectWorkspaceFromMenu
- Functional area: Functional areas > Operations > Item management > Product information management

The Financial period close workspace provides a coordinated view of closing tasks, due dates, dependencies, owners, and completion status across companies and accounting areas. It is used when an organization needs a repeatable close process with clear accountability and visibility into overdue, blocked, and remaining work.

Before using the workspace, configure resources, task areas, working-day calendars, close templates, and closing schedules. Decide which tasks apply to each company, who owns them, their relative due dates and times, task links, and dependencies. Different templates can support month-end, quarter-end, or year-end processes, but each closing schedule uses one template.

The configured schedule generates the tasks monitored in the workspace and retains completion history for reporting and audit analysis. Validate a representative schedule by confirming task generation, company assignments, due dates, dependency blocking, links, and user visibility. Review templates and calendars when responsibilities, legal entities, close procedures, or holidays change; closing a schedule removes it from the active workspace and prevents further task edits.

Test cases:

- `75.30.040.100.310.100` View financial period close workspace — Perform the profile-confirmed objective 'View financial period close workspace' on the captured Financial period close surface and stop at any uncaptured boundary.
- `75.30.040.100.310.200` Past due tasks — Perform the profile-confirmed objective 'Past due tasks' on the captured Financial period close surface and stop at any uncaptured boundary.
- `75.30.040.100.310.300` Today's remaining tasks — Perform the profile-confirmed objective 'Today's remaining tasks' on the captured Financial period close surface and stop at any uncaptured boundary.
- `75.30.040.100.310.400` Today's blocked tasks — Perform the profile-confirmed objective 'Today's blocked tasks' on the captured Financial period close surface and stop at any uncaptured boundary.
- `75.30.040.100.310.500` All remaining tasks — Perform the profile-confirmed objective 'All remaining tasks' on the captured Financial period close surface and stop at any uncaptured boundary.
- `75.30.040.100.310.600` All financial period close tasks — Perform the profile-confirmed objective 'All financial period close tasks' on the captured Financial period close surface and stop at any uncaptured boundary.

### Review failed quality orders on PO's in Dynamics 365 Supply Chain Management (75.30.040.150)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.40.050.100
- Functional area: Functional areas > Operations > Production > Manufacturing quality

Review failed quality orders on PO's. Review failed quality orders on PO's in Dynamics 365 Supply Chain Management. This scenario describes how to review failed quality orders on PO's in Dynamics 365 Supply Chain Management using Supply Chain Management.

### Review flexible sampling activity and trends on vendors in Dynamics 365 Supply Chain Management (75.30.040.170)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Production > Manufacturing quality

Review flexible sampling activity and trends on vendors in Dynamics 365 Supply Chain Management. This scenario describes how to review flexible sampling activity and trends on vendors in Dynamics 365 Supply Chain Management using Supply Chain Management.

### Analyze vendor pricing and variance trends in Dynamics 365 Supply Chain Management (75.30.040.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Analytics > Price variance by category; Procurement and sourcing > Analytics > Price variance by vendor; Procurement and sourcing > Inquiries > Price variance
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

Identify trends and anomalies in vendor pricing by comparing categories

#### Analyze price variance by category (75.30.040.200.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Analytics > Price variance by category
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

From the main menu, navigate to Procurement and sourcing > Analytics > Price variance by category; Review price trends and purchase price variance grouped by procurement category.

Test cases:

- `75.30.040.200.100.100` Analyze price variance by category — From the main menu, navigate to Procurement and sourcing > Analytics > Price variance by category; Filter by category and period and view variance metrics.
- `75.30.040.200.100.200` Drill to category transactions — From the main menu, navigate to Procurement and sourcing > Analytics > Price variance by category; Navigate from variance to receipt and invoice lines as needed.

#### Analyze price variance by vendor (75.30.040.200.175)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Analytics > Price variance by vendor
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

From the main menu, navigate to Procurement and sourcing > Analytics > Price variance by vendor; Review price trends and variance grouped by vendor.

Test cases:

- `75.30.040.200.175.100` Analyze price variance by vendor — From the main menu, navigate to Procurement and sourcing > Analytics > Price variance by vendor; Filter by vendor and assess trend lines and exceptions.
- `75.30.040.200.175.200` Export pricing analysis — From the main menu, navigate to Procurement and sourcing > Analytics > Price variance by vendor; Export the analysis to Excel or PDF for review.

#### Flag pricing anomalies and actions (75.30.040.200.250)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Inquiries > Price variance
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

From the main menu, navigate to Procurement and sourcing > Inquiries > Price variance; Record anomalies and assign actions for sourcing or supplier negotiation.

Test cases:

- `75.30.040.200.250.100` Log corrective action — From the main menu, navigate to Procurement and sourcing > Inquiries > Price variance; Create an action item for a pricing anomaly and assign due dates.

### Identify trends and anomalies in vendor pricing by comparing vendors in Dynamics 365 Supply Chain Management (75.30.040.250)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.40.010.100
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

Identify trends and anomalies in vendor pricing by comparing vendors

### Evaluate and review supplier recalls in Dynamics 365 Supply Chain Management (75.30.040.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Inventory management > Inquiries > Batch tracking; Inventory management > Periodic tasks > Inventory blocking; Inventory management > Quality management > Recalls; Procurement and sourcing > Purchase orders > Returns
- Functional area: Functional areas > Operations > Procurement > Procurement

Evaluate and review supplier recalls. Evaluate and review supplier recalls in Dynamics 365 Supply Chain Management. This scenario describes how to evaluate and review supplier recalls in Dynamics 365 Supply Chain Management using Supply Chain Management.

#### Register supplier recall (75.30.040.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Quality management > Recalls
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Inventory management > Quality management > Recalls; Create a recall record and attach supplier notice and scope; Click Save.

Test cases:

- `75.30.040.300.100.100` Create recall record — From the main menu, navigate to Inventory management > Quality management > Recalls; Click New to create a recall record; Enter details and click Save.

#### Assess recall impact (75.30.040.300.150)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Inquiries > Batch tracking
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Inventory management > Inquiries > Transactions and batch tracking; Identify affected items, batches, locations, and customers.

Test cases:

- `75.30.040.300.150.100` Identify affected batches — From the main menu, navigate to Inventory management > Inquiries > Batch tracking; Use batch tracking to list affected batch and serial numbers.

#### Execute recall actions (75.30.040.300.200)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Inventory blocking; Procurement and sourcing > Purchase orders > Returns
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/production-control/tracked-components

From the main menu, navigate to Inventory management > Quality management > Recalls; Place blocks or holds, initiate returns or replacements, and notify stakeholders as needed.

Test cases:

- `75.30.040.300.200.100` Block inventory — From the main menu, navigate to Inventory management > Periodic tasks > Inventory blocking; Create inventory blocking for affected items and sites.
- `75.30.040.300.200.200` Create vendor return — From the main menu, navigate to Procurement and sourcing > Purchase orders > Returns; Create return order to supplier and reference recall.

#### Close and archive recall (75.30.040.300.275)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/production-control/tracked-components

From the main menu, navigate to Inventory management > Quality management > Recalls; Confirm all actions completed and archive records for audit.

### Analyze forecasted supply risk and supplier capacity in Dynamics 365 Supply Chain Management (75.30.040.350)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Workspaces > Supply risk assessment
- Functional area: Functional areas > Operations > Procurement > Procurement

Review of forecasted supply and vendor capacity

#### Review planned supply risk (75.30.040.350.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Workspaces > Supply risk assessment
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/supply-risk-assessment-overview

From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Open risk analysis and choose master plan to scope planned orders.

Test cases:

- `75.30.040.350.100.100` Select master plan filter — From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Select the plan to avoid double counting across plans.
- `75.30.040.350.100.200` Identify top risk products — From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Review top items by risk amount or quantity and drill to details.

#### Analyze supplier capacity constraints (75.30.040.350.175)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Workspaces > Supply risk assessment
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/supply-risk-assessment-overview

From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Review planned demand versus supplier capacity and lead times.

Test cases:

- `75.30.040.350.175.100` Analyze capacity by vendor — From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Filter by vendor to evaluate capacity shortfalls and lead time impacts.
- `75.30.040.350.175.200` Export risk analysis — From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Export risk and capacity views for review.

#### Record mitigation plans (75.30.040.350.250)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/supply-risk-assessment-overview

From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Log actions for at-risk items and assign owners and due dates.

### Review of forecasted supply and vendor capacity in Dynamics 365 Business Central (75.30.040.351)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

Analyze reports and data within BC. Review of forecasted supply and vendor capacity in Dynamics 365 Business Central. This scenario describes how to review of forecasted supply and vendor capacity in Dynamics 365 Business Central using Business Central.

### Analyze historical supplier performance (OT/IF/OTIF) in Dynamics 365 Supply Chain Management (75.30.040.400)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Workspaces > Supply risk assessment > Performance
- Functional area: Functional areas > Operations > Procurement > Procurement

Review percentage of in full shipments (fill rates for first shipment received.)

#### Review performance metrics (75.30.040.400.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Workspaces > Supply risk assessment > Performance
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment > Performance; Open the performance view and select period, vendor, and category filters.

Test cases:

- `75.30.040.400.100.100` Analyze on time performance — From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment > Performance; Review the on time metric and drill to receipts with late days.
- `75.30.040.400.100.200` Analyze in full performance — From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment > Performance; Review the in full metric and analyze quantity variance drivers.
- `75.30.040.400.100.300` Analyze combined delivery performance — From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment > Performance; Review combined delivery performance using the standard OTIF measure.
- `75.30.040.400.100.400` Compare vendors — From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment > Performance; Compare vendor metrics side by side and rank performance.
- `75.30.040.400.100.500` Export performance scorecard — From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment > Performance; Export scorecards to Excel or PDF and share with stakeholders.

### Review percentage of on time deliveries in Dynamics 365 Supply Chain Management (75.30.040.450)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.30.040.400
- Functional area: Functional areas > Operations > Procurement > Procurement

Review percentage of on time deliveries. Performance and review of purchasing is supported through procurement and account payable reports, which include spend analysis and vendor performance analysis.

See standard report selection from the Inquiries and Reports section of the menu.

### Survey internal stakeholders about vendor performance using Dynamics 365 Customer Voice (75.30.040.500)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Customer Service; Customer Voice
- Menu path: Customer Voice > Distribution; Customer Voice > Projects; Customer Voice > Reports; Customer Voice > Responses
- Functional area: Functional areas > Operations > Procurement > Procurement

Survey internal stakeholders about vendor performance using Dynamics 365 Customer Voice. This scenario describes how to survey internal stakeholders about vendor performance using Dynamics 365 Customer Voice using Customer Service.

#### Design survey project (75.30.040.500.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Customer Voice
- Products: Customer Service
- Menu path: Customer Voice > Distribution; Customer Voice > Projects
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/en-us/dynamics365/customer-voice/send-survey-from-dynamics-365

From the main menu, navigate to Customer Voice > Projects; Create a Customer Voice project with survey, satisfaction metrics, and variables.

Test cases:

- `75.30.040.500.100.100` Create survey — From the main menu, navigate to Customer Voice > Projects; Add questions and scales relevant to supplier performance.
- `75.30.040.500.100.200` Configure distribution — From the main menu, navigate to Customer Voice > Distribution; Set email, link, or Teams distribution and contact lists.

#### Collect responses (75.30.040.500.200)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Customer Voice
- Products: Customer Service
- Menu path: Customer Voice > Reports; Customer Voice > Responses
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/en-us/dynamics365/human-resources/hr-learning-design-questionnaires

From the main menu, navigate to Organization administration > Questionnaires; Distribute questionnaire and collect results.

Test cases:

- `75.30.040.500.200.100` Monitor responses — From the main menu, navigate to Customer Voice > Responses; Track response rates and reminders.
- `75.30.040.500.200.200` Export survey results — From the main menu, navigate to Customer Voice > Reports; Export results to Excel for analysis and scoring.

### Survey internal stakeholders about vendor performance using the Questionnaire module in Dynamics 365 Supply Chain Management (75.30.040.550)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Organization administration
- Products: Supply Chain Management
- Menu path: Organization administration > Questionnaires; Organization administration > Questionnaires > Assign; Organization administration > Questionnaires > Results
- Functional area: Functional areas > Operations > Procurement > Procurement

Survey internal stakeholders about vendor performance using the Questionnaire module

#### Collect responses (75.30.040.550.175)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Organization administration
- Products: Supply Chain Management
- Menu path: Organization administration > Questionnaires > Results
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Organization administration > Questionnaires; Distribute questionnaire and collect results.

Test cases:

- `75.30.040.550.175.200` Review statistics — From the main menu, navigate to Organization administration > Questionnaires > Results; View result statistics and respondent scores.
- `75.30.040.550.175.300` Export responses — From the main menu, navigate to Organization administration > Questionnaires > Results; Export response data for consolidation with KPI results.

#### Create questionnaire (75.30.040.550.350)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Organization administration
- Products: Supply Chain Management
- Menu path: Organization administration > Questionnaires; Organization administration > Questionnaires > Assign
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-learning-design-questionnaires

From the main menu, navigate to Organization administration > Questionnaires; Define questions, answers, and scoring for internal performance reviews.

Test cases:

- `75.30.040.550.350.100` Create questions and answers — From the main menu, navigate to Organization administration > Questionnaires; Create question types and scoring rules.
- `75.30.040.550.350.200` Assign questionnaire to workers — From the main menu, navigate to Organization administration > Questionnaires > Assign; Target internal participants and schedule completion.

### Survey suppliers about their own performance by using Dynamics 365 Customer Voice (75.30.040.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Customer Service; Customer Voice
- Menu path: Customer Voice > Distribution; Customer Voice > Projects; Customer Voice > Reports
- Functional area: Functional areas > Operations > Procurement > Procurement

Survey suppliers about their own performance by using Dynamics 365 Customer Voice. This scenario describes how to survey suppliers about their own performance by using Dynamics 365 Customer Voice using Customer Service.

#### Design supplier survey project (75.30.040.600.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Customer Voice
- Products: Customer Service
- Menu path: Customer Voice > Distribution; Customer Voice > Projects
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/en-us/dynamics365/customer-voice/send-survey-from-dynamics-365

From the main menu, navigate to Customer Voice > Projects; Create a supplier-facing Customer Voice project with branding and consent.

Test cases:

- `75.30.040.600.100.100` Create supplier survey — From the main menu, navigate to Customer Voice > Projects; Define questions about delivery performance and quality outcomes.
- `75.30.040.600.100.200` Configure secure distribution — From the main menu, navigate to Customer Voice > Distribution; Target supplier contacts and secure links per recipient.

#### Collect supplier responses (75.30.040.600.200)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Customer Voice
- Products: Customer Service
- Menu path: Customer Voice > Reports
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/en-us/dynamics365/human-resources/hr-learning-design-questionnaires

From the main menu, navigate to Organization administration > Questionnaires; Gather responses and compile statistics.

Test cases:

- `75.30.040.600.200.020` Export supplier survey results — From the main menu, navigate to Customer Voice > Reports; Export results and compare to system KPIs.

### Survey suppliers about their own performance by using the Questionnaire module in Dynamics 365 Supply Chain Management (75.30.040.650)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Organization administration
- Products: Supply Chain Management
- Menu path: Organization administration > Questionnaires; Organization administration > Questionnaires > Assign; Organization administration > Questionnaires > Results
- Functional area: Functional areas > Operations > Procurement > Procurement

Utilizing Questionnaires to survey suppliers about their own performance by using the Questionnaire module.

#### Create supplier questionnaire (75.30.040.650.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Organization administration
- Products: Supply Chain Management
- Menu path: Organization administration > Questionnaires; Organization administration > Questionnaires > Assign
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-learning-design-questionnaires

From the main menu, navigate to Organization administration > Questionnaires; Build a questionnaire for suppliers when using controlled distribution.

Test cases:

- `75.30.040.650.100.100` Create questions for suppliers — From the main menu, navigate to Organization administration > Questionnaires; Define content and scoring for supplier selfâ€‘assessment.
- `75.30.040.650.100.200` Distribute questionnaire to suppliers — From the main menu, navigate to Organization administration > Questionnaires > Assign; Send to supplier contacts via portal or controlled process.

#### Collect supplier responses (75.30.040.650.175)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Organization administration
- Products: Supply Chain Management
- Menu path: Organization administration > Questionnaires > Results
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Organization administration > Questionnaires; Gather responses and compile statistics.

Test cases:

- `75.30.040.650.175.200` Review supplier response statistics — From the main menu, navigate to Organization administration > Questionnaires > Results; Analyze scores and identify gaps to system KPIs.

### Analyze supplier quality outcomes (quality orders, nonconformance, warranty/recalls) in Dynamics 365 Supply Chain Management (75.30.040.700)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Quality management > Action log; Inventory management > Quality management > Nonconformance; Inventory management > Quality management > Quality orders; Service management > Warranty claims
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Review vendor non conformances. Analyze supplier quality outcomes (quality orders, nonconformance, warranty/recalls) in Dynamics 365 Supply Chain Management. This scenario describes how to analyze supplier quality outcomes (quality orders, nonconformance, warranty/recalls) in Dynamics 365 Supply Chain Management using Supply Chain Management.

#### Review failed quality orders (75.30.040.700.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Quality management > Quality orders
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

From the main menu, navigate to Inventory management > Quality management > Quality orders; Analyze failed quality orders linked to purchase receipts.

Test cases:

- `75.30.040.700.100.020` Analyze failed quality orders — From the main menu, navigate to Inventory management > Quality management > Quality orders; Filter by vendor and timeframe and drill to failure causes.

#### Review nonconformance cases (75.30.040.700.200)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Quality management > Nonconformance
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-process-non-conformance

From the main menu, navigate to Inventory management > Quality management > Nonconformance; Review open and closed nonconformances and dispositions.

Test cases:

- `75.30.040.700.200.100` Analyze nonconformance trends — From the main menu, navigate to Inventory management > Quality management > Nonconformance; Group by vendor and item and analyze dispositions and costs.

#### Review warranty and servicing (75.30.040.700.300)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Service management
- Products: Supply Chain Management
- Menu path: Service management > Warranty claims
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

From the main menu, navigate to Service management > Warranty claims; Analyze warranty claims connected to supplier components.

Test cases:

- `75.30.040.700.300.100` Analyze warranty claim trends — From the main menu, navigate to Service management > Warranty claims; Review claims by supplier, item, and period.

#### Consolidate quality insights (75.30.040.700.400)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Quality management > Action log
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes

From the main menu, navigate to Inventory management > Quality management > Quality analytics; Combine quality KPIs and link to corrective and preventive actions.

Test cases:

- `75.30.040.700.400.100` Log corrective action for supplier — From the main menu, navigate to Inventory management > Quality management > Action log; Create a corrective action tied to quality findings and assign owner.

### Review vendor corrective and preventative (CAPA) cases in Dynamics 365 Supply Chain Management (75.30.040.720)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Production > Manufacturing quality

Review vendor corrective and preventative (CAPA) cases in Dynamics 365 Supply Chain Management. This scenario describes how to review vendor corrective and preventative (CAPA) cases in Dynamics 365 Supply Chain Management using Supply Chain Management.

### Review warranty claims/servicing for suppliers in Dynamics 365 Supply Chain Management (75.30.040.750)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.30.080.100
- Functional area: Functional areas > Operations > Procurement > Procurement

Review warranty claims/servicing for suppliers

## Track supplier certifications and compliance (75.30.050.000)

- Work item type: Process
- Type: Master data
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.2.2.2 Certify and validate suppliers
- Functional area: Business process catalog > Source to pay

Evaluates supplier performance across strategic and operational dimensions using defined KPIs, stakeholder feedback, and transactional data. Covers quality, delivery, pricing, compliance, and service metrics. Supports continuous improvement, risk mitigation, and sourcing decisions.

Scope & Outcomes Monitors supplier effectiveness post-onboarding through structured reviews and analytics. Identifies trends, anomalies, and non-conformances. Outcomes include performance dashboards, supplier scorecards, risk flags, and improvement plans.

Performance Evaluation Model

- Delivery Metrics

- % In Full, On Time (IFOT)
- Delivery lead time variance
- Missed delivery windows
- Quality Metrics

- Failed quality inspections
- Non-conformance reports
- Warranty claims / service issues
- Pricing & Commercial Trends

- Price variance analysis
- Unexpected cost increases
- Contract compliance
- Forecast vs Actuals

- Order forecast accuracy
- Volume adherence
- Stakeholder Feedback

- Internal surveys (procurement, operations)
- External surveys (supplier self-assessment)
- Risk & Compliance

- Recall incidents
- Sanctions / KYC status changes
- Insurance / ESG / cybersecurity posture
- Service & Support

- Responsiveness
- Dispute resolution rate
- Claim history

Data Sources

- ERP receiving and quality modules
- Supplier collaboration portal (self-assessments, service logs)
- CLM systems (contract compliance)
- Manual entry (non-conformance reports, survey results)
- Controlled imports (CSV, cXML, API from performance systems)

Operating Model

- Portal-driven performance updates and surveys
- ERP-based transactional data capture
- Hybrid model for manual and automated inputs

High-Level Process

- 1. Define KPIs & Thresholds

- Set performance metrics by category, region, business unit
- 2. Configure Data Capture

- Enable ERP modules, portal forms, survey templates
- 3. Collect Performance Data

- Intake from transactions, surveys, supplier inputs
- 4. Analyze & Score

- Compute KPIs, identify anomalies, flag risks
- 5. Review & Validate

- Procurement reviews scorecards, confirms issues
- 6. Publish Dashboards

- Share performance insights with sourcing teams
- 7. Trigger Actions

- Initiate improvement plans, pause sourcing, escalate issues
- 8. Monitor & Refresh

- Schedule reviews, notify suppliers, update metrics

Roles & Responsibilities

- Procurement manager: owns KPI definitions, reviews performance, triggers actions
- Supplier onboarding / operations: manages portal inputs, validates data
- Risk / compliance: monitors sanctions, KYC, ESG, cybersecurity
- Diversity & inclusion: tracks diversity performance metrics
- Finance / AP: validates pricing, payment terms, cost anomalies
- Business stakeholders: provide feedback on supplier fit and service

Dynamics 365 Support

- Vendor information management: stores performance attributes
- Supplier collaboration portal: collects surveys, service logs
- Workflow automation: routes reviews, flags issues
- Purchasing policies: enforce sourcing restrictions based on performance
- Analytics (Power BI / Microsoft Fabric): visualize KPIs, trends, risk indicators

Deliverables

- Supplier scorecards
- Performance dashboards
- Non-conformance logs
- Survey results
- Recall reports
- Improvement plans
- Risk flags and escalation records

### Manage vendor certifications in Dynamics 365 Finance (75.30.050.100)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Certifications; Procurement and sourcing > Vendors > All vendors
- Alt. sequence: 75.30.050.101
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

#### Manage vendor certifications (75.30.050.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Certifications; Procurement and sourcing > Vendors > All vendors
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/finance/public-sector/manage-vendor-certification

From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Manage vendor certifications as needed; Click Save.

Test cases:

- `75.30.050.100.100.100` Create new vendor certifications — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Click Certifications and Add; Enter certification details and click Save.
- `75.30.050.100.100.200` Edit  vendor certifications — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Click Certifications; Select the certification to edit; Click Edit, update details, and click Save.
- `75.30.050.100.100.300` Delete vendor certifications — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Click Certifications; Select the certification to delete; Click Delete and confirm.
- `75.30.050.100.100.400` Submit vendor certifications from the portal — From the vendor portal, navigate to Certifications; Click Add to submit a new certification; Enter details and click Submit.
- `75.30.050.100.100.500` Review and approve vendor certifications submitted from the portal — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Click Certifications; Review submitted certifications and click Approve as needed.
- `75.30.050.100.100.600` Review and reject vendor certifications submitted from the portal — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Click Certifications; Review submitted certifications and click Reject as needed.

### Manage vendor certifications  in Dynamics 365 Business Central (75.30.050.101)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Manage vendor certifications in Dynamics 365 Business Central. This scenario describes how to manage vendor certifications in Dynamics 365 Business Central using Business Central.

### Manage externally submitted certifications from the Vendor Collaboration portal in Dynamics 365 Supply Chain Management (75.30.050.150)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Manage externally submitted certifications from the Vendor Collaboration portal in Dynamics 365 Supply Chain Management. This scenario describes how to manage externally submitted certifications from the Vendor Collaboration portal in Dynamics 365 Supply Chain Management using Supply Chain Management.

### Manage vendor tax IDs in Dynamics 365 Business Central (75.30.050.200)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Alt. sequence: 75.30.050.201
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Dynamics 365 allows organizations to record and manage vendor state tax identification numbers as part of the vendor master data. This ensures compliance with state tax regulations and facilitates accurate reporting and payment processing. The system supports validation of tax IDs, tracking of multiple state registrations, and integration with tax reporting modules. Automated checks can be configured to ensure that vendors have valid tax IDs before transactions are processed.

### Manage vendor tax IDs  in Dynamics 365 FInance (75.30.050.201)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Vendors > All vendors > LATAM > Withholding; Accounts payable > Vendors > All vendors > LATAM > Withholding > Documents; Procurement and sourcing > Vendors > All vendors
- Menu item: &mi=VendTableListPageLTMButtonsLTMWithholdingVendTable; &mi=VendTableListPageLTMButtonsLTMWithholdingVendTableTabDocuments
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Manage vendor tax IDs in Dynamics 365 FInance. This scenario describes how to manage vendor tax IDs in Dynamics 365 FInance using Finance.

#### Manage vendor tax information (75.30.050.201.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Procurement and sourcing > Vendors > All vendors
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/tax-engine

From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Manage vendor tax information as needed; Click Save.

Test cases:

- `75.30.050.201.100.100` Add vendor state tax IDs to a vendor — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Click Tax information and Add; Enter state tax ID details and click Save.
- `75.30.050.201.100.200` Manage sales tax behavior for vendor invoices and delivery — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Configure sales tax behavior for vendor invoices and delivery as needed; Click Save.
- `75.30.050.201.100.300` Manage withholding tax behavior for vendor invoices and delivery — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Configure withholding tax behavior for vendor invoices and delivery as needed; Click Save.

#### Define customer LATAM tax conditions for sales transactions (75.30.050.201.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Vendors > All vendors > LATAM > Withholding; Accounts payable > Vendors > All vendors > LATAM > Withholding > Documents
- Menu item: &mi=VendTableListPageLTMButtonsLTMWithholdingVendTable; &mi=VendTableListPageLTMButtonsLTMWithholdingVendTableTabDocuments
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Configure vendor tax withholding parameters in Dynamics 365 Finance, including tax exclusions, reductions, and jurisdiction-based withholding rules to accurately calculate tax amounts on purchase transactions.

Test cases:

- `75.30.050.201.200.100` Add a withholding tax reduction rate record — Configure vendor tax withholding parameters in Dynamics 365 Finance, including tax exclusions, reductions, and jurisdiction-based withholding rules to accurately calculate tax amounts on purchase transactions.
- `75.30.050.201.200.200` Edit a withholding tax reduction rate record — Configure vendor tax withholding parameters in Dynamics 365 Finance, including tax exclusions, reductions, and jurisdiction-based withholding rules to accurately calculate tax amounts on purchase transactions.
- `75.30.050.201.200.300` Remove a withholding tax reduction rate record — Configure vendor tax withholding parameters in Dynamics 365 Finance, including tax exclusions, reductions, and jurisdiction-based withholding rules to accurately calculate tax amounts on purchase transactions.
- `75.30.050.201.200.400` Add a document class relation to a withholding tax reduction record — Configure vendor tax withholding parameters in Dynamics 365 Finance, including tax exclusions, reductions, and jurisdiction-based withholding rules to accurately calculate tax amounts on purchase transactions.
- `75.30.050.201.200.500` Remove a document class relation to a withholding tax reduction record — Configure vendor tax withholding parameters in Dynamics 365 Finance, including tax exclusions, reductions, and jurisdiction-based withholding rules to accurately calculate tax amounts on purchase transactions.

#### Create and configure aging period definition in Dynamics 365 Finance (75.30.050.201.210)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Accounts payable > Setup > Aging period definitions
- Menu item: VendReportInterval
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Use the captured Aging period definitions surface to create and configure aging period definition in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `75.30.050.201.210.100` View aging period definition — Prerequisite: open the cached Aging period definitions page and perform one profile-supported objective: View aging period definition. Do not infer continuation beyond captured controls.
- `75.30.050.201.210.200` Add above — Prerequisite: open the cached Aging period definitions page and perform one profile-supported objective: Add above. Do not infer continuation beyond captured controls.
- `75.30.050.201.210.300` Add below — Prerequisite: open the cached Aging period definitions page and perform one profile-supported objective: Add below. Do not infer continuation beyond captured controls.
- `75.30.050.201.210.400` Down — Prerequisite: open the cached Aging period definitions page and perform one profile-supported objective: Down. Do not infer continuation beyond captured controls.

#### Create and configure terms of delivery in Dynamics 365 Finance (75.30.050.201.220)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Accounts payable > Setup > Terms of delivery
- Menu item: VendDeliveryTerms
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Use the captured Terms of delivery surface to create and configure terms of delivery in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `75.30.050.201.220.100` Create terms of delivery — Prerequisite: open the cached Terms of delivery page and perform one profile-supported objective: Create terms of delivery. Do not infer continuation beyond captured controls.
- `75.30.050.201.220.200` View terms of delivery — Prerequisite: open the cached Terms of delivery page and perform one profile-supported objective: View terms of delivery. Do not infer continuation beyond captured controls.
- `75.30.050.201.220.300` Translations — Prerequisite: open the cached Terms of delivery page and perform one profile-supported objective: Translations. Do not infer continuation beyond captured controls.
- `75.30.050.201.220.400` External codes — Prerequisite: open the cached Terms of delivery page and perform one profile-supported objective: External codes. Do not infer continuation beyond captured controls.
- `75.30.050.201.220.500` Delete terms of delivery — Prerequisite: open the cached Terms of delivery page and perform one profile-supported objective: Delete terms of delivery. Do not infer continuation beyond captured controls.

#### Create and configure vendor reason in Dynamics 365 Finance (75.30.050.201.230)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Accounts payable > Setup > Vendor reasons
- Menu item: VendReason
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Use the captured Vendor reasons surface to create and configure vendor reason in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `75.30.050.201.230.100` View vendor reason — Prerequisite: open the cached Vendor reasons page and perform one profile-supported objective: View vendor reason. Do not infer continuation beyond captured controls.

#### Create and configure vendor write-off reason code in Dynamics 365 Finance (75.30.050.201.240)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Accounts payable > Setup > Vendor write-off reason codes
- Menu item: VendWriteOffFinancialReasonsSetup
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Use the captured Vendor write-off reason codes surface to create and configure vendor write-off reason code in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `75.30.050.201.240.100` Create vendor write-off reason code — Prerequisite: open the cached Vendor write-off reason codes page and perform one profile-supported objective: Create vendor write-off reason code. Do not infer continuation beyond captured controls.
- `75.30.050.201.240.200` View vendor write-off reason code — Prerequisite: open the cached Vendor write-off reason codes page and perform one profile-supported objective: View vendor write-off reason code. Do not infer continuation beyond captured controls.
- `75.30.050.201.240.300` Delete vendor write-off reason code — Prerequisite: open the cached Vendor write-off reason codes page and perform one profile-supported objective: Delete vendor write-off reason code. Do not infer continuation beyond captured controls.

#### Create and configure vendor exception group in Dynamics 365 Finance (75.30.050.201.250)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Accounts payable > Setup > Vendor exception groups
- Menu item: VendExceptionGroup
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Use the captured Vendor exception groups surface to create and configure vendor exception group in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `75.30.050.201.250.100` View vendor exception group — Prerequisite: open the cached Vendor exception groups page and perform one profile-supported objective: View vendor exception group. Do not infer continuation beyond captured controls.

#### Create and configure vendor price tolerance group in Dynamics 365 Finance (75.30.050.201.260)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Accounts payable > Invoice matching setup > Vendor price tolerance groups
- Menu item: VendPriceToleranceGroup
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Use the captured Vendor price tolerance groups surface to create and configure vendor price tolerance group in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `75.30.050.201.260.100` View vendor price tolerance group — Prerequisite: open the cached Vendor price tolerance groups page and perform one profile-supported objective: View vendor price tolerance group. Do not infer continuation beyond captured controls.

### Manage vendor registration numbers in Dynamics 365 Supply Chain Management (75.30.050.300)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Vendors > All vendors
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Manage vendor registration numbers in Dynamics 365 Supply Chain Management.

#### Manage vendor registrations (75.30.050.300.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Vendors > All vendors
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/tax-engine

From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Manage vendor registration numbers as needed; Click Save.

Test cases:

- `75.30.050.300.100.100` Add vendor registration IDs to addresses on a vendor — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Click Addresses; Select the address; Click Registration IDs and Add; Enter details and click Save.
- `75.30.050.300.100.200` Remove vendor registration IDs to addresses on a vendor — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Click Addresses; Select the address; Click Registration IDs; Select the ID to remove; Click Delete and confirm.
- `75.30.050.300.100.300` Edit vendor registration IDs to addresses on a vendor — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Click Addresses; Select the address; Click Registration IDs; Select the ID to edit; Click Edit, update details, and click Save.

### Manage vendor registration numbers in Dynamics 365 Business Central (75.30.050.301)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Manage vendor registration numbers in Dynamics 365 Business Central. This scenario describes how to manage vendor registration numbers in Dynamics 365 Business Central using Business Central.

### Manage vendor 1099 information in Dynamics 365 Finance (75.30.050.400)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Inventory management > Quality management > Action log; Inventory management > Quality management > Nonconformance; Inventory management > Quality management > Quality orders; Service management > Warranty claims
- Alt. sequence: 75.30.050.401
- Functional area: Functional areas > Operations > Procurement > Procurement

Dynamics 365 supports the management of vendor 1099 information, enabling organizations to track tax classification, payment thresholds, and reporting requirements for vendors subject to 1099 regulations. The system automates the identification of 1099 vendors, calculates reportable amounts, and generates required tax forms. Integration with payment processing ensures accurate reporting and compliance with IRS guidelines.

#### Review failed quality orders (75.30.050.400.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Inventory management
- Products: Finance
- Menu path: Inventory management > Quality management > Quality orders
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Inventory management > Quality management > Quality orders; Analyze failed quality orders linked to purchase receipts.

Test cases:

- `75.30.050.400.100.100` Analyze failed quality orders — From the main menu, navigate to Inventory management > Quality management > Quality orders; Filter by vendor and timeframe and drill to failure causes.

#### Review nonconformance cases (75.30.050.400.200)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Inventory management
- Products: Finance
- Menu path: Inventory management > Quality management > Nonconformance
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Inventory management > Quality management > Nonconformance; Review open and closed nonconformances and dispositions.

Test cases:

- `75.30.050.400.200.100` Analyze nonconformance trends — From the main menu, navigate to Inventory management > Quality management > Nonconformance; Group by vendor and item and analyze dispositions and costs.

#### Review warranty and servicing (75.30.050.400.300)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Service management
- Products: Finance
- Menu path: Service management > Warranty claims
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Service management > Warranty claims; Analyze warranty claims connected to supplier components.

Test cases:

- `75.30.050.400.300.100` Analyze warranty claim trends — From the main menu, navigate to Service management > Warranty claims; Review claims by supplier, item, and period.

#### Consolidate quality insights (75.30.050.400.400)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Inventory management
- Products: Finance
- Menu path: Inventory management > Quality management > Action log
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Inventory management > Quality management > Quality analytics; Combine quality KPIs and link to corrective and preventive actions.

Test cases:

- `75.30.050.400.400.100` Log corrective action for supplier — From the main menu, navigate to Inventory management > Quality management > Action log; Create a corrective action tied to quality findings and assign owner.

### Manage vendor 1099 information  in Dynamics 365 Business Central (75.30.050.401)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Manage vendor 1099 information in Dynamics 365 Business Central. This scenario describes how to manage vendor 1099 information in Dynamics 365 Business Central using Business Central.

## Manage supplier risk (75.30.060.000)

- Work item type: Process
- Type: Governance
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 4.2.2.2 Certify and validate suppliers
- Functional area: Business process catalog > Source to pay

Manage Supplier Risk involves identifying, assessing, and mitigating risks across the supplier lifecycle. It includes evaluating suppliers during onboarding, monitoring ongoing risk factors, and enforcing compliance. The process is supported by both internal governance frameworks and Dynamics 365 SCM features.

SCOPE & OUTCOMES

- Scope: Covers operational, financial, regulatory, privacy, societal, and geopolitical risks.
- Outcomes:
- Risk-tiered supplier profiles
- Alerts for high-risk vendors
- Risk dashboards and reports
- Compliance enforcement and audit trails
- Informed sourcing decisions

RISK MANAGEMENT MODEL

Risk Dimensions

- Operational: Contract types, subcontractor usage, evergreen agreements
- Regulatory: Country corruption index, human rights, health & safety standards
- Privacy: Data processing roles, volume, classification, security posture
- Societal: Accessibility, sustainability, environmental impact
- Financial: Supplier financial health, currency volatility, credit ratings
- Security: Infosec posture, cybersecurity attestations, SCSAC assessments

Risk Assessment Tools

- Supplier Risk Model: Calculates inherent and residual risk using internal and external data
- Supply Risk Assessment Workspace (D365 SCM):

- Embedded Power BI reports
- On-time in-full (OTIF) ratings
- Risk scoring based on planned purchase orders
- Forecasting future supply risk based on historical performance

Governance & Enforcement

- Supplier Accountability Office (SAO): Manages violations, audits, and due diligence
- SGME (Supplier Governance, Monitoring and Enforcement): Tracks financial health, conflicts of interest, anti-corruption, and societal impact
- SCSAC (Supply Chain Security Assessment & Consulting): Provides security risk profiling and recommendations for third-party suppliers

DATA SOURCES

- ERP & SCM: Supplier master data, transactional history, planned orders
- Supplier Portal: Self-assessments, certifications, profile updates
- Power BI: Embedded dashboards for risk visualization
- External Registries: Financial ratings, ESG scores, sanctions lists

OPERATING MODEL

- Portal-driven: Suppliers submit risk-related data and certifications
- Automated Imports: Risk data from external sources and registries
- Manual Oversight: Procurement and compliance teams validate and monitor

HIGH-LEVEL PROCESS

- 1. Define Risk Criteria: Set thresholds for each risk dimension
- 2. Configure Risk Model: Enable scoring logic and data sources
- 3. Collect Risk Data: Intake from portal, ERP, external feeds
- 4. Assess & Score: Compute risk tiers and flags
- 5. Review & Validate: Procurement and compliance teams review flagged suppliers
- 6. Publish Dashboards: Share risk insights with sourcing teams
- 7. Trigger Actions: Escalate, restrict, or offboard high-risk suppliers
- 8. Monitor & Refresh: Schedule reviews and update risk profiles

ROLES & RESPONSIBILITIES

- Procurement: Owns risk thresholds, reviews flagged suppliers
- Compliance: Maintains KYC, sanctions, ESG rules
- Supplier Onboarding: Validates submissions and manages workflows
- Security Teams: Conduct SCSAC assessments and provide recommendations
- Finance: Verifies financial health and auditability

DYNAMICS 365 SUPPORT

- SCM Risk Workspace: Central hub for supplier risk metrics and reports [3] [https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/supply-risk-assessment-overview]
- Supplier Risk Model: Built-in scoring engine for risk classification [2] [https://microsoft.sharepoint.com/teams/MyProcureWeb/SitePages/Supplier-Accountability-Office.aspx?web=1]
- Supplier Portal: Self-service updates and certifications [7] [https://microsoft.sharepoint.com/teams/BusinessApplicationsContentHub/_layouts/15/Doc.aspx?sourcedoc=%7b477473DA-014D-40C7-AE92-480CFF34EC3A%7d&file=Dynamics%20365%20PAB%20SCM%20%26%20Commerce%20Focus%20Group.pptx&action=edit&mobileredirect=true&DefaultItemOpen=1]
- Power BI Integration: Visualize risk trends and supplier performance

--------------------------------------------------------------------------------

DELIVERABLES

- Risk taxonomy and scoring framework
- Configured supplier risk model and dashboards
- Supplier risk profiles and audit logs
- Alerts and escalation workflows
- SCSAC and SGME compliance reports

### Mange supplier risk assessments using Dynamics 365 Supply Chain Management (75.30.060.100)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management; SharePoint
- Menu path: Library > Automate > Power Automate flow; Library > Details pane > Compliance details; Library > New > From template (Content assembly); Library > Share; Library settings > Applied models; Procurement and sourcing > Workspaces > Supply risk assessment; SharePoint admin center > Create site (Content center); SharePoint site > New > Document library; Syntex > Content assembly > New template; Syntex > Model gallery > Document processing
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Manage Supplier Risk involves identifying, assessing, and mitigating risks across the supplier lifecycle. It includes evaluating suppliers during onboarding, monitoring ongoing risk factors, and enforcing compliance. The process is supported by both internal governance frameworks and Dynamics 365 SCM features. SCOPE & OUTCOMES * Scope: Covers operational, financial, regulatory, privacy, societal, and geopolitical risks. * Outcomes: * Risk-tiered supplier profiles * Alerts for high-risk vendors * Risk dashboards and reports * Compliance enforcement and audit trails * Informed sourcing decisions RISK MANAGEMENT MODEL Risk Dimensions * Operational: Contract types, subcontractor usage, evergreen agreements * Regulatory: Country corruption index, human rights, health & safety standards * Privacy: Data processing roles, volume, classification, security posture * Societal: Accessibility, sustainability, environmental impact * Financial: Supplier financial health, currency volatility, credit ratings * Security: Infosec posture, cybersecurity attestations, SCSAC assessments Risk Assessment Tools * Supplier Risk Model: Calculates inherent and residual risk using internal and external data * Supply Risk Assessment Workspace (Dynamics 365 SCM): * Embedded Power BI reports * On-time in-full (OTIF) ratings * Risk scoring based on planned purchase orders * Forecasting future supply risk based on historical performance Governance & Enforcement * Supplier Accountability Office (SAO): Manages violations, audits, and due diligence * SGME (Supplier Governance, Monitoring and Enforcement): Tracks financial health, conflicts of interest, anti-corruption, and societal impact * SCSAC (Supply Chain Security Assessment & Consulting): Provides security risk profiling and recommendations for third-party suppliers DATA SOURCES * ERP & SCM: Supplier master data, transactional history, planned orders
- Supplier Portal: Self-assessments, certifications, profile updates * Power BI: Embedded dashboards for risk visualization * External Registries: Financial ratings, ESG scores, sanctions lists OPERATING MODEL * Portal-driven: Suppliers submit risk-related data and certifications * Automated Imports: Risk data from external sources and registries * Manual Oversight: Procurement and compliance teams validate and monitor HIGH-LEVEL PROCESS 1. Define Risk Criteria: Set thresholds for each risk dimension 2. Configure Risk Model: Enable scoring logic and data sources 3. Collect Risk Data: Intake from portal, ERP, external feeds
- 4. Assess & Score: Compute risk tiers and flags 5. Review & Validate: Procurement and compliance teams review flagged suppliers 6. Publish Dashboards: Share risk insights with sourcing teams 7. Trigger Actions: Escalate, restrict, or offboard high-risk suppliers 8. Monitor & Refresh: Schedule reviews and update risk profiles ROLES & RESPONSIBILITIES * Procurement: Owns risk thresholds, reviews flagged suppliers * Compliance: Maintains KYC, sanctions, ESG rules * Supplier Onboarding: Validates submissions and manages workflows * Security Teams: Conduct SCSAC assessments and provide recommendations * Finance: Verifies financial health and auditability DYNAMICS 365 SUPPORT * SCM Risk Workspace: Central hub for supplier risk metrics and reports [3] [https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/supply-risk-assessment-overview]
- Supplier Risk Model: Built-in scoring engine for risk classification [2] [https://microsoft.sharepoint.com/teams/MyProcureWeb/SitePages/Supplier-Accountability-Office.aspx?web=1]
- Supplier Portal: Self-service updates and certifications [7] [https://microsoft.sharepoint.com/teams/BusinessApplicationsContentHub/_layouts/15/Doc.aspx?sourcedoc=%7b477473DA-014D-40C7-AE92-480CFF34EC3A%7d&file=Dynamics%20365%20PAB%20SCM%20%26%20Commerce%20Focus%20Group.pptx&action=edit&mobileredirect=true&DefaultItemOpen=1]
- Power BI Integration: Visualize risk trends and supplier performance -------------------------------------------------------------------------------- DELIVERABLES * Risk taxonomy and scoring framework * Configured supplier risk model and dashboards * Supplier risk profiles and audit logs * Alerts and escalation workflows * SCSAC and SGME compliance reports

#### Access supply risk assessment workspace (75.30.060.100.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Workspaces > Supply risk assessment
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Access the workspace to analyze supplier risk.

Test cases:

- `75.30.060.100.100.100` Open supply risk assessment workspace — From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Open the workspace and confirm tiles/KPIs load.

#### Configure assessment scope and filters (75.30.060.100.150)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Workspaces > Supply risk assessment
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/supply-risk-assessment-overview

From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Select master plan and filters to define planned order scope for risk.

Test cases:

- `75.30.060.100.150.100` Select master plan filter — From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Choose a master plan to avoid double counting and refresh visuals.
- `75.30.060.100.150.200` Apply vendor and item filters — From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Filter by vendor, product, site, or region; verify charts update.

#### Analyze risk overview and drilldowns (75.30.060.100.225)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Workspaces > Supply risk assessment
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/supply-risk-assessment-overview

From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Identify topâ€‘risk products and drill to detailed breakdown.

Test cases:

- `75.30.060.100.225.100` Identify topâ€‘risk products — From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Review Topâ€‘10 risk by amount/quantity and drill to atâ€‘risk items.
- `75.30.060.100.225.200` Analyze planned purchase risk breakdown — From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Drill into item groups to evaluate drivers of risk.

#### Compare supply locations and flows (75.30.060.100.300)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Workspaces > Supply risk assessment
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/supply-risk-assessment-overview

From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Use maps/flow views to compare past vs. planned supply routes.

Test cases:

- `75.30.060.100.300.100` Compare vendor locations on maps — From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; View sideâ€‘byâ€‘side heat maps by vendor/site; validate geographies.
- `75.30.060.100.300.200` Compare supply flow routes — From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Review sourceâ€‘toâ€‘delivery flow and filter by delivery methods for atâ€‘risk items.

#### Configure approval and retention (75.30.060.100.350)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Not applicable
- Products: Supply Chain Management
- Menu path: Library > Automate > Power Automate flow; Library > Details pane > Compliance details
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/purview/records-management

From the main menu, navigate to Power Automate > Create flow or Microsoft Purview > Records management; Add approval flow and retention/labeling for contracts.

Test cases:

- `75.30.060.100.350.100` Submit contract for approval — From the main menu, navigate to Library > Automate > Power Automate flow; Trigger approval flow; record approver outcome and comments.
- `75.30.060.100.350.200` Apply retention label — From the main menu, navigate to Library > Details pane > Compliance details; Apply a retention label/policy to the contract.

#### Share and track mitigation actions (75.30.060.100.375)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Workspaces > Supply risk assessment
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/supply-risk-assessment-overview

From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Export risk views and log mitigations for owners/dates.

Test cases:

- `75.30.060.100.375.100` Export risk view — From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Export visuals/data (Excel/PDF) and attach to action item.
- `75.30.060.100.375.200` Record mitigation in action log — From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Capture mitigation, owner, due date, and link back to vendor.

#### Configure Syntex content center and library (75.30.060.100.450)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Not applicable
- Products: Supply Chain Management
- Menu path: SharePoint admin center > Create site (Content center); SharePoint site > New > Document library
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/microsoft-365/documentprocessing/syntex-overview?view=o365-worldwide

From the main menu, navigate to Microsoft 365 admin center > Setup > Microsoft Syntex; Ensure Syntex is enabled and a content center/library exists for contracts.

Test cases:

- `75.30.060.100.450.100` Create content center site — From the main menu, navigate to SharePoint admin center > Create site (Content center); Provision a Syntex content center for models/templates.
- `75.30.060.100.450.200` Create contracts library — From the main menu, navigate to SharePoint site > New > Document library; Create a document library with required metadata columns.

#### Build structured contract template (Content assembly) (75.30.060.100.500)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Syntex
- Products: Other
- Menu path: Library > New > From template (Content assembly); Syntex > Content assembly > New template
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/en-us/microsoft-365/documentprocessing/syntex-overview?view=o365-worldwide

From the main menu, navigate to Syntex > Content assembly > Create template; Create reusable contract templates with placeholders and rules.

Test cases:

- `75.30.060.100.500.100` Create content assembly template — From the main menu, navigate to Syntex > Content assembly > New template; Add placeholders, default values, and rules; publish template.
- `75.30.060.100.500.200` Generate contract from template — From the main menu, navigate to Library > New > From template (Content assembly); Instantiate a new contract DOCX/PDF with bound metadata.

#### Configure metadata extraction/classification (75.30.060.100.550)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Syntex
- Products: Other
- Menu path: Library settings > Applied models; Syntex > Model gallery > Document processing
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/en-us/microsoft-365/documentprocessing/syntex-overview?view=o365-worldwide

From the main menu, navigate to Syntex > Model gallery > Document processing; Train a model to extract key fields (supplier, term, amount).

Test cases:

- `75.30.060.100.550.100` Train extractor for key fields — From the main menu, navigate to Syntex > Model gallery > Document processing; Label samples and map fields to library columns; publish model.
- `75.30.060.100.550.200` Apply model to contracts library — From the main menu, navigate to Library settings > Applied models; Associate model; validate extracted fields populate columns.

#### Secure and share contract (75.30.060.100.600)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: Not applicable
- Products: Supply Chain Management
- Menu path: Library > Share
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/microsoft-365/documentprocessing/syntex-overview?view=o365-worldwide

From the main menu, navigate to Library > Manage access / Share; Set permissions; share with stakeholders (view/edit).

Test cases:

- `75.30.060.100.600.100` Share contract with vendor team — From the main menu, navigate to Library > Share; Grant limited external/shared access per policy.

## Manage supplier contracts (75.30.070.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.2.2.4 Manage contracts
- Functional area: Business process catalog > Source to pay

Manages the lifecycle of supplier contracts from creation to renewal and termination. Supports contract authoring, review, approval, storage, and compliance tracking. Integrates Microsoft Syntex for intelligent document processing and Dynamics 365 SCM for purchase agreement workflows.

Scope & Outcomes Covers contract initiation, negotiation, execution, amendment, and renewal. Outcomes include:

- Digitally stored, searchable contracts
- Validated purchase agreements
- Automated compliance checks
- Visibility into contract terms, obligations, and expiration timelines

Contract Management Model

Contract Types

- Master Service Agreements (MSA)
- Statements of Work (SOW)
- Purchase Agreements
- Non-Disclosure Agreements (NDA)

Contract Attributes

- Supplier name, legal entity, tax ID
- Contract value, term, renewal clauses
- Category alignment, delivery terms
- Risk clauses, indemnity, liability limits
- Diversity and ESG commitments

Microsoft Syntex Capabilities

- AI-powered document classification and metadata extraction
- Content understanding and compliance tagging
- Integration with SharePoint and Teams for collaboration
- Pay-as-you-go licensing with Azure Cost Management

Dynamics 365 SCM Capabilities

- Purchase agreement workflows for supplier contracts
- Integration with third-party CLM systems like Icertis
- Support for contract intelligence, clause libraries, and approval routing
- Contract status tracking and supplier performance linkage

Data Sources

- Supplier collaboration portal: contract uploads, metadata entry
- ERP: contract records, purchase agreement linkage
- Syntex: document processing, classification, compliance tagging
- CLM systems: contract lifecycle workflows, amendments
- Manual entry: ad hoc contracts, legacy agreements

Operating Model

- Portal-driven: suppliers submit contracts, metadata, amendments
- Syntex automation: extract terms, classify documents, tag compliance
- ERP integration: bind contracts to supplier records, enforce purchasing policies
- Hybrid: manual review and automated processing for amendments and renewals

High-Level Process

- 1. Initiate Contract Define contract type, scope, and required clauses

- 2. Author & Review Draft using templates, route for procurement and legal review

- 3. Approve & Sign Use SAFE limits and authorized signatories per Microsoft policy

- 4. Store & Tag Upload to SharePoint via Syntex, apply metadata and compliance tags

- 5. Link to ERP Bind contract to supplier record and purchase agreement in D365 SCM

- 6. Monitor & Renew Track expiration, renewal dates, compliance status

- 7. Amend & Extend Submit PO amendment requests via MyOrder portal

- 8. Audit & Report Generate dashboards for contract status, supplier performance, compliance

Roles & Responsibilities

- Procurement: owns contract templates, reviews, approvals
- Legal (CELA): reviews legal terms, amendments
- Supplier Onboarding: validates submissions, manages workflows
- Finance: verifies payment terms, auditability
- Compliance: monitors risk clauses, ESG, diversity commitments

Dynamics 365 Support

- Vendor Information Management: stores contract metadata
- Purchase Agreements: enforce sourcing rules, pricing terms
- CLM Integration: supports Icertis and other providers
- Syntex: automates document processing, tagging, compliance

Deliverables

- Contract templates and clause libraries
- Configured workflows for review, approval, storage
- Syntex classification models and metadata schema
- Purchase agreement records in D365 SCM
- Dashboards for contract status, compliance, supplier performance

### Manage contracts in Microsoft Syntex (75.30.070.100)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Other; SharePoint
- Menu path: Library > Automate > Power Automate flow; Library > Details pane > Compliance details; Library > New > From template (Content assembly); Library > Share; Library settings > Applied models; SharePoint admin center > Create site (Content center); SharePoint site > New > Document library; Syntex > Content assembly > New template; Syntex > Model gallery > Document processing
- Alt. sequence: 75.30.070.100
- Functional area: Functional areas > Operations > Procurement > Procurement

Manages the lifecycle of supplier contracts from creation to renewal and termination. Supports contract authoring, review, approval, storage, and compliance tracking. Integrates Microsoft Syntex for intelligent document processing and Dynamics 365 SCM for purchase agreement workflows. Scope & Outcomes Covers contract initiation, negotiation, execution, amendment, and renewal. Outcomes include: * Digitally stored, searchable contracts * Validated purchase agreements * Automated compliance checks * Visibility into contract terms, obligations, and expiration timelines Contract Management Model Contract Types * Master Service Agreements (MSA) * Statements of Work (SOW) * Purchase Agreements * Non-Disclosure Agreements (NDA) Contract Attributes * Supplier name, legal entity, tax ID * Contract value, term, renewal clauses * Category alignment, delivery terms * Risk clauses, indemnity, liability limits * Diversity and ESG commitments Microsoft Syntex Capabilities * AI-powered document classification and metadata extraction * Content understanding and compliance tagging * Integration with SharePoint and Teams for collaboration * Pay-as-you-go licensing with Azure Cost Management Dynamics 365 SCM Capabilities
- Purchase agreement workflows for supplier contracts * Integration with third-party CLM systems like Icertis * Support for contract intelligence, clause libraries, and approval routing * Contract status tracking and supplier performance linkage Data Sources * Supplier collaboration portal: contract uploads, metadata entry * ERP: contract records, purchase agreement linkage * Syntex: document processing, classification, compliance tagging * CLM systems: contract lifecycle workflows, amendments * Manual entry: ad hoc contracts, legacy agreements Operating Model * Portal-driven: suppliers submit contracts, metadata, amendments * Syntex automation: extract terms, classify documents, tag compliance * ERP integration: bind contracts to supplier records, enforce purchasing policies * Hybrid: manual review and automated processing for amendments and renewals High-Level Process 1. Initiate Contract Define contract type, scope, and required clauses 2. Author & Review Draft using templates, route for procurement and legal review 3. Approve & Sign Use SAFE limits and authorized signatories per Microsoft policy 4. Store & Tag Upload to SharePoint via Syntex, apply metadata and compliance tags 5. Link to ERP Bind contract to supplier record and purchase agreement in Dynamics 365 SCM 6. Monitor & Renew Track expiration, renewal dates, compliance status 7. Amend & Extend Submit PO amendment requests via MyOrder portal 8. Audit & Report Generate dashboards for contract status, supplier performance, compliance Roles & Responsibilities * Procurement: owns contract templates, reviews, approvals * Legal (CELA): reviews legal terms, amendments * Supplier Onboarding: validates submissions, manages workflows * Finance: verifies payment terms, auditability * Compliance: monitors risk clauses, ESG, diversity commitments Dynamics 365 Support * Vendor Information Management: stores contract metadata * Purchase Agreements: enforce sourcing rules, pricing terms * CLM Integration: supports Icertis and other providers * Syntex: automates document processing, tagging, compliance Deliverables * Contract templates and clause libraries * Configured workflows for review, approval, storage * Syntex classification models and metadata schema
- Purchase agreement records in Dynamics 365 SCM * Dashboards for contract status, compliance, supplier performance

#### Configure Syntex content center and library (75.30.070.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Not applicable
- Products: Other
- Menu path: SharePoint admin center > Create site (Content center); SharePoint site > New > Document library
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Microsoft 365 admin center > Setup > Microsoft Syntex; Ensure Syntex is enabled and a content center/library exists for contracts.

Test cases:

- `75.30.070.100.100.100` Create content center site — From the main menu, navigate to SharePoint admin center > Create site (Content center); Provision a Syntex content center for models/templates.
- `75.30.070.100.100.200` Create contracts library — From the main menu, navigate to SharePoint site > New > Document library; Create a document library with required metadata columns.

#### Build structured contract template (Content assembly) (75.30.070.100.200)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Syntex
- Products: Other
- Menu path: Library > New > From template (Content assembly); Syntex > Content assembly > New template
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Syntex > Content assembly > Create template; Create reusable contract templates with placeholders and rules.

Test cases:

- `75.30.070.100.200.100` Create content assembly template — From the main menu, navigate to Syntex > Content assembly > New template; Add placeholders, default values, and rules; publish template.
- `75.30.070.100.200.200` Generate contract from template — From the main menu, navigate to Library > New > From template (Content assembly); Instantiate a new contract DOCX/PDF with bound metadata.

#### Configure metadata extraction/classification (75.30.070.100.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Syntex
- Products: Other
- Menu path: Library settings > Applied models; Syntex > Model gallery > Document processing
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Syntex > Model gallery > Document processing; Train a model to extract key fields (supplier, term, amount).

Test cases:

- `75.30.070.100.300.100` Train extractor for key fields — From the main menu, navigate to Syntex > Model gallery > Document processing; Label samples and map fields to library columns; publish model.
- `75.30.070.100.300.200` Apply model to contracts library — From the main menu, navigate to Library settings > Applied models; Associate model; validate extracted fields populate columns.

#### Configure approval and retention (75.30.070.100.400)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Not applicable
- Products: Other
- Menu path: Library > Automate > Power Automate flow; Library > Details pane > Compliance details
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Power Automate > Create flow or Microsoft Purview > Records management; Add approval flow and retention/labeling for contracts.

Test cases:

- `75.30.070.100.400.100` Submit contract for approval — From the main menu, navigate to Library > Automate > Power Automate flow; Trigger approval flow; record approver outcome and comments.
- `75.30.070.100.400.200` Apply retention label — From the main menu, navigate to Library > Details pane > Compliance details; Apply a retention label/policy to the contract.

#### Secure and share contract (75.30.070.100.500)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: Not applicable
- Products: Other
- Menu path: Library > Share
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Library > Manage access / Share; Set permissions; share with stakeholders (view/edit).

Test cases:

- `75.30.070.100.500.100` Share contract with vendor team — From the main menu, navigate to Library > Share; Grant limited external/shared access per policy.

### Create a purchase agreement in Dynamics 365 Supply Chain Management (75.30.070.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase agreements > All purchase agreements; Procurement and sourcing > Setup > Agreements > Classifications; Procurement and sourcing > Setup > Procurement workflows
- Functional area: Functional areas > Operations > Procurement > Procurement

Create a purchase agreement in Dynamics 365 Supply Chain Management. Sometimes referred to "blanket agreements", purchase agreements can apply to a specific quantity of a product, a specific currency amount of a product, or a specific currency amount of the products in a procurement category. The prices and discounts of the purchase agreement override the prices and discounts that are specified in any trade agreements that exist.

#### Configure purchase agreement classifications and policies (75.30.070.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Agreements > Classifications; Procurement and sourcing > Setup > Procurement workflows
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-agreements

From the main menu, navigate to Procurement and sourcing > Setup > Agreements > Classifications; Set classifications and any approval workflow/policy used for agreements.

Test cases:

- `75.30.070.200.100.100` Create purchase agreement classification — From the main menu, navigate to Procurement and sourcing > Setup > Agreements > Classifications; Click New to create a new classification; Enter details and click Save.
- `75.30.070.200.100.200` Enable approval workflow (optional) — From the main menu, navigate to Procurement and sourcing > Setup > Procurement workflows; Activate workflow for agreement approval as needed.

#### Create purchase agreement header (75.30.070.200.200)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase agreements > All purchase agreements
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-agreements

From the main menu, navigate to Procurement and sourcing > Purchase agreements > All purchase agreements; Click New to create a new agreement; Enter header details and click Save.

Test cases:

- `75.30.070.200.200.100` Create purchase agreement header — From the main menu, navigate to Procurement and sourcing > Purchase agreements > All purchase agreements; Click New to create a new agreement; Enter header details and click Save.

#### Add agreement lines and commitment types (75.30.070.200.225)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase agreements > All purchase agreements
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-agreements

From the main menu, navigate to Procurement and sourcing > Purchase agreements > All purchase agreements; Add lines for products or categories; select commitment type (value/quantity).

Test cases:

- `75.30.070.200.225.100` Add product line (quantity commitment) — From the main menu, navigate to Procurement and sourcing > Purchase agreements > All purchase agreements; Add item line with quantity commitment and unit price.
- `75.30.070.200.225.200` Add category line (value commitment) — From the main menu, navigate to Procurement and sourcing > Purchase agreements > All purchase agreements; Add procurement category line with value commitment.

#### Set pricing, discounts, and validity (75.30.070.200.300)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase agreements > All purchase agreements
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-agreements

From the main menu, navigate to Procurement and sourcing > Purchase agreements > All purchase agreements; Define prices/discounts and effective dates/tolerances.

Test cases:

- `75.30.070.200.300.100` Set line price and effective dates — From the main menu, navigate to Procurement and sourcing > Purchase agreements > All purchase agreements; Enter price and validity for a line; verify amount/qty remaining.
- `75.30.070.200.300.200` Add discount to agreement line — From the main menu, navigate to Procurement and sourcing > Purchase agreements > All purchase agreements; Add discount or trade agreement reference if used.

#### Activate and release order lines (75.30.070.200.375)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase agreements > All purchase agreements
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-agreements

From the main menu, navigate to Procurement and sourcing > Purchase agreements > All purchase agreements; Activate agreement and release order lines to POs.

Test cases:

- `75.30.070.200.375.200` Release order lines to PO — From the main menu, navigate to Procurement and sourcing > Purchase agreements > All purchase agreements; Release lines and create linked purchase orders.
- `75.30.070.200.375.400` Activate purchase agreement — From the main menu, navigate to Procurement and sourcing > Purchase agreements > All purchase agreements; Activate and confirm the agreement is usable.

#### Track fulfillment and compliance (75.30.070.200.450)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase agreements > All purchase agreements
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-agreements

From the main menu, navigate to Procurement and sourcing > Purchase agreements > All purchase agreements; Monitor remaining commitments, utilization, and expirations.

Test cases:

- `75.30.070.200.450.100` Review agreement utilization — From the main menu, navigate to Procurement and sourcing > Purchase agreements > All purchase agreements; Open Statistics to check % fulfilled and remaining value/qty.
- `75.30.070.200.450.200` Close or cancel agreement — From the main menu, navigate to Procurement and sourcing > Purchase agreements > All purchase agreements; Close/cancel agreement at end of term or per policy.

## Manage supplier pricing (75.30.080.000)

- Work item type: Process
- Type: Master data
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.2.2.4 Manage contracts
- Functional area: Business process catalog > Source to pay

This process governs the setup, maintenance, and optimization of supplier pricing across the lifecycle—from onboarding through active engagement. It includes default pricing, manual and automated updates, integration with external systems, discounting mechanisms, vendor-specific pricing via trade agreements, vendor group pricing, and rebate programs.

SCOPE & OUTCOMES

Scope

- Default and negotiated pricing
- Manual and automated price updates
- Integration with pricing APIs and external systems
- Vendor-specific and group-based pricing
- Rebate and incentive programs

Outcomes

- Accurate, current pricing across vendors and categories
- Enforced pricing policies and trade agreements
- Visibility into discounts, rebates, and pricing trends
- Optimized procurement spend and compliance

PRICING MANAGEMENT MODEL

Default Pricing

- Base price setup per item or service
- Used when no trade agreement or discount applies

Manual & Automated Updates

- Manual entry via ERP or supplier portal
- Automated updates via APIs or integrations
- Effective date ranges, currency, and unit price tracking

Trade Agreements

- Vendor-specific pricing rules
- Quantity-based discounts, tiered pricing
- Binding agreements linked to approved vendor lists

Vendor Groups

- Shared pricing across vendor classifications
- Category-level pricing enforcement

Rebate Programs

- Structured rebate agreements configured in Dynamics 365
- Eligibility criteria, approval workflows
- Performance-based incentives and retrospective discounts

Discounting & Promotions

- Negotiated discounts applied to unit price
- Tracked via authenticated APIs and SCM workflows

DATA SOURCES

- ERP: Vendor master data, trade agreements, pricing records
- Supplier Portal: Self-service updates, rebate submissions
- Pricing APIs: Real-time price retrieval, discount validation
- CLM Systems: Contract-linked pricing terms
- Rebate Modules: Incentive tracking and analysis

OPERATING MODEL

- Portal-driven: Suppliers maintain pricing profiles, submit rebate claims
- ERP-integrated: Procurement teams manage trade agreements, pricing rules
- Hybrid: Combines manual oversight with automated updates and validations

HIGH-LEVEL PROCESS

- 1. Define Pricing Strategy

- Set default prices, discount tiers, rebate eligibility

- 2. Configure Pricing Records

- Create trade agreements, vendor group pricing

- 3. Enable Supplier Portal

- Publish pricing templates, rebate forms

- 4. Collect & Validate Pricing Data

- Intake from portal, APIs, manual entry

- 5. Apply Pricing Rules

- Enforce trade agreements, discount thresholds

- 6. Monitor & Adjust

- Track price variance, rebate performance

- 7. Audit & Report

- Generate spend analytics, rebate dashboards

ROLES & RESPONSIBILITIES

- Procurement: Owns pricing strategy, trade agreements
- Finance/AP: Validates pricing, rebates, audit trails
- Supplier Onboarding: Ensures pricing setup during onboarding
- Business Stakeholders: Provide input on pricing fit and performance

DYNAMICS 365 SUPPORT

- Vendor Information Management: Pricing fields, trade agreements
- Supplier Collaboration Portal: Price updates, rebate submissions
- SCM: Purchase agreement workflows, pricing enforcement
- Analytics: Power BI dashboards for pricing trends, rebate performance

DELIVERABLES

- Configured pricing records and trade agreements
- Rebate program setup and approval workflows
- Pricing dashboards and spend analytics
- Audit logs and compliance reports

### Manage default purchase prices in Dynamics 365 Supply Chain Management (75.30.080.100)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Procurement and sourcing parameters; Product information management > Released products
- Menu item: &mi=Display:SrmParameters
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/finance/public-sector/accounts-payable-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/landed-cost-procurement-parameters; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/supplier-requested-confirmed-dates

#### Maintain default purchase prices (75.30.080.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Procurement and sourcing parameters; Product information management > Released products
- Menu item: &mi=Display:SrmParameters
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/finance/public-sector/accounts-payable-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/landed-cost-procurement-parameters; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/supplier-requested-confirmed-dates

From the main menu, navigate to Product information management > Released products; Select the product; Manage default purchase prices as needed; Click Save.

Test cases:

- `75.30.080.100.100.100` Define default purchase price — From the main menu, navigate to Product information management > Released products; Select the product; Open Purchase FastTab; Enter the default purchase price and click Save.
- `75.30.080.100.100.200` Update default purchase price manually — From the main menu, navigate to Product information management > Released products; Select the product; Open Purchase FastTab; Edit the default purchase price and click Save.
- `75.30.080.100.100.300` Enable auto-update from last purchase price — From the main menu, navigate to Procurement and sourcing > Setup > Procurement and sourcing parameters; Enable auto-update from last purchase price as required; Click Save.

#### Inspect GUPVendPriceAdm configuration (75.30.080.100.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Menu item: GUPVendPriceAdm
- Functional area: Functional areas > Operations > Item management > Product information management

Actual vendor-list-price scope and lines; do not substitute a trade-agreement journal or marketing campaign. Static-declared inspection only; runtime visibility, extensions, dynamic controls and gates are not certified. No mutation, secret retrieval or represented business operation.

Test cases:

- `75.30.080.100.110.100` Inspect vendor-list-price header scope and validity — Static-declared inspection only; runtime visibility, extensions, dynamic controls and gates are not certified. No mutation, secret retrieval or represented business operation.  Inputs: [ { "name": "existingRecordIdentity", "requirement": "Use JournalNum for header and JournalNum + LineNum for lines, with explicit company context.", "source": "explicit operator request or independently retained existing-record identity; no fabricated default" } ]  Source restrictions: [ "Source recovery remains in progress; absence from retained archives is not a terminal unsupported decision.", "Evidence and proposed inspection steps confer no permission to query, open, execute, publish or mutate a business system.", "No Save/Create/Update/Delete operation is inferred from edit flags, datasource permissions or New/Delete buttons.", "Static declared controls and types are not proof of current runtime visibility, availability, native permissions or persistence.", "No source execution/publication status, catalog lifecycle or current Skill metadata is changed by this handoff.", "Static declarations only; not live UI, current server metadata or execution authority.", "Omitted properties remain unknown; SDK defaults and runtime changes are not inferred.", "Extension declarations/modifications are retained, not composed into effective runtime metadata.", "Table and EDT inheritance is retained, not flattened into required/manual-entry fields.", "Methods are hashed, not interpreted; dynamic controls, feature/security/company gates remain unverified.", "Auto-generated field-group controls, parts and entity/Office registration need separate closure review.", "UI fields, commands, affordances, manual notes and prior capture evidence are not replaced.", "Original method Source bodies were reduced to hashes by aot_pilot.py; action implementation and dialog continuations are not retained.", "Proposed READ operations below are static-grounded authoring candidates, not executed or runtime-certified operations." ]  Prohibited actions: ["GUPVendPriceAdmAdjust", "GUPVendPriceAdmAdjustPrice", "GUPVendPriceAdmSmartRound", "PriceDiscAdmSmartRoundRules", "EnableDisable", "GUPVendPriceAdmTableCopy", "NewLine", "DeleteLine", "GUPVendPriceAdmCopy", "GUPVendPriceAdmCopyLine", "ButtonLineInventory", "InventDimParmFixed"]
- `75.30.080.100.110.110` Inspect vendor-list-price line identity, price and currency — Static-declared inspection only; runtime visibility, extensions, dynamic controls and gates are not certified. No mutation, secret retrieval or represented business operation.  Inputs: [ { "name": "existingRecordIdentity", "requirement": "Use JournalNum for header and JournalNum + LineNum for lines, with explicit company context.", "source": "explicit operator request or independently retained existing-record identity; no fabricated default" } ]  Source restrictions: [ "Source recovery remains in progress; absence from retained archives is not a terminal unsupported decision.", "Evidence and proposed inspection steps confer no permission to query, open, execute, publish or mutate a business system.", "No Save/Create/Update/Delete operation is inferred from edit flags, datasource permissions or New/Delete buttons.", "Static declared controls and types are not proof of current runtime visibility, availability, native permissions or persistence.", "No source execution/publication status, catalog lifecycle or current Skill metadata is changed by this handoff.", "Static declarations only; not live UI, current server metadata or execution authority.", "Omitted properties remain unknown; SDK defaults and runtime changes are not inferred.", "Extension declarations/modifications are retained, not composed into effective runtime metadata.", "Table and EDT inheritance is retained, not flattened into required/manual-entry fields.", "Methods are hashed, not interpreted; dynamic controls, feature/security/company gates remain unverified.", "Auto-generated field-group controls, parts and entity/Office registration need separate closure review.", "UI fields, commands, affordances, manual notes and prior capture evidence are not replaced.", "Original method Source bodies were reduced to hashes by aot_pilot.py; action implementation and dialog continuations are not retained.", "Proposed READ operations below are static-grounded authoring candidates, not executed or runtime-certified operations." ]  Prohibited actions: ["GUPVendPriceAdmAdjust", "GUPVendPriceAdmAdjustPrice", "GUPVendPriceAdmSmartRound", "PriceDiscAdmSmartRoundRules", "EnableDisable", "GUPVendPriceAdmTableCopy", "NewLine", "DeleteLine", "GUPVendPriceAdmCopy", "GUPVendPriceAdmCopyLine", "ButtonLineInventory", "InventDimParmFixed"]

### Define default purchase prices in Dynamics 365 Business Central (75.30.080.101)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

Define default purchase prices in Dynamics 365. Dynamics 365 "default purchase prices" refer to the pre-set price that automatically populates on a purchase order when creating a new line for an item. This is typically defined on the item master record within the "Released product" page allowing you to specify a base purchase price that will be used as the default unless overridden by a purchase trade agreement or manually on the purchase order itself.

### Update default purchase prices manually in Dynamics 365 Supply Chain Management (75.30.080.110)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.30.080.100
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

Dynamics 365 "default purchase prices" refer to the pre-set price that automatically populates on a purchase order when creating a new line for an item. This is typically defined on the item master record within the "Released product" page allowing you to specify a base purchase price that will be used as the default unless overridden by a purchase trade agreement or manually on the purchase order itself.

It is possible to manually update default purchase prices based on the last purchase price.

### Update default purchase prices manually in Dynamics 365 Business Central (75.30.080.111)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

Dynamics 365 "default purchase prices" refer to the pre-set price that automatically populates on a purchase order when creating a new line for an item. This is typically defined on the item master record within the "Released product" page allowing you to specify a base purchase price that will be used as the default unless overridden by a purchase trade agreement or manually on the purchase order itself. It is possible to manually update default purchase prices based on the last purchase price.

### Update default purchase prices automatically from the last purchase price in Dynamics 365 Supply Chain Management (75.30.080.120)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.30.080.100
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

Dynamics 365 "default purchase prices" refer to the pre-set price that automatically populates on a purchase order when creating a new line for an item. This is typically defined on the item master record within the "Released product" page allowing you to specify a base purchase price that will be used as the default unless overridden by a purchase trade agreement or manually on the purchase order itself.

It is possible to update default purchase prices automatically from the last purchase price.

### Update default purchase prices automatically from the last purchase price in Dynamics 365 Business Central (75.30.080.121)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

Dynamics 365 "default purchase prices" refer to the pre-set price that automatically populates on a purchase order when creating a new line for an item. This is typically defined on the item master record within the "Released product" page allowing you to specify a base purchase price that will be used as the default unless overridden by a purchase trade agreement or manually on the purchase order itself. It is possible to update default purchase prices automatically from the last purchase price.

### Manage vendor-specific pricing using trade agreements in Dynamics 365 Supply Chain Management (75.30.080.200)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Price/discount agreements
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

Setup purchase prices and discounts (Line discounts, Multiline discounts & Total discounts) for the item, customer and Vendor combinations.  Once price and discount rules are set up in the trade agreements, the valid prices and/or discounts are fetched and applied to purchase orders.  This procedure demonstrates how to create a trade agreement for purchase prices that you've agreed to with a specific vendor.

#### Maintain vendor-specific purchase prices (75.30.080.200.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Price/discount agreements
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

From the main menu, navigate to Procurement and sourcing > Price/discount agreements; Use trade agreement journals to manage vendor-specific prices; Click Save.

Test cases:

- `75.30.080.200.100.100` Create trade agreement journal for vendor — From the main menu, navigate to Procurement and sourcing > Price/discount agreements; Click New to create a journal; Add vendor-specific price lines and click Save.
- `75.30.080.200.100.200` Add price line for vendor — From the main menu, navigate to Procurement and sourcing > Price/discount agreements; Add item, price, currency, and effective dates for the vendor; Click Save.
- `75.30.080.200.100.300` Update vendor price line — From the main menu, navigate to Procurement and sourcing > Price/discount agreements; Modify price or validity dates on an existing line; Click Save.
- `75.30.080.200.100.400` Delete vendor price line — From the main menu, navigate to Procurement and sourcing > Price/discount agreements; Remove a price line from the journal; Click Save.
- `75.30.080.200.100.500` Post trade agreement journal — From the main menu, navigate to Procurement and sourcing > Price/discount agreements; Post the journal to activate prices.

#### Configure purchase price and discount activation in Dynamics 365 Supply Chain Management (75.30.080.200.200)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Prices and discounts > Activate price/discount
- Menu item: &mi=Display:PriceDiscActivation_Purch
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

Configure company-specific purchase trade-agreement search scope independently for Price, Line discount, Multiline discount and Total discount. Preserve the existing Price procedure and use the domain-specific continuation for each supplied discount relationship. Line discounts support nine combinations; multiline discounts support six group/all-item combinations, not a specific-item combination; total discounts support three all-item combinations. Amounts, dates, quantities and precedence testing remain in their agreement/transaction procedures.

Test cases:

- `75.30.080.200.200.100` Set purchase price activation relationships — Open Procurement and sourcing > Setup > Prices and discounts > Activate price/discount using PriceDiscActivation_Purch. On Price, read current Activate item/vendor, Activate item/all vendors and Activate item/price group. Set only caller-supplied switches to their approved Boolean values, leave unsupplied switches unchanged, and select Save. Do not infer controls on other discount tabs or run a purchase/pricing transaction.
- `75.30.080.200.200.200` Set purchase line discount activation relationships — In the exact current-company Activate price/discount page, review the Line discount relationship matrix. Set only explicitly supplied Boolean policy choices, including false; omission retains the before-image. Save once and independently reopen the same company/tab to compare each supplied relationship. Do not edit the Price or other discount domains, create agreements, post documents or assert calculated purchase results.
- `75.30.080.200.200.300` Set purchase multiline discount activation relationships — In the exact current-company Activate price/discount page, review the Multiline discount relationship matrix. Set only explicitly supplied Boolean policy choices, including false; omission retains the before-image. Save once and independently reopen the same company/tab to compare each supplied relationship. Do not edit the Price or other discount domains, create agreements, post documents or assert calculated purchase results.
- `75.30.080.200.200.400` Set purchase total discount activation relationships — In the exact current-company Activate price/discount page, review the Total discount relationship matrix. Set only explicitly supplied Boolean policy choices, including false; omission retains the before-image. Save once and independently reopen the same company/tab to compare each supplied relationship. Do not edit the Price or other discount domains, create agreements, post documents or assert calculated purchase results.

#### Create and configure trade agreement journal names in Dynamics 365 Supply Chain Management (75.30.080.200.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Prices and discounts > Trade agreement journal names
- Menu item: &mi=Display:PriceDiscAdmName_Purch
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

Create and configure trade agreement journal names using only the captured setup grid controls. During discovery, ask how Relation, Name, and Description should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Relation, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `75.30.080.200.300.100` Create a trade agreement journal name — Use only the captured controls and stop at the stated evidence boundary.

### Set purchases prices for specific vendors using trade agreements in Dynamics 365 Business Central (75.30.080.201)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

Setup purchase prices and discounts (Line discounts, Multiline discounts & Total discounts) for the item, customer and Vendor combinations.  Once price and discount rules are set up in the trade agreements, the valid prices and/or discounts are fetched and applied to purchase orders.  This procedure demonstrates how to create a trade agreement for purchase prices that you've agreed to with a specific vendor.

### Update purchases prices for specific vendors using trade agreements in Dynamics 365 Supply Chain Management (75.30.080.210)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.30.080.100
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

Update purchase prices and discounts (Line discounts, Multiline discounts & Total discounts) for the item, customer and Vendor combinations.  Once price and discount rules are set up in the trade agreements, the valid prices and/or discounts are fetched and applied to purchase orders.

This procedure demonstrates how to update a trade agreement for purchase prices that you've agreed to with a specific vendor.

### Update purchases prices for specific vendors using trade agreements in Dynamics 365 Business Central (75.30.080.211)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

Update purchase prices and discounts (Line discounts, Multiline discounts & Total discounts) for the item, customer and Vendor combinations.  Once price and discount rules are set up in the trade agreements, the valid prices and/or discounts are fetched and applied to purchase orders.  This procedure demonstrates how to update a trade agreement for purchase prices that you've agreed to with a specific vendor.

### Manage vendor group pricing using trade agreements in Dynamics 365 Supply Chain Management (75.30.080.300)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Price/discount agreements
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

Setup purchase prices and discounts (Line discounts, Multiline discounts & Total discounts) for the item and Vendor Group combinations.  Once price and discount rules are set up in the trade agreements, the valid prices and/or discounts are fetched and applied to purchase orders.  This procedure demonstrates how to create a trade agreement for purchase prices that you've agreed to with a group of vendors.

#### Maintain vendor group purchase prices (75.30.080.300.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Price/discount agreements
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

From the main menu, navigate to Procurement and sourcing > Price/discount agreements; Use trade agreement journals for vendor group pricing; Click Save.

Test cases:

- `75.30.080.300.100.100` Create trade agreement journal for vendor group — From the main menu, navigate to Procurement and sourcing > Price/discount agreements; Click New to create a journal; Select vendor group as relation; Click Save.
- `75.30.080.300.100.200` Add price line for vendor group — From the main menu, navigate to Procurement and sourcing > Price/discount agreements; Add item, price, and validity for vendor group; Click Save.
- `75.30.080.300.100.300` Update vendor group price line — From the main menu, navigate to Procurement and sourcing > Price/discount agreements; Modify price or validity dates; Click Save.
- `75.30.080.300.100.400` Delete vendor group price line — From the main menu, navigate to Procurement and sourcing > Price/discount agreements; Remove a price line from the journal; Click Save.
- `75.30.080.300.100.500` Post trade agreement journal — From the main menu, navigate to Procurement and sourcing > Price/discount agreements; Post the journal to activate prices.

#### Create and configure a vendor list price group in Dynamics 365 Supply Chain Management (75.30.080.300.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Pricing management
- Products: Supply Chain Management
- Menu path: Pricing management > Setup > Vendor list price groups > Vendor list price groups
- Menu item: &mi=Display:GUPVendPriceGroup
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

Create a vendor list price group using only the captured New, Vendor list price groups, Description, and Save controls. During discovery, ask how Description and Vendor list price groups should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Description, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `75.30.080.300.200.100` Create a vendor list price group — Use the captured create controls and stop after Save.

#### Create and configure vendor price/discount group in Dynamics 365 Finance and Operations (75.30.080.300.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Prices and discounts > Price/discount groups > Vendor price/discount groups
- Menu item: PriceDiscGroup_Vend
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

Use the cached Vendor price/discount groups surface to create and configure vendor price/discount group in Dynamics 365 Finance and Operations. Stay within profile-confirmed controls and stop at uncaptured dialog boundaries.

Test cases:

- `75.30.080.300.310.100` Create vendor price/discount group — Perform the profile-supported objective: Create vendor price/discount group. Do not infer any continuation beyond controls captured in the cached profile.
- `75.30.080.300.310.200` View vendor price/discount group — Perform the profile-supported objective: View vendor price/discount group. Do not infer any continuation beyond controls captured in the cached profile.
- `75.30.080.300.310.300` Delete vendor price/discount group — Perform the profile-supported objective: Delete vendor price/discount group. Do not infer any continuation beyond controls captured in the cached profile.

### Set purchase prices for groups of vendors using trade agreements in Dynamics 365 Business Central (75.30.080.301)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

Setup purchase prices and discounts (Line discounts, Multiline discounts & Total discounts) for the item and Vendor Group combinations.  Once price and discount rules are set up in the trade agreements, the valid prices and/or discounts are fetched and applied to purchase orders.  This procedure demonstrates how to create a trade agreement for purchase prices that you've agreed to with a group of vendors.

### Update purchase prices for groups of vendors using trade agreements in Dynamics 365 Supply Chain Management (75.30.080.310)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.30.080.100
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

Update purchase prices and discounts (Line discounts, Multiline discounts & Total discounts) for the item, customer and Vendor combinations.  Once price and discount rules are set up in the trade agreements, the valid prices and/or discounts are fetched and applied to purchase orders.

This procedure demonstrates how to update a trade agreement for purchase prices that you've agreed to with a group of vendors.

### Update purchase prices for groups of vendors using trade agreements in Dynamics 365 Business Central (75.30.080.311)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

Update purchase prices and discounts (Line discounts, Multiline discounts & Total discounts) for the item, customer and Vendor combinations.  Once price and discount rules are set up in the trade agreements, the valid prices and/or discounts are fetched and applied to purchase orders.  This procedure demonstrates how to update a trade agreement for purchase prices that you've agreed to with a group of vendors.

### Manage vendor-specific discounts in Dynamics 365 Supply Chain Management (75.30.080.400)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Price/discount agreements
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

Define discounts for vendors in Dynamics 365 Supply Chain Management Update purchase prices and discounts (Line discounts, Multiline discounts & Total discounts) for the item, customer and Vendor combinations.  Once price and discount rules are set up in the trade agreements, the valid prices and/or discounts are fetched and applied to purchase orders.  This procedure demonstrates how to update a trade agreement for purchase prices that you've agreed to with a specific vendor.

#### Maintain vendor-specific discounts (75.30.080.400.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Price/discount agreements
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

From the main menu, navigate to Procurement and sourcing > Price/discount agreements; Use trade agreement journals to manage vendor-specific discounts; Click Save.

Test cases:

- `75.30.080.400.100.100` Create discount journal for vendor — From the main menu, navigate to Procurement and sourcing > Price/discount agreements; Click New to create a journal; Add vendor discount lines and click Save.
- `75.30.080.400.100.200` Add discount line for vendor — From the main menu, navigate to Procurement and sourcing > Price/discount agreements; Add discount %, amount, and validity dates for the vendor; Click Save.
- `75.30.080.400.100.300` Update vendor discount line — From the main menu, navigate to Procurement and sourcing > Price/discount agreements; Modify discount or validity dates; Click Save.
- `75.30.080.400.100.400` Delete vendor discount line — From the main menu, navigate to Procurement and sourcing > Price/discount agreements; Remove a discount line from the journal; Click Save.
- `75.30.080.400.100.500` Post discount journal — From the main menu, navigate to Procurement and sourcing > Price/discount agreements; Post the journal to activate discounts.

### Define discounts for vendors in Dynamics 365 Business Central (75.30.080.401)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

Define discounts for vendors in Dynamics 365 Supply Chain Management Update purchase prices and discounts (Line discounts, Multiline discounts & Total discounts) for the item, customer and Vendor combinations.  Once price and discount rules are set up in the trade agreements, the valid prices and/or discounts are fetched and applied to purchase orders.  This procedure demonstrates how to update a trade agreement for purchase prices that you've agreed to with a specific vendor.

### Update discounts for vendors in Dynamics 365 Supply Chain Management (75.30.080.410)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.30.080.400
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

Update purchase prices and discounts (Line discounts, Multiline discounts & Total discounts) for the item, customer and Vendor combinations.  Once price and discount rules are set up in the trade agreements, the valid prices and/or discounts are fetched and applied to purchase orders.

This procedure demonstrates how to update a trade agreement for purchase prices that you've agreed to with a specific vendor.

### Update discounts for vendors in Dynamics 365 Business Central (75.30.080.411)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

Update purchase prices and discounts (Line discounts, Multiline discounts & Total discounts) for the item, customer and Vendor combinations.  Once price and discount rules are set up in the trade agreements, the valid prices and/or discounts are fetched and applied to purchase orders.  This procedure demonstrates how to update a trade agreement for purchase prices that you've agreed to with a specific vendor.

### Manage vendor group discounts in Dynamics 365 Supply Chain Management (75.30.080.500)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Price/discount agreements
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

Setup purchase prices and discounts (Line discounts, Multiline discounts & Total discounts) for the item and Vendor Group combinations.  Once price and discount rules are set up in the trade agreements, the valid prices and/or discounts are fetched and applied to purchase orders.  This procedure demonstrates how to create a trade agreement for purchase prices that you've agreed to with a group of vendors.

#### Maintain vendor group discounts (75.30.080.500.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Price/discount agreements
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

From the main menu, navigate to Procurement and sourcing > Price/discount agreements; Use trade agreement journals for vendor group discounts; Click Save.

Test cases:

- `75.30.080.500.100.100` Create discount journal for vendor group — From the main menu, navigate to Procurement and sourcing > Price/discount agreements; Click New to create a journal; Select vendor group as relation; Click Save.
- `75.30.080.500.100.200` Add discount line for vendor group — From the main menu, navigate to Procurement and sourcing > Price/discount agreements; Add discount %, amount, and validity dates for vendor group; Click Save.
- `75.30.080.500.100.300` Update vendor group discount line — From the main menu, navigate to Procurement and sourcing > Price/discount agreements; Modify discount or validity dates; Click Save.
- `75.30.080.500.100.400` Delete vendor group discount line — From the main menu, navigate to Procurement and sourcing > Price/discount agreements; Remove a discount line from the journal; Click Save.
- `75.30.080.500.100.500` Post discount journal — From the main menu, navigate to Procurement and sourcing > Price/discount agreements; Post the journal to activate discounts.

### Define discounts for groups of vendors in Dynamics 365 Business Central (75.30.080.501)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

Setup purchase prices and discounts (Line discounts, Multiline discounts & Total discounts) for the item and Vendor Group combinations.  Once price and discount rules are set up in the trade agreements, the valid prices and/or discounts are fetched and applied to purchase orders.  This procedure demonstrates how to create a trade agreement for purchase prices that you've agreed to with a group of vendors.

### Updates discounts for groups of vendors in Dynamics 365 Supply Chain Management (75.30.080.510)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.30.080.400
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

Update purchase prices and discounts (Line discounts, Multiline discounts & Total discounts) for the item, customer and Vendor combinations.  Once price and discount rules are set up in the trade agreements, the valid prices and/or discounts are fetched and applied to purchase orders.

This procedure demonstrates how to update a trade agreement for purchase prices that you've agreed to with a group of vendors.

### Updates discounts for groups of vendors in Dynamics 365 Business Central (75.30.080.511)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

Update purchase prices and discounts (Line discounts, Multiline discounts & Total discounts) for the item, customer and Vendor combinations.  Once price and discount rules are set up in the trade agreements, the valid prices and/or discounts are fetched and applied to purchase orders.  This procedure demonstrates how to update a trade agreement for purchase prices that you've agreed to with a group of vendors.

### Manage vendor rebate programs in Dynamics 365 Supply Chain Management (75.30.080.600)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Rebate agreements; Procurement and sourcing > Setup > Rebate management parameters
- Menu item: $mi=TAMRebateParameters
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

Define vendor rebate programs Vendor rebates help companies better manage their supplier rebate programs by automating tasks that are required in order to administer, track, and claim rebates that are earned. * Review details of a rebate agreement. * Identify orders that qualify for rebates, and generate rebate claims. * Review and approve claims.

#### Configure rebate management parameters (75.30.080.600.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Rebate management parameters
- Menu item: $mi=TAMRebateParameters
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates
- References: https://learn.microsoft.com/dynamics365/supply-chain/rebate-management/rebate-management-overview

From the main menu, navigate to Procurement and sourcing > Setup > Rebate management parameters; Enable rebate management and set defaults; Click Save.

Test cases:

- `75.30.080.600.100.100` Enable rebate management — From the main menu, navigate to Procurement and sourcing > Setup > Rebate management parameters; Turn on rebate management and configure defaults; Click Save.

#### Create and configure vendor rebate agreement in Dynamics 365 Supply Chain Management (75.30.080.600.110)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Vendor rebates > Rebate agreements
- Menu item: TAMVendRebateAgreements
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

Use the cached Vendor rebate agreements setup surface to create and maintain this configuration using only profiled controls and stop at uninspected action boundaries.

Test cases:

- `75.30.080.600.110.100` Create vendor rebate agreement — Perform the profile-supported operation "Create vendor rebate agreement" for Vendor rebate agreements from the cached TAMVendRebateAgreements surface; do not infer continuation beyond captured controls.
- `75.30.080.600.110.200` Validation — Perform the profile-supported operation "Validation" for Vendor rebate agreements from the cached TAMVendRebateAgreements surface; do not infer continuation beyond captured controls.
- `75.30.080.600.110.300` Display dimensions — Perform the profile-supported operation "Display dimensions" for Vendor rebate agreements from the cached TAMVendRebateAgreements surface; do not infer continuation beyond captured controls.
- `75.30.080.600.110.400` Delete vendor rebate agreement — Perform the profile-supported operation "Delete vendor rebate agreement" for Vendor rebate agreements from the cached TAMVendRebateAgreements surface; do not infer continuation beyond captured controls.

#### Create and configure rebate management parameter in Dynamics 365 Supply Chain Management (75.30.080.600.120)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Rebate management
- Products: Supply Chain Management
- Menu path: Rebate management > Setup > Rebate management parameters
- Menu item: TAMRebateParameters
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

Use the cached Rebate management parameters setup surface to create and maintain this configuration using only profiled controls and stop at uninspected action boundaries.

Test cases:

- `75.30.080.600.120.100` View rebate management parameter — Perform the profile-supported operation "View rebate management parameter" for Rebate management parameters from the cached TAMRebateParameters surface; do not infer continuation beyond captured controls.
- `75.30.080.600.120.200` Open in Microsoft Office — Perform the profile-supported operation "Open in Microsoft Office" for Rebate management parameters from the cached TAMRebateParameters surface; do not infer continuation beyond captured controls.

#### Create vendor rebate agreement (75.30.080.600.150)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Rebate agreements
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

From the main menu, navigate to Procurement and sourcing > Rebate agreements; Define rebate agreement header and lines; Click Save.

Test cases:

- `75.30.080.600.150.100` Create rebate agreement header — From the main menu, navigate to Procurement and sourcing > Rebate agreements; Click New to create a new rebate agreement; Enter header details and click Save.
- `75.30.080.600.150.200` Add rebate agreement line — From the main menu, navigate to Procurement and sourcing > Rebate agreements; Add item/category, rebate %, and thresholds; Click Save.
- `75.30.080.600.150.300` Update rebate agreement line — From the main menu, navigate to Procurement and sourcing > Rebate agreements; Modify rebate % or validity dates; Click Save.
- `75.30.080.600.150.400` Delete rebate agreement line — From the main menu, navigate to Procurement and sourcing > Rebate agreements; Remove a rebate line from the agreement; Click Save.

#### Approve and activate rebate agreement (75.30.080.600.275)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Rebate agreements
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates
- References: https://learn.microsoft.com/dynamics365/supply-chain/rebate-management/rebate-management-overview

From the main menu, navigate to Procurement and sourcing > Rebate agreements; Submit for approval and activate for use.

Test cases:

- `75.30.080.600.275.100` Submit rebate agreement for approval — From the main menu, navigate to Procurement and sourcing > Rebate agreements; Send agreement to workflow for approval.
- `75.30.080.600.275.200` Activate rebate agreement — From the main menu, navigate to Procurement and sourcing > Rebate agreements; Activate agreement after approval.

#### Create and configure a rebate program type in Dynamics 365 Supply Chain Management (75.30.080.600.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Vendor rebates > Rebate program types
- Menu item: &mi=Display:TAMVendRebateProgram
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

Create a rebate program type using only the captured New, Rebate program ID, Description, Default accrual account, Default expense account, and Save controls. During discovery, ask how Default accrual account, Default expense account, and Description should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Default accrual account, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `75.30.080.600.300.100` Create a rebate program type — Use the captured create controls and stop after Save.
