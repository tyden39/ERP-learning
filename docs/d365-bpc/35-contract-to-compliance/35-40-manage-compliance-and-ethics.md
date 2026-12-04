# Manage compliance and ethics (35.40.000.000)

End-to-end process: **Contract to compliance** (35.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 10 - New
- Products: Copilot Cowork; Microsoft Priva; Microsoft Purview
- APQC: 12.4.4 Ensure compliance
- Functional area: Business process catalog > Contract to compliance
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins
https://learn.microsoft.com/purview/compliance-manager
https://learn.microsoft.com/purview/compliance-manager-assessments
https://learn.microsoft.com/privacy/priva/subject-rights-requests
https://learn.microsoft.com/privacy/priva/subject-rights-requests-workflow
https://learn.microsoft.com/purview/information-barriers
https://learn.microsoft.com/privacy/priva/risk-management
https://learn.microsoft.com/purview/data-security-investigations
https://learn.microsoft.com/purview/communication-compliance

Manage compliance and ethics covers keeping the organization aligned with the laws, regulations, and ethical standards that apply to it. It includes managing regulatory obligations, assessing gaps, responding to regulators, assessing privacy risks, responding to data subject requests and privacy incidents, managing conflicts of interest, screening third parties, and handling misconduct reports.


## Manage regulatory obligations (35.40.100.000)

- Work item type: Process
- Type: Master data
- Status: 10 - New
- APQC: 11.2.2.2 Identify applicable regulatory requirements
- Functional area: Business process catalog > Contract to compliance

Manage regulatory obligations covers identifying the laws, regulations, licenses, and permits that apply to the business, translating them into obligations with owners and controls, and keeping that register current as regulations change. Compliance teams assess the impact of new rules and track renewals and filings so that obligations are met on time.

## Assess regulatory gaps (35.40.200.000)

- Work item type: Process
- Type: Analytical
- Status: 10 - New
- Products: Copilot Cowork; Microsoft Purview
- APQC: 11.2.2.4 Assess current compliance position and identify weaknesses or shortfalls therein
- Functional area: Business process catalog > Contract to compliance
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins
https://learn.microsoft.com/purview/compliance-manager
https://learn.microsoft.com/purview/compliance-manager-assessments

Assess regulatory gaps covers checking agreements, policies, and practices against applicable regulatory requirements and routing remediation to the right owners. Scenarios include identifying regulatory gaps across agreements with Legal for Cowork and assessing compliance against regulatory templates in Microsoft Purview Compliance Manager.

### Identify regulatory gaps across agreements with Legal for Cowork (35.40.200.100)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Legal > Legal > Compliance and ethics
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins

Legal and compliance teams use Copilot Cowork with the Legal for Cowork plugin to check agreements and policies against new or applicable regulatory requirements. Cowork highlights gaps and suggested remediation steps that the team reviews before assigning updates to contract or policy owners.

### Assess regulatory compliance with Microsoft Purview Compliance Manager (35.40.200.200)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Microsoft Purview
- Functional area: Functional areas > Legal > Legal > Compliance and ethics
- References: https://learn.microsoft.com/purview/compliance-manager
https://learn.microsoft.com/purview/compliance-manager-assessments

Compliance teams create assessments in Microsoft Purview Compliance Manager from regulatory templates, such as GDPR or ISO 27001, and work through the improvement actions assigned to their organization. Compliance Manager tracks control status, stores evidence, and calculates a compliance score that helps prioritize remediation.

## Respond to regulatory inquiries (35.40.300.000)

- Work item type: Process
- Type: Transactional
- Status: 10 - New
- APQC: 11.2.2.9 Maintain relationships with regulators as appropriate
- Functional area: Business process catalog > Contract to compliance

Respond to regulatory inquiries covers managing communication with regulators, including information requests, examinations, inspections, and investigations. Legal and compliance teams coordinate responses, produce documents, track commitments made to regulators, and maintain the relationship over time.

## Assess privacy risks (35.40.400.000)

- Work item type: Process
- Type: Analytical
- Status: 10 - New
- Products: Microsoft Priva
- APQC: 11.2.2 Manage regulatory compliance
- Functional area: Business process catalog > Contract to compliance
- References: https://learn.microsoft.com/privacy/priva/risk-management

Assess privacy risks covers documenting how the organization processes personal data, assessing the privacy impact of new products, systems, and vendors, and monitoring for privacy risks such as overexposed or unnecessarily retained personal data. Scenarios include identifying and remediating privacy risks with Microsoft Priva Privacy Risk Management.

### Identify and remediate privacy risks with Microsoft Priva Privacy Risk Management (35.40.400.100)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Microsoft Priva
- Functional area: Functional areas > Legal > Legal > Data privacy
- References: https://learn.microsoft.com/privacy/priva/risk-management

Privacy teams create Privacy Risk Management policies in Microsoft Priva to detect overexposed personal data, transfers of personal data across departments or regions, and personal data that's no longer used. They review alerts and remediate issues, for example by making content private or notifying content owners.

## Respond to data subject requests (35.40.500.000)

- Work item type: Process
- Type: Transactional
- Status: 10 - New
- Products: Microsoft Priva
- APQC: 11.2.2 Manage regulatory compliance
- Functional area: Business process catalog > Contract to compliance
- References: https://learn.microsoft.com/privacy/priva/subject-rights-requests
https://learn.microsoft.com/privacy/priva/subject-rights-requests-workflow

Respond to data subject requests covers fulfilling individuals' requests to access, correct, delete, or export their personal data within regulatory deadlines. Teams verify the requester, find and review the relevant data, redact other people's information, and deliver the response. Scenarios include fulfilling requests with Microsoft Priva Subject Rights Requests.

### Fulfill data subject requests with Microsoft Priva Subject Rights Requests (35.40.500.100)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Microsoft Priva
- Functional area: Functional areas > Legal > Legal > Data privacy
- References: https://learn.microsoft.com/privacy/priva/subject-rights-requests
https://learn.microsoft.com/privacy/priva/subject-rights-requests-workflow

Privacy teams create a subject rights request in Microsoft Priva, which finds the data subject's personal data across Microsoft 365 content. Collaborators review the collected items in a dedicated Teams channel, redact other people's information, and generate the data package and reports needed to respond and close the request.

## Manage privacy incidents (35.40.600.000)

- Work item type: Process
- Type: Transactional
- Status: 10 - New
- Products: Microsoft Purview
- APQC: 11.2.2 Manage regulatory compliance
- Functional area: Business process catalog > Contract to compliance
- References: https://learn.microsoft.com/purview/data-security-investigations

Manage privacy incidents covers responding to suspected personal data breaches. Privacy and security teams contain and assess the incident, determine the data and people affected, decide whether regulators and individuals must be notified within the required time frames, and document the incident and remediation. Scenarios include investigating data breaches with Microsoft Purview Data Security Investigations.

### Investigate data breaches with Microsoft Purview Data Security Investigations (35.40.600.100)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Microsoft Purview
- Functional area: Functional areas > Legal > Legal > Data privacy
- References: https://learn.microsoft.com/purview/data-security-investigations

Security and privacy teams create an investigation in Microsoft Purview Data Security Investigations to find the data affected by a breach or leak, use AI to categorize it and surface exposed personal data and credentials, and take mitigation actions such as purging compromised items. The findings help decide whether regulators and affected individuals must be notified.

## Manage conflicts of interest (35.40.700.000)

- Work item type: Process
- Type: Transactional
- Status: 10 - New
- Products: Microsoft Purview
- APQC: 12.4.4.2 Execute compliance program
- Functional area: Business process catalog > Contract to compliance
- References: https://learn.microsoft.com/purview/information-barriers

Manage conflicts of interest covers identifying, reviewing, and mitigating situations where personal interests or competing duties could influence business decisions. It includes collecting disclosures of outside activities, gifts, and relationships, and separating teams that must not share information. Scenarios include restricting communication between groups with Microsoft Purview Information Barriers.

### Restrict communication between conflicted groups with Microsoft Purview Information Barriers (35.40.700.100)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft Purview
- Functional area: Functional areas > Legal > Legal > Compliance and ethics
- References: https://learn.microsoft.com/purview/information-barriers

Compliance administrators define segments and information barrier policies in Microsoft Purview so that groups who must stay separate, such as deal teams and research teams, can't find, chat with, call, or share files with each other in Microsoft Teams, SharePoint, and OneDrive. The policies help prevent conflicts of interest and protect confidential information.

## Screen third parties for compliance risk (35.40.800.000)

- Work item type: Process
- Type: Analytical
- Status: 10 - New
- APQC: 12.4.4.2 Execute compliance program
- Functional area: Business process catalog > Contract to compliance

Screen third parties for compliance risk covers performing due diligence on agents, distributors, suppliers, customers, and partners before and during the relationship. Checks typically cover sanctions and export restrictions, bribery and corruption risk, and ownership, with findings recorded and escalated for approval.

## Manage misconduct reports (35.40.900.000)

- Work item type: Process
- Type: Transactional
- Status: 10 - New
- Products: Microsoft Purview
- APQC: 12.4.4.2 Execute compliance program
- Functional area: Business process catalog > Contract to compliance
- References: https://learn.microsoft.com/purview/communication-compliance

Manage misconduct reports covers receiving, triaging, and following up on reports of potential misconduct raised through hotlines, managers, automated detection, or other channels. Reports are assessed for severity, routed for investigation, and tracked to resolution while protecting reporters from retaliation. Scenarios include detecting potential misconduct in communications with Microsoft Purview Communication Compliance.

### Detect potential misconduct in communications with Microsoft Purview Communication Compliance (35.40.900.100)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Microsoft Purview
- Functional area: Functional areas > Legal > Legal > Compliance and ethics
- References: https://learn.microsoft.com/purview/communication-compliance

Compliance investigators set up Communication Compliance policies in Microsoft Purview to detect potentially inappropriate, threatening, or regulatory-sensitive messages in Teams, Exchange, and other channels. Investigators review matches with role-based access and privacy controls, then escalate confirmed issues for investigation and remediation.
