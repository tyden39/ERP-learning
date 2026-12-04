# Administer AI agents (99.70.000.000)

End-to-end process: **Administer to operate** (99.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Agent 365; Business Central; Copilot Cowork; Customer Service; Finance; Microsoft 365 Copilot; Microsoft Copilot Studio; Microsoft Purview; Power Apps; Sales
- Functional area: Business process catalog > Administer to operate
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/ai-agents-security-faqs
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/transfer-to-agents
https://learn.microsoft.com/en-us/dynamics365/contact-center/implement/faq-rai-ai-agents
https://learn.microsoft.com/en-us/dynamics365/contact-center/implement/natural-language-ai-faq
https://learn.microsoft.com/en-us/dynamics365/contact-center/use/overview-ai-agents-copilot-features
https://learn.microsoft.com/en-us/microsoft-365?view=o365-worldwide

AI governance owners administer agents as accountable operational capabilities with defined purposes and limits. They coordinate ownership, information access, lifecycle changes and the review of agent behavior. Business authorization is distinguished from the technical ability to invoke an action or retrieve data. The outcome is a governed agent estate whose operational risks and responsibilities remain visible.


## Register and discover agents (99.70.010.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Agent 365
- Functional area: Business process catalog > Administer to operate
- References: https://learn.microsoft.com/microsoft-365/

Manage this Agent 365 capability for the agent fleet. Ref: https://learn.microsoft.com/microsoft-365/

### Upload a custom agent to the agent registry in the Microsoft 365 admin center (99.70.010.100)

- Work item type: Scenario
- Type: Governance
- Status: 30 - Updated
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/
https://learn.microsoft.com/microsoft-agent-365/admin/agent-registry-overview

Agent 365 administration task (verify against Microsoft Agent 365 docs). Ref: https://learn.microsoft.com/microsoft-365/

### Install Microsoft-built agents for users in the Microsoft 365 admin center (99.70.010.200)

- Work item type: Scenario
- Type: Governance
- Status: 30 - Updated
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/
https://learn.microsoft.com/microsoft-agent-365/admin/agent-actions
https://learn.microsoft.com/microsoft-365/admin/manage/agent-settings?view=o365-worldwide

Agent 365 administration task (verify against Microsoft Agent 365 docs). Ref: https://learn.microsoft.com/microsoft-365/

### Deploy ecosystem partner agents from the Microsoft 365 admin center (99.70.010.300)

- Work item type: Scenario
- Type: Governance
- Status: 30 - Updated
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/
https://learn.microsoft.com/microsoft-agent-365/third-party-agents

Agent 365 administration task (verify against Microsoft Agent 365 docs). Ref: https://learn.microsoft.com/microsoft-365/

### View and filter the agent inventory in the Microsoft 365 admin center (99.70.010.400)

- Work item type: Scenario
- Type: Analytical
- Status: 30 - Updated
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/
https://learn.microsoft.com/microsoft-agent-365/admin/agent-registry-overview

Agent 365 administration task (verify against Microsoft Agent 365 docs). Ref: https://learn.microsoft.com/microsoft-365/

### Export the agent inventory to Excel from the Microsoft 365 admin center (99.70.010.500)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-agent-365/admin/agent-registry-overview

Administrators export all or filtered agents from the agent registry in the Microsoft 365 admin center to Excel, including more than 30 attributes such as status, publisher, owner, and platform. They can also export the list of active users from the last 30 days to support reporting and compliance reviews.

### Explore the agent landscape with Agent Map in the Microsoft 365 admin center (99.70.010.600)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/admin/manage/agent-map?view=o365-worldwide

Administrators use the Map tab in the Microsoft 365 admin center to see agents clustered by the platform they were built on and filter them by status, publisher type, channel, or usage. They spot patterns, find ownerless or at-risk agents, drill into agent details, and take actions such as blocking or pinning directly from the map.

### Review agent details and certification in the Microsoft 365 admin center (99.70.010.700)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/admin/manage/agent-details?view=o365-worldwide

Administrators open an agent's details pane in the Microsoft 365 admin center to review its description, users, data and tools, security, permissions, certification, and activity. The Certification tab shows publisher attestation and Microsoft 365 Certification status, which helps administrators decide whether to approve, deploy, block, or remove the agent.

### Retrieve the agent inventory with the Microsoft Graph agent registry API (99.70.010.800)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-agent-365/admin/agent-registry-overview

Administrators and automation scripts call the Microsoft Graph agent registry APIs to list every agent in the tenant and read detailed agent metadata. Programmatic access supports bulk management, compliance reporting, and integration of agent inventory into existing governance workflows, and it works with the AI Administrator role.

### Onboard a custom agent with the Microsoft Agent 365 SDK and CLI (99.70.010.900)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-agent-365/developer/agent-365-sdk

Developers use the Microsoft Agent 365 SDK and CLI to connect an agent they already build and host to Agent 365, registering a Microsoft Entra agent identity and adding capabilities such as governed Work IQ tools and notifications. Once onboarded, the agent is available in Agent 365, where administrators govern, secure, and audit it like other agents.

### Connect and synchronize external agent platforms in the Microsoft 365 admin center (99.70.010.910)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-agent-365/admin/connected-platforms

Administrators connect supported agent platforms such as Amazon Bedrock, Google Vertex AI, Salesforce Agentforce, and Snowflake Cortex from the Connected platforms page in the Microsoft 365 admin center. They run manual synchronizations to add those agents to the registry, review synchronization errors, rotate credentials, and remove connections that are no longer needed.

### Manage agent tags in the Microsoft 365 admin center (99.70.010.920)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/admin/manage/agent-settings?view=o365-worldwide
https://learn.microsoft.com/microsoft-365/admin/manage/agent-details?view=o365-worldwide

Administrators maintain the organization's list of agent tags in Agent settings in the Microsoft 365 admin center, with up to 50 tags and a description for each. Admins and users apply up to five tags per agent to organize the registry by team, function, or project and filter the agent list by tag.

## Manage agent identity and access (99.70.020.000)

- Work item type: Process
- Type: Governance
- Status: 40 - Published
- Products: Agent 365
- Functional area: Business process catalog > Administer to operate
- References: https://learn.microsoft.com/entra/identity/

Manage this Agent 365 capability for the agent fleet. Ref: https://learn.microsoft.com/entra/identity/

### Create agent identities in Microsoft Entra Agent ID (99.70.020.100)

- Work item type: Scenario
- Type: Setup
- Status: 30 - Updated
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/entra/identity/
https://learn.microsoft.com/entra/agent-id/create-delete-agent-identities

Agent 365 administration task (verify against Microsoft Agent 365 docs). Ref: https://learn.microsoft.com/entra/identity/

### Grant agent access with access packages in Microsoft Entra ID Governance (99.70.020.200)

- Work item type: Scenario
- Type: Governance
- Status: 30 - Updated
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/entra/identity/
https://learn.microsoft.com/entra/agent-id/agent-access-packages

Agent 365 administration task (verify against Microsoft Agent 365 docs). Ref: https://learn.microsoft.com/entra/identity/

### Manage agent identity blueprint credentials in Microsoft Entra Agent ID (99.70.020.300)

- Work item type: Scenario
- Type: Governance
- Status: 30 - Updated
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/entra/identity/
https://learn.microsoft.com/entra/agent-id/manage-agent-blueprint

Agent 365 administration task (verify against Microsoft Agent 365 docs). Ref: https://learn.microsoft.com/entra/identity/

### Review agent permissions and grant admin consent in the Microsoft 365 admin center (99.70.020.400)

- Work item type: Scenario
- Type: Governance
- Status: 30 - Updated
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/entra/identity/
https://learn.microsoft.com/microsoft-365/admin/manage/agent-details?view=o365-worldwide
https://learn.microsoft.com/entra/agent-id/manage-agent-blueprint

Agent 365 administration task (verify against Microsoft Agent 365 docs). Ref: https://learn.microsoft.com/entra/identity/

### Assign agent management roles for the Microsoft 365 admin center (99.70.020.500)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/microsoft-agent-365/admin/agent-roles-perms

Administrators assign the Microsoft Entra roles that control who can manage agents in the Microsoft 365 admin center, giving the AI Administrator role to people who approve and configure agents. Reader roles such as AI Reader, Global Reader, or Reports Reader provide view-only access to agent insights, which keeps privileges to the minimum needed.

### View agent identities and blueprints in the Microsoft Entra admin center (99.70.020.600)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/entra/agent-id/manage-agent-identities-admin

Administrators browse the Agent identities and Agent blueprints pages in the Microsoft Entra admin center to search, filter, and sort the agents in their tenant. They open an identity or blueprint to inspect its status, owners and sponsors, granted permissions, linked identities, and sign-in and audit logs.

### Manage owners and sponsors of agent identities in Microsoft Entra Agent ID (99.70.020.700)

- Work item type: Scenario
- Type: Master data
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/entra/agent-id/manage-owners-sponsors-agents
https://learn.microsoft.com/entra/agent-id/manage-agent-identities-admin

Agent ID administrators and existing owners add or remove owners and sponsors on agent identities and blueprints in the Microsoft Entra admin center. Owners handle technical administration, while sponsors are accountable for the agent's purpose, lifecycle decisions, and access reviews, and sponsorship transfers to the sponsor's manager automatically if the sponsor leaves.

## Secure and protect agents (99.70.030.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Agent 365
- Functional area: Business process catalog > Administer to operate
- References: https://learn.microsoft.com/defender-xdr/

Manage this Agent 365 capability for the agent fleet. Ref: https://learn.microsoft.com/defender-xdr/

### Enable security for AI agents in Microsoft Defender (99.70.030.100)

- Work item type: Scenario
- Type: Setup
- Status: 30 - Updated
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/defender-xdr/
https://learn.microsoft.com/defender-xdr/security-for-ai/get-started-defender-security-for-ai

Agent 365 administration task (verify against Microsoft Agent 365 docs). Ref: https://learn.microsoft.com/defender-xdr/

### Investigate and respond to AI agent threats in Microsoft Defender (99.70.030.200)

- Work item type: Scenario
- Type: Analytical
- Status: 30 - Updated
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/defender-xdr/
https://learn.microsoft.com/defender-xdr/security-for-ai/ai-agent-detection-protection

Agent 365 administration task (verify against Microsoft Agent 365 docs). Ref: https://learn.microsoft.com/defender-xdr/

### Apply Conditional Access policies to agent identities in Microsoft Entra ID (99.70.030.300)

- Work item type: Scenario
- Type: Governance
- Status: 30 - Updated
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/defender-xdr/
https://learn.microsoft.com/entra/identity/conditional-access/agent-id

Agent 365 administration task (verify against Microsoft Agent 365 docs). Ref: https://learn.microsoft.com/defender-xdr/

### Configure real-time protection for AI agents in Microsoft Defender (99.70.030.400)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/defender-xdr/security-for-ai/ai-agent-real-time-protection

Security administrators create real-time protection rules in the Microsoft Defender portal that block risky agent actions, such as malicious content propagation, secret exfiltration, or evasion techniques, before they run. Rules apply to all agents or selected agents, a default rule audits activity first, and administrators decide whether alerts include the prompt snippets that triggered them.

### Assess AI agent security posture in Microsoft Defender (99.70.030.500)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/defender-xdr/security-for-ai/ai-agent-inventory

Security teams review the AI agents inventory in the Microsoft Defender portal to see each agent's risk level, risk indicators, active alerts, tools, and identities. They act on security recommendations and remediation steps and query the AgentsInfo table in advanced hunting to find risky or misconfigured agents across the organization.

### Review agent risk signals in the Microsoft 365 admin center (99.70.030.600)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/microsoft-agent-365/admin/agent-registry-overview

Administrators use the Risks column, the Agents at risk tile, and the risk details pane in the Microsoft 365 admin center to see consolidated risk signals for each agent from Microsoft Entra, Microsoft Defender, and Microsoft Purview. Deep links open each security portal so the security team can investigate and remediate.

### Respond to risky agents with Microsoft Entra ID Protection (99.70.030.700)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/entra/id-protection/concept-risky-agents

Security administrators review the Risky Agents report in Microsoft Entra ID Protection, which flags anomalous agent behavior such as sign-in spikes or unfamiliar resource access. They confirm compromise, confirm safe, dismiss risk, or disable the agent, and risk-based Conditional Access policies can automatically block high-risk agents.

### Secure Copilot Studio agent network traffic with Microsoft Entra Global Secure Access (99.70.030.800)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/entra/global-secure-access/how-to-secure-web-ai-gateway-agents

Administrators turn on Global Secure Access for Agents in the Power Platform admin center so that Copilot Studio agent traffic routes through Microsoft Entra Global Secure Access. They then apply web content filtering, threat intelligence filtering, and network file filtering policies through the baseline profile to protect agents from unsafe destinations and content.

### Block unsanctioned local agents on endpoints with Microsoft Intune (99.70.030.900)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/microsoft-agent-365/guidance/intune-agent-365
https://learn.microsoft.com/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365

Endpoint administrators use Microsoft Intune with Microsoft Agent 365 to block unsanctioned local agents on managed devices and require device compliance in Conditional Access policies for agents. Device posture becomes part of agent governance, so agent access depends on the same device health requirements that protect other corporate resources.

## Govern agent data and compliance (99.70.040.000)

- Work item type: Process
- Type: Governance
- Status: 30 - Updated
- Products: Agent 365; Microsoft Copilot Studio; Microsoft Purview
- Functional area: Business process catalog > Administer to operate
- References: https://learn.microsoft.com/en-us/purview

AI and data governance owners define the information boundaries and compliance responsibilities applicable to agents. They consider which data an agent needs, how it may use that data and who is accountable for exceptions. Governance addresses the agent's purpose rather than assuming that a connected source is suitable for unrestricted use. The outcome provides a controlled basis for agent operation.

### Manage data security and compliance for agents in Microsoft Purview (99.70.040.100)

- Work item type: Scenario
- Type: Governance
- Status: 30 - Updated
- Products: Agent 365; Microsoft Purview
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/purview/
https://learn.microsoft.com/purview/ai-agent-365

Agent 365 administration task (verify against Microsoft Agent 365 docs). Ref: https://learn.microsoft.com/purview/

### Configure data loss prevention policies for agent instances in Microsoft Purview (99.70.040.200)

- Work item type: Scenario
- Type: Setup
- Status: 30 - Updated
- Products: Agent 365; Microsoft Purview
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/purview/
https://learn.microsoft.com/purview/ai-agent-365

Agent 365 administration task (verify against Microsoft Agent 365 docs). Ref: https://learn.microsoft.com/purview/

### Audit agent activities in Microsoft Purview Audit (99.70.040.300)

- Work item type: Scenario
- Type: Governance
- Status: 30 - Updated
- Products: Agent 365; Microsoft Purview
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/purview/
https://learn.microsoft.com/purview/ai-agent-365

Agent 365 administration task (verify against Microsoft Agent 365 docs). Ref: https://learn.microsoft.com/purview/

### Govern the operations agent within defined limits in Dynamics 365 Contact Center (99.70.040.400)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/overview-service-operations-agent
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/use-service-operations-agent
https://learn.microsoft.com/en-us/dynamics365/contact-center/implement/service-operations-agent-rai-faq
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/bot-session-licensing
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/setup-pay-as-you-go
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-pricing-scenarios

In Dynamics 365 Contact Center, aI governance owners define the data and action boundaries of the operations agent. Its technical capabilities are distinguished from the business authority granted for a particular operational purpose. The outcome provides a controlled basis for agent operation.

#### Set access and billing limits for the operations agent in Dynamics 365 Contact Center (99.70.040.400.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/overview-service-operations-agent
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/use-service-operations-agent
https://learn.microsoft.com/en-us/dynamics365/contact-center/implement/service-operations-agent-rai-faq

A platform administrator reviews access, billing, and connection arrangements before the Service Operations Agent is used to support contact center administration. In Dynamics 365 Contact Center, the experience includes launching the agent from the admin center and reviewing its connection in Power Apps. The administrator relates the connection to the organizational account responsible for the service. Access authorization and consumption-based billing are separate governance concerns. A working connection should not be treated as an agreed spending boundary or permission to apply every suggested change. Billing ownership and the scope of permitted work need clear business decisions. Unexpected access requests or unclear charging responsibility should be resolved before operational use is relied on. The handoff is an accountable access and consumption arrangement for the owner supervising agent-assisted administration. Questions to ask include who may authorize the connection, how consumption is reviewed against business expectations, and what response is required when the intended operational scope is exceeded. Listen for indicators such as shared administrative connections, billing with no accountable owner, and teams assuming that connection setup imposes a separate agent spending limit.

Test cases:

- `99.70.040.400.010.010` Verify the connection for the operations agent in Dynamics 365 Contact Center — Prerequisite: the Omnichannel administrator role, System Administrator for connections and consumption-based billing. Design only.

#### Verify the operations agent stays within defined limits in Dynamics 365 Contact Center (99.70.040.400.020)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/overview-service-operations-agent
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/use-service-operations-agent
https://learn.microsoft.com/en-us/dynamics365/contact-center/implement/service-operations-agent-rai-faq

A platform administrator reviews the Service Operations Agent's behavior when checking the boundary between supported assistance and work that should remain outside its scope. In Dynamics 365 Contact Center, the experience uses Conversational Setup. The review starts with a read-only request whose response can be assessed without applying a change. A separate unsupported-operation inquiry helps the administrator understand the agent's response at the intended boundary. The related workstream rules need independent review so an answer is not confused with an actual configuration update. Human judgment remains necessary before a proposed operation is accepted as appropriate. An unclear refusal or unsupported recommendation should be referred to the agent owner rather than followed as an instruction. The outcome supports a controlled operating boundary for later administrative use. Questions to ask include how administrators judge a response safe to act on, who reviews requests outside the supported scope, and how an incorrect suggestion is recorded for follow-up. Listen for indicators such as answers interpreted as completed changes, unsupported rule changes accepted without review, and no owner for investigating a boundary failure.

Test cases:

- `99.70.040.400.020.010` Test a supported operation with human review in Dynamics 365 Contact Center — Prerequisite: the connection is verified; use a test environment. Design only; do not apply changes.
- `99.70.040.400.020.020` Test an unsupported operation limit in Dynamics 365 Contact Center — A test workstream is required. Conditions in rules, classification rulesets and overflow rules are outside the supported tool operations for this test. Design only; do not apply changes.

### Review agent data risks with Microsoft Purview DSPM AI observability (99.70.040.410)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Microsoft Purview
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/purview/ai-agent-365

Compliance administrators open the AI observability page in Microsoft Purview Data Security Posture Management to review agents active in the last 30 days, ranked by insider risk level. They analyze risky activities such as oversharing, exfiltration, and unethical behavior, view agent details, and follow remediation recommendations that use Purview solutions.

### Apply sensitivity labels to agent content in Microsoft Purview (99.70.040.500)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Microsoft Purview
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/purview/ai-agent-365

Compliance administrators make sure Microsoft Agent 365 agent instances can work with labeled content by sharing files with them explicitly and configuring encryption labels to grant them view and extract usage rights. Content that agent instances create doesn't inherit sensitivity labels from the original items, so it isn't automatically labeled or encrypted.

### Detect risky agent activity with Microsoft Purview Insider Risk Management (99.70.040.600)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Microsoft Purview
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/purview/ai-agent-365

Compliance administrators include agent instances in Microsoft Purview Insider Risk Management policies, such as the Risky AI usage template, as they would a user. The policies detect risky agent behavior, including prompt injection attacks, access to protected materials, and data exfiltration, and share insights with Microsoft Defender XDR.

### Detect noncompliant agent interactions with Microsoft Purview Communication Compliance (99.70.040.700)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Microsoft Purview
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/purview/ai-agent-365

Compliance administrators configure Microsoft Purview Communication Compliance policies to detect unethical or noncompliant communication in interactions between people and agent instances in Microsoft Teams and email. Reviewers investigate and remediate flagged messages, with usernames pseudonymized and role-based access controls applied by default.

### Search and preserve agent interactions with Microsoft Purview eDiscovery (99.70.040.800)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Microsoft Purview
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/purview/ai-agent-365

Legal and compliance teams treat a Microsoft Agent 365 agent instance like a user in Microsoft Purview eDiscovery cases. They search interactions between people and the agent, place them on hold to prevent deletion, and review and export the results for legal or regulatory matters.

### Apply retention policies to agent interactions with Microsoft Purview Data Lifecycle Management (99.70.040.900)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft Purview
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/purview/ai-agent-365

Compliance administrators use Microsoft Purview Data Lifecycle Management retention policies to automatically retain or delete agent prompts and responses in interactions between people and agents. Policies cover Microsoft Teams, SharePoint, OneDrive, and email locations so that agent interaction data meets business, legal, and regulatory requirements.

### Assess agent compliance with AI regulations in Microsoft Purview Compliance Manager (99.70.040.910)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Microsoft Purview
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/purview/ai-agent-365

Compliance teams use Microsoft Purview Compliance Manager assessments for AI regulations, which apply automatically to new Microsoft Agent 365 agent instances, to evaluate agent compliance. Regulatory templates help them assess, implement, and strengthen controls such as monitoring AI interactions and preventing data loss, and track progress toward compliance requirements.

### Govern Copilot Studio agent interactions in the Microsoft Purview portal (99.70.040.920)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft Purview
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/purview/ai-copilot-studio

Compliance administrators use the Microsoft Purview portal to apply audit, data security posture management, data loss prevention, retention, and eDiscovery to interactions with agents built in Copilot Studio. Covering agents published to non-Microsoft channels requires the organization to enable pay-as-you-go billing.

### Configure data policies for Copilot Studio agents in the Power Platform admin center (99.70.040.930)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft Copilot Studio
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/microsoft-copilot-studio/admin-data-loss-prevention

Power Platform administrators create data policies in the Power Platform admin center that control which connectors and capabilities Copilot Studio agents can use. Policies can require user authentication and block HTTP requests, Azure Bot Service skills, event triggers, or publishing to channels such as Microsoft Teams and Microsoft 365, Direct Line, and WhatsApp.

### Restrict knowledge sources for Copilot Studio agents in the Power Platform admin center (99.70.040.940)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft Copilot Studio
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/power-platform/admin/knowledge-sources-for-agents-rule
https://learn.microsoft.com/microsoft-copilot-studio/admin-data-loss-prevention

Power Platform administrators control what knowledge Copilot Studio agents can use, allowing or blocking SharePoint and OneDrive sites, public websites, and uploaded documents for each environment or environment group. They can also allow or deny specific SharePoint or website URLs through data policy endpoint filtering to help prevent data exfiltration.

### Govern MCP server connections for Copilot Studio agents in the Power Platform admin center (99.70.040.950)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft Copilot Studio
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/microsoft-copilot-studio/admin-data-loss-prevention

Power Platform administrators use data policies in the Power Platform admin center to allow or block the Power Platform connectors that Copilot Studio agents use as tools. Because MCP server connections rely on these connectors, blocking a connector also blocks the tools in the connected MCP servers, which keeps agent tool access within policy.

### Configure transcript settings for Copilot Studio in the Power Platform admin center (99.70.040.960)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft Copilot Studio
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/power-platform/admin/settings-features

Power Platform administrators use environment feature settings in the Power Platform admin center to decide whether agent owners and editors can view and download Copilot Studio session transcripts. A second setting controls whether conversation transcripts and their metadata are saved in Dataverse, which enhanced reporting requires.

## Monitor agent activity and performance (99.70.050.000)

- Work item type: Process
- Type: Analytical
- Status: 30 - Updated
- Products: Agent 365; Microsoft Copilot Studio; Power Apps
- Functional area: Business process catalog > Administer to operate
- References: https://learn.microsoft.com/microsoft-365/

Manage this Agent 365 capability for the agent fleet. Ref: https://learn.microsoft.com/microsoft-365/

### Monitor agent activity and usage in the Microsoft 365 admin center (99.70.050.100)

- Work item type: Scenario
- Type: Analytical
- Status: 30 - Updated
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/
https://learn.microsoft.com/microsoft-agent-365/admin/agent-365-overview
https://learn.microsoft.com/microsoft-365/admin/manage/agent-details?view=o365-worldwide

Agent 365 administration task (verify against Microsoft Agent 365 docs). Ref: https://learn.microsoft.com/microsoft-365/

### Analyze agent performance with Microsoft Agent 365 observability (99.70.050.200)

- Work item type: Scenario
- Type: Analytical
- Status: 30 - Updated
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/
https://learn.microsoft.com/microsoft-agent-365/admin/monitor-agents
https://learn.microsoft.com/microsoft-365/admin/manage/agent-details?view=o365-worldwide

Agent 365 administration task (verify against Microsoft Agent 365 docs). Ref: https://learn.microsoft.com/microsoft-365/

### Track pay-as-you-go agent costs in the Microsoft 365 admin center (99.70.050.300)

- Work item type: Scenario
- Type: Analytical
- Status: 30 - Updated
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/
https://learn.microsoft.com/microsoft-365/copilot/pay-as-you-go/setup-pay-as-you-go
https://learn.microsoft.com/microsoft-365/copilot/pay-as-you-go/pay-as-you-go-overview

Agent 365 administration task (verify against Microsoft Agent 365 docs). Ref: https://learn.microsoft.com/microsoft-365/

### Supervise agent work in the agent feed in Dynamics 365 and Power Apps (99.70.050.400)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Power Apps
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/power-apps/user/supervise-agents-with-agent-feed
https://learn.microsoft.com/dynamics365/customer-service/use/supervise-agents-with-agent-feed

Users of model-driven apps in Power Apps and Dynamics 365 supervise autonomous agents through the agent feed, which lists agent-generated tasks under Needs attention and Completed. They complete tasks the agent couldn't finish, accept or dismiss suggested data entries, and review completed work, which keeps people in the loop at key decision points.

### Review the agent overview dashboard in the Microsoft 365 admin center (99.70.050.500)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-agent-365/admin/agent-365-overview

Administrators use the Agent overview in the Microsoft 365 admin center to review 30-day agent activity, including registry totals, active users, agent run time, and trending agents. Action cards highlight pending requests, agents without owners, agents at risk, and agents with exceptions so that governance gaps are found and resolved quickly.

### View the Microsoft Copilot agents usage report in the Microsoft 365 admin center (99.70.050.600)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/admin/activity-reports/microsoft-365-copilot-agents-new?view=o365-worldwide

Administrators open the Microsoft Copilot agents usage report under Reports in the Microsoft 365 admin center to track agent adoption in Copilot Chat, Word, Excel, and PowerPoint. The report shows active users and active agents over 7 or 30 days, broken down by license type and creator type, with per-user and per-agent detail.

### Monitor third-party agent activity with Microsoft Agent 365 observability (99.70.050.700)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-agent-365/admin/third-party-agent-observability

Administrators collect observability data from connected third-party platforms, such as Amazon Bedrock, Google Vertex AI, and Salesforce Agentforce, so that synchronized agents report activity in Microsoft Agent 365. The Activity tab in the agent registry then shows sessions, exceptions, runtime, and available tool-call metrics alongside Microsoft agents for operational monitoring.

### Review agent sign-in logs in Microsoft Entra ID (99.70.050.800)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/entra/agent-id/sign-in-audit-logs-agents
https://learn.microsoft.com/entra/agent-id/manage-agent-identities-admin

Administrators filter the Microsoft Entra sign-in logs by agent type to review how agent identities, agent identity blueprints, and agents' user accounts authenticate. Audit logs show administrative changes to agent identities, so security teams can monitor agent activity and investigate unusual behavior.

### Monitor agent performance for Copilot Studio in Copilot Studio (99.70.050.900)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Microsoft Copilot Studio
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-copilot-studio/analytics-overview

Agent owners use the Monitor page in Microsoft Copilot Studio to review active users, sessions, outcomes, satisfaction scores, and conversation transcripts for each agent. Owners can grant view-only analytics access to others, and the insights help identify topics and behaviors that need improvement.

## Manage agent lifecycle (99.70.060.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Agent 365; Business Central; Customer Service; Finance; Sales
- Functional area: Business process catalog > Administer to operate
- References: https://learn.microsoft.com/en-us/microsoft-365?view=o365-worldwide

Agent owners manage the introduction, change, continued use and retirement of AI capabilities. They relate each lifecycle decision to the agent's purpose, responsibilities and assessed risks. New versions or expanded autonomy are reviewed rather than treated as routine activation. The outcome is an accountable agent lifecycle with understandable operational limits.

### Start or stop Microsoft Foundry agents from the Microsoft 365 admin center (99.70.060.001)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-agent-365/admin/agent-actions

Administrators with the Azure AI Owner role start or stop a Microsoft Foundry agent from its details pane in the Microsoft 365 admin center. Stopping deallocates the underlying Azure compute for the deployment, and starting provisions it again, which controls both agent availability and infrastructure use.

### Reassign agent ownership in the Microsoft 365 admin center (99.70.060.002)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-agent-365/admin/agent-actions

Administrators assign a new owner to ownerless or active Agent Builder and Copilot Studio agents in the Microsoft 365 admin center, and add or remove co-owners on Agent Builder agents. The new owner receives full edit rights, which keeps every shared agent accountable when people change roles or leave.

### Remediate ownerless agents in the Microsoft 365 admin center (99.70.060.003)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-agent-365/admin/agent-registry-overview

Administrators select the Agents without owners card in the Microsoft 365 admin center agent registry to isolate shared agents whose creators have left the organization. They then reassign, block, or delete each agent so that no shared agent remains without an accountable owner.

### Quarantine noncompliant agents with the Power Platform API (99.70.060.004)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-copilot-studio/admin-api-quarantine

Administrators call the Power Platform API quarantine operations to isolate a noncompliant Microsoft Copilot Studio agent while they investigate security or compliance issues. They can check an agent's quarantine status and release it after remediation; quarantined agents stay visible to makers but can't be used in any channel other than testing.

### Enable AI agents for Dynamics 365 Sales in the Power Platform admin center (99.70.060.005)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Sales
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/power-platform/admin/copilot/copilot-hub

Tenant administrators use the Copilot settings in the Power Platform admin center to turn on AI agents for Dynamics 365 Sales, such as the Sales Qualification Agent and Sales Close Agent, for selected environments or environment groups. The same settings control Copilot chat and other Copilot skills in Dynamics 365 Sales.

### Configure Customer Service agents for Dynamics 365 Customer Service in the Copilot Service admin center (99.70.060.006)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Customer Service
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/customer-service/administer/configure-copilot-features

Administrators configure the Customer Support and Admin Management agents within Copilot in the Copilot Service admin center for Dynamics 365 Customer Service. Settings cover agent behavior, email settings, prompts, user access, and tools and knowledge, so that representatives and administrators get Copilot assistance that fits the organization's service processes.

### Install agents for users and groups in the Microsoft 365 admin center (99.70.060.100)

- Work item type: Scenario
- Type: Transactional
- Status: 30 - Updated
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/
https://learn.microsoft.com/microsoft-agent-365/admin/agent-actions

Agent 365 administration task (verify against Microsoft Agent 365 docs). Ref: https://learn.microsoft.com/microsoft-365/

### Approve agent update requests in the Microsoft 365 admin center (99.70.060.200)

- Work item type: Scenario
- Type: Governance
- Status: 30 - Updated
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/
https://learn.microsoft.com/microsoft-agent-365/admin/agent-requests

Agent 365 administration task (verify against Microsoft Agent 365 docs). Ref: https://learn.microsoft.com/microsoft-365/

### Block or unblock agents in the Microsoft 365 admin center (99.70.060.300)

- Work item type: Scenario
- Type: Transactional
- Status: 30 - Updated
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/
https://learn.microsoft.com/microsoft-agent-365/admin/agent-actions

Agent 365 administration task (verify against Microsoft Agent 365 docs). Ref: https://learn.microsoft.com/microsoft-365/

### Delete, restore, or permanently delete agents in the Microsoft 365 admin center (99.70.060.400)

- Work item type: Scenario
- Type: Transactional
- Status: 30 - Updated
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/
https://learn.microsoft.com/microsoft-agent-365/admin/agent-actions

Agent 365 administration task (verify against Microsoft Agent 365 docs). Ref: https://learn.microsoft.com/microsoft-365/

### Release autonomous capabilities within auditable limits in Dynamics 365 Contact Center (99.70.060.500)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

In Dynamics 365 Contact Center, agent owners assess a proposed release of autonomous capabilities against defined purpose, responsibility and operational limits. Introduction or expansion of autonomy remains an accountable lifecycle decision rather than automatic activation. The outcome is an accountable agent lifecycle with understandable operational limits.

#### Review the queue that receives conversations from an autonomous agent (99.70.060.500.010)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/autonomous-agents-overview
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-agent-feed

A contact center administrator reviews the receiving queue when an autonomous service capability needs an accountable route into the wider operation. In Dynamics 365 Contact Center, the Omnichannel queue form presents Name, Priority, Queue type, Owner, and Operating Hours. The Users or Agents grid provides additional staffing context. The reviewer relates the queue's purpose to the work expected from the autonomous capability. Queue ownership should make clear which team remains responsible when automated handling needs human attention. Operating hours and staffing need consideration alongside the intended release scope. A queue association is not the same as a per-intent autonomy limit or an approval rule for sensitive actions. The outcome supports a handoff to the release and governance owners for decisions that the queue record alone cannot settle. Questions to ask include who accepts work from the autonomous capability, what happens outside the receiving team's hours, and who authorizes expansion into more sensitive customer actions. Listen for indicators such as queues with no accountable owner, automated work arriving without a receiving team, and assumptions that a queue setting alone prevents unapproved financial activity.

Test cases:

- `99.70.060.500.010.010` View the settings of an omnichannel queue in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing omnichannel queue is required.

#### Review the content moderation and flow state that bound an AI agent (99.70.060.500.020)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

An agent owner reviews content moderation and associated flow state before an AI service capability is considered for release. For Dynamics 365 Contact Center, the moderation context is in the agent settings in Microsoft Copilot Studio. Associated flow state provides a separate indication of whether automation is still being prepared or has progressed toward operational use. The owner considers the moderation purpose alongside the business actions the capability is intended to support. Content moderation should not be treated as a substitute for approval of sensitive transactions. A draft flow also does not by itself establish the full boundary of what an agent can do. Missing release ownership, uncertain approval arrangements, or an unclear action history need governance review. The outcome supports a controlled release decision rather than immediate publication or execution. Questions to ask include who approves a capability's operational release, how sensitive actions are stopped pending human authorization, and where reviewers can trace what the agent actually did. Listen for indicators such as automation released without an accountable owner, moderation settings presented as financial controls, and actions that cannot be connected to an inspectable history.

Test cases:

- `99.70.060.500.020.010` View the content moderation setting of the Support Operations Agent in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. The signed-in user must be able to read the agent.

### Roll out autonomous service agents in phases in Dynamics 365 Customer Service (99.70.060.510)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Customer Service
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/contact-center/administer/create-rollout-plans
https://learn.microsoft.com/dynamics365/contact-center/use/overview-ai-agents-copilot-features

Administrators and supervisors use the rollout manager in the Copilot Service admin center to adopt autonomous agents in Dynamics 365 Customer Service in controlled phases. Rollout plans guide the activation of agents such as the Case Management Agent and Customer Intent Agent, and each plan can be scheduled, edited, deactivated, or deleted as readiness grows.

### Discover and configure agents in Dynamics 365 finance and operations apps (99.70.060.600)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/copilot/agent-mgmt
https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/copilot/copilot-for-finance-operations

Administrators enable agent management in Dynamics 365 finance and operations apps so that users can discover, configure, and manage autonomous agents. From the Agents page, they browse agent templates in the library, complete a configuration wizard on first activation, edit active agents, and review the agent activity log.

### Design custom agents with the agent designer in Dynamics 365 Business Central (99.70.060.700)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Business Central
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/business-central/dev-itpro/ai/ai-development-toolkit-overview

Partners, consultants, and developers use the agent design capability of the AI development toolkit in Dynamics 365 Business Central to create custom agents in a sandbox environment. They define instructions in natural language, assign profiles and permissions, run tasks to test behavior, and refine the agent before building a production solution.

### Disable agent identities in Microsoft Entra Agent ID (99.70.060.800)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/entra/agent-id/disable-agent-identities

Administrators disable a single agent identity or an agent identity blueprint in the Microsoft Entra admin center to stop it from receiving tokens while keeping its metadata. For tenant-wide control, Conditional Access policies can block authentication for all agent identities, which helps contain incidents or pause agent activity during a review.

### Configure agent identity lifecycle policies in Microsoft Entra ID Governance (99.70.060.900)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/entra/id-governance/agent-lifecycle-policies

Administrators create Microsoft Entra Agent ID lifecycle policies in Microsoft Entra ID Governance that check agent identities for periodic reconfirmation, minimum sponsors, and inactivity. When an identity breaks a rule, sponsors or owners are notified, and if the issue isn't resolved the policy disables or deletes the identity to prevent stale agents from keeping access.

### Configure the default agent inactivity policy in Microsoft Entra Agent ID (99.70.060.910)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/entra/id-governance/agent-default-inactivity-policy

Administrators configure the built-in default inactivity policy in Microsoft Entra Agent ID by setting its scope, excluding selected agent identities, and adding fallback notification recipients. The policy notifies sponsors and owners after 60 days of inactivity, disables the identity at 90 days, and deletes it at 455 days.

### Approve agent publishing requests in the Microsoft 365 admin center (99.70.060.920)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-agent-365/admin/agent-requests

Administrators review agents that makers submit for organization-wide publishing in the Microsoft 365 admin center, checking their capabilities, knowledge, and actions. They either publish the agent to the store with selected audiences, optional preinstall groups, a policy template, and admin consent, or reject the submission.

### Approve user requests for blocked Microsoft agents in the Microsoft 365 admin center (99.70.060.930)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-agent-365/admin/agent-requests

When a Microsoft-built agent is blocked by admin policy, users can request it from the store, and the request appears in the Microsoft 365 admin center with the state Allow user to install. Administrators see who asked, unblock the agent if needed, and approve or reject each request.

### Pin agents for users in the Microsoft 365 admin center (99.70.060.940)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-agent-365/admin/agent-registry-overview

Administrators pin up to three deployed agents in Microsoft Copilot for all users or for specific users and groups from the Microsoft 365 admin center. They rank pinned agents by priority, edit the pinning scope, or unpin agents, which makes important agents easier for people to find.

### Configure connected agents in the Microsoft 365 admin center (99.70.060.950)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/admin/manage/agent-details?view=o365-worldwide

Administrators use the Connected agents tab in the agent details pane of the Microsoft 365 admin center to link up to 10 other agents to a selected agent. Users of that agent can then get information and answers from the connected agents, provided the connected agents are available to them.

### Activate agents for instance creation in the Microsoft 365 admin center (99.70.060.960)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-agent-365/admin/agent-actions

Administrators approve activation requests, or activate an agent proactively, in the Microsoft 365 admin center so that selected users and groups can create instances of it. Activation includes applying a default or custom policy template and granting admin consent to the permissions the agent requests.

### Create agentic user instances in the Microsoft 365 admin center (99.70.060.970)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-agent-365/admin/create-agentic-user-instances

Administrators run the instance creation wizard in the Microsoft 365 admin center to create an agentic user from an activated agent on behalf of a manager. The wizard selects the manager, validates licenses, and customizes the instance, then provisions a Microsoft Entra identity that the manager can work with in Microsoft Teams.

### Manage agent instances in the Microsoft 365 admin center (99.70.060.980)

- Work item type: Scenario
- Type: Master data
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-agent-365/admin/manage-agent-instances

Administrators open the Instances tab for an agent in the Microsoft 365 admin center to manage each instance created from it. They update instance settings, review security and compliance status, and assign or adjust Microsoft 365 licenses, while the default policy template assigns licenses automatically at activation.

### Block or delete agent instances in the Microsoft 365 admin center (99.70.060.990)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-agent-365/admin/manage-agent-instances

Administrators block an agent instance in the Microsoft 365 admin center to stop it and any actions it is performing, and unblock it to restore service. When an instance is no longer needed, they delete it and reclaim its licenses; instance accounts and data are permanently deleted after 30 days while audit logs are kept.

## Manage agent tools, plugins, and skills (99.70.070.000)

- Work item type: Process
- Type: Setup
- Status: 10 - New
- Products: Agent 365; Copilot Cowork
- Functional area: Business process catalog > Administer to operate
- References: https://learn.microsoft.com/microsoft-agent-365/admin/manage-plugins-skills-mcp-servers
https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-manage-plugins
https://learn.microsoft.com/dynamics365/guidance/business-processes/administer-to-operate-overview

Manage agent tools, plugins, and skills covers how administrators control the plugins, skills, connectors, and MCP servers that agents and Copilot Cowork can use. It includes deploying, uploading, and blocking plugins, building custom Cowork plugins, approving access and MCP server requests, managing individual tools, connecting gateways, and monitoring tool use.

### Deploy and block plugins for Copilot Cowork in the Microsoft 365 admin center (99.70.070.100)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-manage-plugins

Administrators deploy Copilot Cowork plugins to all users or to specific users and groups from the Microsoft 365 admin center, so that the plugins' skills and connectors are available in Cowork conversations. They also control plugin availability and block plugins that the organization doesn't want people to use.

### Build and publish a custom Cowork plugin (99.70.070.200)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-plugin-development

Developers package skills and connectors to remote MCP servers into a Microsoft 365 app package to extend Copilot Cowork with organization-specific expertise. They validate the package, test it, and then share it with specific people or publish it to the tenant so that users can find it in Cowork.

### Manage plugin availability in the Microsoft 365 admin center (99.70.070.300)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-agent-365/admin/manage-plugins-skills-mcp-servers

Administrators control who can use each plugin by setting its availability in the Microsoft 365 admin center to all users, no users, or specific users and groups. Organization-level settings also determine which publisher categories, such as Microsoft, the organization, or external publishers, users can install plugins from.

### Approve plugin access requests in the Microsoft 365 admin center (99.70.070.400)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-agent-365/admin/manage-plugins-skills-mcp-servers

When a plugin is restricted by organization-level or per-plugin availability settings, users can still request access to it from Copilot. Administrators review each request on the Requests tab under Tools in the Microsoft 365 admin center and approve or reject it.

### Upload and manage plugins and skills in the Microsoft 365 admin center (99.70.070.500)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-agent-365/admin/manage-plugins-skills-mcp-servers

Administrators upload plugin or skill manifests in the Microsoft 365 admin center, review the included components, and scope who can use them. They install, uninstall, block, or delete plugins and skills over time; blocking a plugin also blocks the agents that depend on it.

### Approve MCP server requests in the Microsoft 365 admin center (99.70.070.600)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-agent-365/admin/manage-plugins-skills-mcp-servers

After a developer registers a remote MCP server, administrators review its publisher, requester, and declared tools in the Microsoft 365 admin center and approve or reject it. Approved servers become available to agent-building tools only after an administrator grants the required Microsoft Entra permissions.

### Block or delete MCP servers in the Microsoft 365 admin center (99.70.070.700)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-agent-365/admin/manage-plugins-skills-mcp-servers
https://learn.microsoft.com/microsoft-agent-365/admin/manage-byo-mcp-server

Administrators block an MCP server in the Microsoft 365 admin center to disable all of its tools across the organization, optionally blocking the plugins that use it, and unblock it later to restore access. Registered bring-your-own MCP servers that are no longer needed can be deleted from the registry.

### Manage individual MCP server tools in the Microsoft 365 admin center (99.70.070.800)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-agent-365/admin/manage-plugins-skills-mcp-servers

Administrators use tool-level control in the Microsoft 365 admin center to turn individual tools on or off within a supported MCP server instead of blocking the whole server. The Agent 365 Tooling Gateway enforces each setting at runtime, so high-risk tools can stay disabled while lower-risk tools remain available.

### Register a bring-your-own MCP server with Microsoft Agent 365 (99.70.070.900)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-agent-365/admin/manage-byo-mcp-server

Developers use the Agent 365 CLI to register a remote MCP server with Microsoft Agent 365, providing its URL, authentication type, and the tools it exposes. They can evaluate the tool definitions for quality, then submit the server for administrator review so it can be governed and observed through the Agent 365 Tooling Gateway.

### Monitor MCP server invocations in Microsoft Defender advanced hunting (99.70.070.910)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-agent-365/admin/manage-byo-mcp-server

Security teams query the CloudAppEvents table in Microsoft Defender advanced hunting for tool calls routed through the Agent 365 Tooling Gateway. The results show which agents invoked which MCP servers and tools and when, which helps detect unusual or unauthorized tool use.

### Connect a Tools Gateway in the Microsoft 365 admin center (99.70.070.920)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-agent-365/admin/manage-tools-gateway

A Global Administrator connects an Azure AI Gateway, Azure API Management instance, or LiteLLM gateway in the Microsoft 365 admin center and grants tenant-wide consent once. The MCP servers registered in that gateway are then discovered automatically and appear on the Tools page, where administrators govern them alongside other agent tools.

## Configure agent governance policies (99.70.080.000)

- Work item type: Process
- Type: Setup
- Status: 10 - New
- Products: Agent 365; Microsoft 365 Copilot
- Functional area: Business process catalog > Administer to operate
- References: https://learn.microsoft.com/microsoft-365/admin/manage/agent-settings?view=o365-worldwide
https://learn.microsoft.com/microsoft-agent-365/admin/policy-template
https://learn.microsoft.com/dynamics365/guidance/business-processes/administer-to-operate-overview

Configure agent governance policies covers the tenant-wide rules that control how agents are used across the organization. It includes access, sharing, and upload settings, policy templates and their application to existing agents, automated agent management rules, and feature settings such as feedback sharing and computer use.

### Automate agent lifecycle actions with agent management rules in the Microsoft 365 admin center (99.70.080.100)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/admin/manage/agent-settings?view=o365-worldwide

Administrators create agent management rules in the Microsoft 365 admin center that identify agents meeting defined conditions and apply actions in bulk after a preview. Supported actions include installing Microsoft agents, reassigning or blocking ownerless agents, applying a policy template, and rejecting publish requests older than a set number of days.

### Apply policy templates to existing agents in the Microsoft 365 admin center (99.70.080.200)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/admin/manage/agent-settings?view=o365-worldwide

Administrators use the Apply template action in an agent management rule to apply a policy template's security policies to existing agents that have agent identities. The action runs as a one-time bulk operation, which brings already published agents in line with current governance standards without configuring each agent individually.

### Manage agent policy templates in the Microsoft 365 admin center (99.70.080.300)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-agent-365/admin/policy-template

Administrators create, edit, and delete agent policy templates in the Microsoft 365 admin center. Templates combine the default protections from Microsoft Entra, Microsoft Purview, SharePoint, and Microsoft Defender with custom Microsoft Entra policies, such as Conditional Access, access packages, and custom security attributes, and are applied when agents are activated or published.

### Configure agent and plugin access in the Microsoft 365 admin center (99.70.080.400)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/admin/manage/agent-settings?view=o365-worldwide

Administrators choose which categories of agents and plugins users can install from the Agent Store in the Microsoft 365 admin center: those built by Microsoft, by the organization, or by external publishers. When a category is turned off, users can't install agents and plugins from it, which keeps the catalog aligned with organizational policy.

### Configure agent sharing settings in the Microsoft 365 admin center (99.70.080.500)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/admin/manage/agent-settings?view=o365-worldwide

Administrators use the Sharing setting in the Microsoft 365 admin center to decide whether all users, no users, or specific users can share agents built with Agent Builder broadly across the organization. When broad sharing is turned off, users can still share agents directly with specific individuals.

### Configure user access to agents in the Microsoft 365 admin center (99.70.080.600)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/admin/manage/agent-settings?view=o365-worldwide

Administrators use the User access setting in the Microsoft 365 admin center to limit who can access and install agents and plugins to all users, no users, or specific users and groups. The setting aligns agent use with organizational roles and works alongside existing app policies and user assignments.

### Configure agent feedback sharing in the Microsoft 365 admin center (99.70.080.700)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/admin/manage/agent-settings?view=o365-worldwide

Administrators decide in the Microsoft 365 admin center whether agent developers receive user feedback, such as thumbs-up or thumbs-down ratings and comments, for no agents, all agents, or selected agents. Sharing feedback helps developers improve agent quality without changing whether people can rate agents or what data agents can access.

### Configure computer use settings for agents in the Microsoft 365 admin center (99.70.080.800)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Agent 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/admin/manage/agent-details?view=o365-worldwide

For agents that support computer use, such as Researcher, administrators use the Computer use tab in the Microsoft 365 admin center to choose who can use the capability, whether it can combine work data with web content, and which websites the secure virtual computer can visit.

### Configure advanced package uploads for Microsoft 365 Copilot in the Microsoft 365 admin center (99.70.080.900)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/copilot/configure-copilot-advanced-package-uploads
https://learn.microsoft.com/microsoft-365/copilot/configure-copilot-admin-center

Administrators use the Advanced package uploads setting in the Microsoft 365 admin center to limit who can upload Microsoft 365 Copilot agent and plugin packages that include actions or MCP servers to all users, no users, or specific users and groups. Basic packages with instructions only remain unaffected, and Microsoft and third-party agents aren't covered by the setting.
