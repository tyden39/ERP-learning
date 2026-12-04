# Manage contracts (35.20.000.000)

End-to-end process: **Contract to compliance** (35.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 10 - New
- Products: Copilot Cowork; SharePoint
- APQC: 12.4.9 Negotiate and document agreements/contracts
- Functional area: Business process catalog > Contract to compliance
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins
https://learn.microsoft.com/microsoft-365/documentprocessing/esignature-overview
https://learn.microsoft.com/microsoft-365/documentprocessing/esignature-send-requests
https://learn.microsoft.com/microsoft-365/documentprocessing/autofill-overview
https://learn.microsoft.com/sharepoint/copilot-in-sharepoint-create-autofill-columns

Manage contracts covers the full contract lifecycle from the business request to the end of the agreement. It includes capturing requests, drafting, reviewing, and negotiating agreements, executing them with the right approvals and signatures, maintaining contract records, tracking obligations, amending, renewing, or terminating agreements, and analyzing contract portfolios.


## Capture contract requests (35.20.100.000)

- Work item type: Process
- Type: Transactional
- Status: 10 - New
- APQC: 12.4.9 Negotiate and document agreements/contracts
- Functional area: Business process catalog > Contract to compliance

Capture contract requests covers receiving and qualifying the business's requests for new agreements or amendments. Requesters provide the counterparty, agreement type, value, term, deadline, and any non-standard terms, and legal or contract managers triage each request to the right template, reviewer, and priority.

## Draft agreements (35.20.200.000)

- Work item type: Process
- Type: Transactional
- Status: 10 - New
- Products: Copilot Cowork
- APQC: 12.4.9 Negotiate and document agreements/contracts
- Functional area: Business process catalog > Contract to compliance
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins

Draft agreements covers creating a new agreement from a template, a precedent, or terms the parties have already agreed. Legal teams produce a first draft that reflects the business deal and the organization's standard positions, with scenarios such as drafting from a precedent with Legal for Cowork.

### Draft an agreement from a precedent with Legal for Cowork (35.20.200.100)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Legal > Legal > Contract management
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins

Legal teams use Copilot Cowork with the Legal for Cowork plugin to build a new agreement in Word from an agreed contract, template, or precedent and the terms settled in email. The lawyer reviews and edits the draft before it is shared with the counterparty.

## Review agreements (35.20.300.000)

- Work item type: Process
- Type: Analytical
- Status: 10 - New
- Products: Copilot Cowork
- APQC: 12.4.9 Negotiate and document agreements/contracts
- Functional area: Business process catalog > Contract to compliance
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins

Review agreements covers checking counterparty or internal paper against the playbook and approved positions, comparing key terms across agreements, and checking defined terms and cross-references. Scenarios include reviews, comparisons, and drafting-quality checks with Legal for Cowork.

### Review a contract against the playbook with Legal for Cowork (35.20.300.100)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Legal > Legal > Contract management
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins

Legal teams use Copilot Cowork with the Legal for Cowork plugin to review counterparty paper against the standard playbook and flag every deviation from approved positions. Reviewers decide which deviations to accept and route the rest for approval before the contract moves forward.

### Compare key terms across agreements with Legal for Cowork (35.20.300.200)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Legal > Legal > Contract management
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins

Legal teams use Copilot Cowork with the Legal for Cowork plugin to compare key terms, such as liability, termination, and payment provisions, across a set of agreements. Cowork summarizes similarities and differences in a table that the team reviews to spot inconsistencies and nonstandard terms.

### Check defined terms and cross-references with Legal for Cowork (35.20.300.300)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Legal > Legal > Contract management
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins

Legal teams use Copilot Cowork with the Legal for Cowork plugin to find defined terms that are unused, undefined, or inconsistent, and cross-references that are broken or unclear. Cowork suggests fixes that the lawyer reviews and applies before the agreement is finalized.

## Negotiate agreements (35.20.400.000)

- Work item type: Process
- Type: Transactional
- Status: 10 - New
- Products: Copilot Cowork
- APQC: 12.4.9 Negotiate and document agreements/contracts
- Functional area: Business process catalog > Contract to compliance
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins

Negotiate agreements covers exchanging and tracking redlines with the counterparty until both sides agree on terms. Scenarios include editing agreements in tracked changes and summarizing counterparty redlines with Legal for Cowork so that negotiators understand each change and its impact.

### Edit agreements in tracked changes with Legal for Cowork (35.20.400.100)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Legal > Legal > Contract management
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins

Legal teams use Copilot Cowork with the Legal for Cowork plugin to make requested amendments to a draft agreement in Word with tracked changes. Reviewers and the counterparty can see exactly what changed, and the lawyer accepts or adjusts each edit before the next negotiation round.

### Summarize counterparty redlines with Legal for Cowork (35.20.400.200)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Legal > Legal > Contract management
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins

Legal teams use Copilot Cowork with the Legal for Cowork plugin to summarize the tracked changes in a counterparty markup. The summary explains each change, its likely impact, and which party it favors, helping negotiators decide how to respond.

## Execute agreements (35.20.500.000)

- Work item type: Process
- Type: Transactional
- Status: 10 - New
- Products: Copilot Cowork; SharePoint
- APQC: 12.4.9 Negotiate and document agreements/contracts
- Functional area: Business process catalog > Contract to compliance
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins
https://learn.microsoft.com/microsoft-365/documentprocessing/esignature-overview
https://learn.microsoft.com/microsoft-365/documentprocessing/esignature-send-requests

Execute agreements covers making an agreement binding once terms are agreed. It includes routing approvals according to the delegation of authority, verifying that the final draft reflects the agreed terms and is ready for signature, collecting signatures from authorized signatories, and storing the signed agreement. Scenarios include verifying the final draft with Legal for Cowork and sending agreements for signature with eSignature in SharePoint.

### Send agreements for signature with eSignature in SharePoint (35.20.500.100)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: SharePoint
- Functional area: Functional areas > Legal > Legal > Contract management
- References: https://learn.microsoft.com/microsoft-365/documentprocessing/esignature-overview
https://learn.microsoft.com/microsoft-365/documentprocessing/esignature-send-requests

Legal and contract teams use eSignature to send the final agreement from a SharePoint document library to internal and external signers, set the signing order, and place signature fields. The signed agreement is saved back to SharePoint with an audit trail, and requests can also be started with Adobe Acrobat Sign or Docusign from SharePoint.

### Verify the final draft against agreed terms with Legal for Cowork (35.20.500.200)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Legal > Legal > Contract management
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins

Before signing, legal teams use Copilot Cowork with the Legal for Cowork plugin to compare the execution version with the agreed terms and check signature readiness. Cowork highlights any mismatches or missing items so that the lawyer can resolve them before the agreement goes for signature.

## Maintain contract records (35.20.600.000)

- Work item type: Process
- Type: Master data
- Status: 10 - New
- Products: SharePoint
- APQC: 12.4.9 Negotiate and document agreements/contracts
- Functional area: Business process catalog > Contract to compliance
- References: https://learn.microsoft.com/microsoft-365/documentprocessing/autofill-overview
https://learn.microsoft.com/sharepoint/copilot-in-sharepoint-create-autofill-columns

Maintain contract records covers storing executed agreements in a central repository with the key data needed to find and manage them, such as parties, dates, value, renewal terms, and owners. Scenarios include extracting contract metadata into SharePoint library columns with autofill columns.

### Capture contract metadata with autofill columns in SharePoint (35.20.600.100)

- Work item type: Scenario
- Type: Master data
- Status: 10 - New
- Products: SharePoint
- Functional area: Functional areas > Legal > Legal > Contract management
- References: https://learn.microsoft.com/microsoft-365/documentprocessing/autofill-overview
https://learn.microsoft.com/sharepoint/copilot-in-sharepoint-create-autofill-columns

Contract managers set up autofill columns in a SharePoint contracts library so that key terms such as parties, effective date, renewal date, and contract value are extracted from each agreement when it's uploaded. Teams check the extracted values and use the columns to find, filter, and track agreements.

## Track contract obligations (35.20.700.000)

- Work item type: Process
- Type: Analytical
- Status: 10 - New
- Products: Copilot Cowork
- APQC: 12.4.9 Negotiate and document agreements/contracts
- Functional area: Business process catalog > Contract to compliance
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins

Track contract obligations covers identifying the obligations, owners, and deadlines in executed agreements and monitoring them so commitments are met on time. Scenarios include building an obligations and deadlines tracker across contracts with Legal for Cowork.

### Track obligations and deadlines across contracts with Legal for Cowork (35.20.700.100)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Legal > Legal > Contract management
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins

Legal and contract teams use Copilot Cowork with the Legal for Cowork plugin to extract obligations, responsible parties, and deadlines across a contract portfolio and build a tracker in Excel. Owners use the tracker to meet commitments, and Cowork can draft reminders for the team to approve.

## Amend agreements (35.20.800.000)

- Work item type: Process
- Type: Transactional
- Status: 10 - New
- APQC: 12.4.9 Negotiate and document agreements/contracts
- Functional area: Business process catalog > Contract to compliance

Amend agreements covers changing an executed agreement through amendments, change orders, assignments, or side letters. Legal teams confirm how the change interacts with the original agreement and related contracts, obtain the required approvals and signatures, and update the contract record.

## Renew or terminate agreements (35.20.850.000)

- Work item type: Process
- Type: Transactional
- Status: 10 - New
- APQC: 12.4.9 Negotiate and document agreements/contracts
- Functional area: Business process catalog > Contract to compliance

Renew or terminate agreements covers deciding what happens when an agreement reaches its renewal or notice date. Contract owners review performance and terms, then renew, renegotiate, or terminate the agreement, send any required notices, and close out remaining obligations.

## Analyze contract portfolios (35.20.900.000)

- Work item type: Process
- Type: Analytical
- Status: 10 - New
- Products: Copilot Cowork
- APQC: 12.4.9 Negotiate and document agreements/contracts
- Functional area: Business process catalog > Contract to compliance
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins

Analyze contract portfolios covers answering the same questions consistently across many agreements and establishing which terms are in force across amendments. Scenarios include extracting key terms across a contract portfolio and mapping how related contracts fit together with Legal for Cowork.

### Extract key terms across a contract portfolio with Copilot Cowork (35.20.900.100)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Legal > Legal > Contract management
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins

Legal and deal teams use Copilot Cowork to answer the same diligence questions across many contracts in one consistent pass. Cowork exports the results to an Excel workbook so that reviewers can compare terms, spot exceptions, and report findings.

### Map how related contracts fit together with Legal for Cowork (35.20.900.200)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Legal > Legal > Contract management
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins

Legal teams use Copilot Cowork with the Legal for Cowork plugin to analyze a master agreement and its amendments, statements of work, and related contracts. Cowork maps how the documents relate and establishes which terms remain in force, giving the team a clear view of the current contract position.
