# Intake service requests (20.30.000.000)

End-to-end process: **Contact to resolution** (20.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Copilot Cowork; Customer Service
- APQC: 6.2 Plan and manage customer service contacts
- Functional area: Business process catalog > Contact to resolution
- References: https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/case-to-resolution-introduction

Service intake brings an incoming request into an appropriate handling path. It captures the issue and relevant context, establishes the requester's identity to the extent needed for assistance and assigns responsibility for further work. Intake distinguishes a new request from continuing contact about an existing issue. The outcome is an actionable request or conversation with sufficient context for the receiving team.


## Assign service work (20.30.010.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Copilot Cowork
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Functional area: Business process catalog > Contact to resolution
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/enable-agent-reject-notifications

Service coordinators assign or reassign work to a suitable team, queue or person. The decision considers the nature of the issue, required expertise, relevant priority and the intended owner's responsibilities. Handoffs retain the context needed to continue handling the request. The outcome is clear accountability, not an assumption that placing work in a queue completes it.

### Reassign a case in Dynamics 365 Customer Service (20.30.010.010)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Customer Service; Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Functional areas > Customer experience > Contact center > Customer service

In Dynamics 365 Customer Service, a case coordinator transfers responsibility for an existing case to a suitable recipient. The handoff preserves the issue context and unfinished work rather than creating a second case for the same concern. The outcome is clear accountability, not an assumption that placing work in a queue completes it.

### Reassign a case in Dynamics 365 Supply Chain Management (20.30.010.020)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management; Business Central; Field Service; Finance
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

In Dynamics 365 Supply Chain Management, a case coordinator transfers responsibility for an existing case to a suitable recipient. The handoff preserves the issue context and unfinished work rather than creating a second case for the same concern. The outcome is clear accountability, not an assumption that placing work in a queue completes it.

#### Work with cases (Reassign a case in Dynamics 365 Supply Chain Management) (20.30.010.020.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

A case coordinator transfers responsibility for an existing Supply Chain Management case. The decision considers the issue, current progress and intended receiving owner. Relevant case context needs to remain understandable at the handoff. The outcome is a clear responsibility change rather than creation of a replacement case. Service coordinators use assignment decisions to maintain accountability for open work. Ownership of a support case is separate from allocation of a field-service booking.

Questions to ask include why reassignment occurs and how the receiving owner becomes aware of unfinished work? Listen for indicators such as cases moved without context, repeated reassignment and responsibility unclear after transfer.

Test cases:

- `20.30.010.020.010.010` View a Cases record — An existing record on the All cases page is required.

### Reassign a CAPA case in Dynamics 365 Supply Chain Management (20.30.010.030)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management; Business Central; Field Service; Finance
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

In Dynamics 365 Supply Chain Management, a quality coordinator transfers responsibility for an existing CAPA case. The handoff preserves investigation context and accountability for outstanding corrective or preventive work. The outcome is clear accountability, not an assumption that placing work in a queue completes it.

#### Work with CAPA cases (Reassign a CAPA case in Dynamics 365 Supply Chain Management) (20.30.010.030.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

A quality coordinator reassigns an existing CAPA case to an appropriate recipient. The decision reflects the expertise and responsibility needed for the quality issue. Review considers open activities and the context the next owner needs. The outcome maintains continuity of corrective and preventive work through an ownership change. Service coordinators use assignment decisions to maintain accountability for open work. Ownership of a support case is separate from allocation of a field-service booking.

Questions to ask include which CAPA circumstances require reassignment and how open quality actions are handed over? Listen for indicators such as quality investigations stalled by reassignment and important corrective actions losing an accountable owner.

Test cases:

- `20.30.010.030.010.010` View a Cases record — An existing record on the All cases page is required.

### Offer a callback that preserves queue position in Dynamics 365 Contact Center (20.30.010.040)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/configure-customer-first-callback
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/show-queue
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-direct-callback

In Dynamics 365 Contact Center, service staff offer a callback as an alternative to continuing to wait for assistance. They clarify the expected follow-up and queue context without treating it as a resource booking for delivered service. The outcome is clear accountability, not an assumption that placing work in a queue completes it.

### Convert voicemail into a routed conversation in Dynamics 365 Contact Center (20.30.010.060)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-voicemail
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/manage-voicemails

In Dynamics 365 Contact Center, service staff bring actionable voicemail into the conversation-handling path. They retain the caller and request context needed to decide the appropriate follow-up. The outcome is clear accountability, not an assumption that placing work in a queue completes it.

#### Turn a voicemail into conversations in Dynamics 365 Contact Center (20.30.010.060.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-voicemail

A representative reviews voicemail that needs continuing service attention. The voicemail supplies the starting context for a conversation that can be handled by the service team. Review considers the customer, request and appropriate follow-up path. The outcome brings the message into service handling without implying that transcription alone resolves the request. Service coordinators use assignment decisions to maintain accountability for open work. Ownership of a support case is separate from allocation of a field-service booking.

Questions to ask include how actionable voicemail is identified and how unclear or duplicate messages are handled? Listen for indicators such as voicemail left outside normal service work and follow-up attempted without enough customer context.

Test cases:

- `20.30.010.060.010.010` Review a voicemail and its regarding record in Dynamics 365 Contact Center — Design only; do not save, send or place a call. An existing voicemail is required.

### Route social and custom messaging channels in Dynamics 365 Contact Center (20.30.010.070)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/extend/configure-custom-messaging-channel
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-custom-channel
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-facebook-channel
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-line-channel
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/facebook-channel-setup-faq
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/migrate-config-data-for-custom-channel
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/routing-trigger-automatic
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/facebook

In Dynamics 365 Contact Center, service staff review the social or custom-channel context accompanying a request and direct it into service handling. A linked channel profile supplies context without establishing unrestricted authority over an account. The outcome is clear accountability, not an assumption that placing work in a queue completes it.

#### Review social and custom channel profiles linked to conversations in Dynamics 365 Contact Center (20.30.010.070.010)

- Work item type: System process
- Type: Master data
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-custom-channel

A representative reviews the social or custom-channel profile associated with a conversation. The profile supplies channel-specific context for the incoming request. Review considers whether it relates to the intended customer and interaction. The outcome supports appropriate handling without treating a channel profile as verified account authority. Service coordinators use assignment decisions to maintain accountability for open work. Ownership of a support case is separate from allocation of a field-service booking.

Questions to ask include how profiles are related to customers and how ambiguous or conflicting identities are handled? Listen for indicators such as incorrect profile associations and channel identity mistaken for authenticated customer identity.

Test cases:

- `20.30.010.070.010.010` View the channel and source of a social profile in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing social profile is required.

### Activate emergency routing in Dynamics 365 Contact Center (20.30.010.080)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

In Dynamics 365 Contact Center, operations staff invoke the intended routing response to a service disruption. They distinguish emergency handling from normal hours and planned overflow, including responsibility for returning to ordinary service. The outcome is clear accountability, not an assumption that placing work in a queue completes it.

### Assign a case to a team/individual in Dynamics 365 Customer service (20.30.010.100)

- Work item type: Scenario
- Type: Transactional
- Status: 30 - Updated
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service

In Dynamics 365 Customer service, a case coordinator assigns a request to the team or person expected to progress it. The decision considers the issue and the responsibility needed for the next stage of work. The outcome is clear accountability, not an assumption that placing work in a queue completes it.

### Assign a case to a queue in Dynamics 365 Customer Service (20.30.010.200)

- Work item type: Scenario
- Type: Transactional
- Status: 60 - Deprecated
- Products: Customer Service
- Alt. sequence: 20.30.010.100
- Functional area: Functional areas > Customer experience > Contact center > Customer service

### Assign a case to a team/individual in Dynamics 365 Supply Chain Management (20.30.010.300)

- Work item type: Scenario
- Type: Transactional
- Status: 30 - Updated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

In Dynamics 365 Supply Chain Management, a case coordinator assigns a request to the team or person expected to progress it. The decision considers the issue and the responsibility needed for the next stage of work. The outcome is clear accountability, not an assumption that placing work in a queue completes it.

#### Work with cases (Assign a case to a team/individual in Dynamics 365 Supply Chain Management) (20.30.010.300.100)

- Work item type: System process
- Type: Transactional
- Status: 30 - Updated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

A case coordinator assigns responsibility for a Supply Chain Management case to a team or individual. The choice reflects the nature of the issue and the responsibility needed to progress it. Review considers whether the recipient can take ownership of the outstanding work. The outcome identifies who is accountable for the next stage of handling. Service coordinators use assignment decisions to maintain accountability for open work. Ownership of a support case is separate from allocation of a field-service booking.

Questions to ask include how assignment destinations are chosen and how teams accept or redirect unsuitable work? Listen for indicators such as unowned cases, assignments based only on availability and repeated transfer between teams.

Test cases:

- `20.30.010.300.100.200` View a Cases record — An existing record on the All cases page is required.

### Assign a case to a queue in Dynamics 365 Supply Chain Management (20.30.010.400)

- Work item type: Scenario
- Type: Transactional
- Status: 30 - Updated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

In Dynamics 365 Supply Chain Management, a case coordinator places a case in an appropriate shared work queue. The queue organizes pending work while individual responsibility still needs to be understandable. The outcome is clear accountability, not an assumption that placing work in a queue completes it.

#### Work with cases (Assign a case to a queue in Dynamics 365 Supply Chain Management) (20.30.010.400.100)

- Work item type: System process
- Type: Transactional
- Status: 30 - Updated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

A case coordinator places a Supply Chain Management case in an appropriate queue. The queue represents a shared destination for work awaiting handling. Review considers its service purpose and the issue recorded on the case. The outcome organizes pending work without assuming that queue placement alone assigns a named owner. Service coordinators use assignment decisions to maintain accountability for open work. Ownership of a support case is separate from allocation of a field-service booking.

Questions to ask include which queue should receive each type of case and who monitors unclaimed work? Listen for indicators such as cases accumulating in unattended queues and queue assignment confused with individual accountability.

Test cases:

- `20.30.010.400.100.200` View a Cases record — An existing record on the All cases page is required.

### Assign a CAPA case to a CAPA worker group or worker in Dynamics 365 Supply Chain Management (20.30.010.500)

- Work item type: Scenario
- Type: Transactional
- Status: 30 - Updated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents
https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/capa-overview

In Dynamics 365 Supply Chain Management, a quality coordinator assigns a CAPA case to a worker group or worker. The decision relates the quality concern to the responsibility needed for investigation and follow-up action. The outcome is clear accountability, not an assumption that placing work in a queue completes it.

#### Work with CAPA cases (Assign a CAPA case to a CAPA worker group or worker in Dynamics 365 Supply Chain Management) (20.30.010.500.100)

- Work item type: System process
- Type: Transactional
- Status: 30 - Updated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents
https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/capa-manage-cases
https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/capa-overview

A quality coordinator assigns a CAPA case to a worker group or worker. The assignment reflects the quality responsibility needed to investigate and act on the issue. Review considers the distinction between shared group responsibility and individual ownership. The outcome gives corrective and preventive work an identifiable handling destination. Service coordinators use assignment decisions to maintain accountability for open work. Ownership of a support case is separate from allocation of a field-service booking.

Questions to ask include how CAPA group and worker assignments are chosen and how responsibility is acknowledged? Listen for indicators such as quality cases without a responsible worker and group membership mistaken for accepted case ownership.

Test cases:

- `20.30.010.500.100.200` View a Cases record — An existing record on the All cases page is required.

### Prepare a case escalation handoff package with Copilot Cowork (20.30.010.600)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/

Service teams use Copilot Cowork to assemble an escalation handoff package with the case timeline, likely cause, applicable policy, recommended next steps, customer communications, and an action register. The receiving team gets a complete record and can act without repeating earlier investigation.

## Capture service requests (20.30.020.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Copilot Cowork; Customer Service
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Functional area: Business process catalog > Contact to resolution
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases

Service staff record the information needed to understand and investigate a request. They relate the issue to the relevant parties, products, transactions, conversations and supporting material. Known facts are distinguished from incomplete details or unconfirmed explanations. The outcome is a usable request record without requiring every contact to become a duplicate case.

### Create a case for a product return/exchange in Dynamics 365 Supply Chain Management (20.30.020.010)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management; Business Central; Field Service; Finance
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

In Dynamics 365 Supply Chain Management, a case worker records a customer concern about a product return or exchange. The case retains the relevant product and transaction context without itself authorizing or posting the return. The outcome is a usable request record without requiring every contact to become a duplicate case.

#### Work with cases (Create a case for a product return/exchange in Dynamics 365 Supply Chain Management) (20.30.020.010.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

A case worker records a service issue concerning a product return or exchange. The case relates the customer's concern to the relevant product and transaction context. Review distinguishes managing the issue from authorizing or posting the return itself. The outcome provides a case record from which the return-related investigation can proceed. Request information distinguishes the service issue from the business records it concerns. The receiving team uses that context to decide who should investigate and what further information is needed.

Questions to ask include what return context is needed and which team decides the subsequent transaction or remedy? Listen for indicators such as cases opened without the related transaction and support handling confused with return authorization.

Test cases:

- `20.30.020.010.010.010` View a Cases record — An existing record on the All cases page is required.

### Create a case from a chat in Dynamics 365 Customer Service (20.30.020.020)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Customer Service; Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/automatically-create-case-from-email

In Dynamics 365 Customer Service, a representative records a service issue arising during chat when continuing case handling is needed. The case preserves relevant conversation context rather than treating every chat as a separate persistent issue. The outcome is a usable request record without requiring every contact to become a duplicate case.

### Create a case from a phone call in Dynamics 365 Customer Service (20.30.020.030)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Customer Service; Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Functional areas > Customer experience > Contact center > Customer service

In Dynamics 365 Customer Service, a representative records a service issue identified during a telephone conversation. The record distinguishes what the caller reported from conclusions that still require investigation. The outcome is a usable request record without requiring every contact to become a duplicate case.

### Create a case from a portal request in Dynamics 365 Customer Service (20.30.020.040)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Customer Service; Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/set-up-queues-manage-activities-cases
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/customer-service-hub-user-guide-create-a-case
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/use-case-creation-agent

In Dynamics 365 Customer Service, service staff bring a portal-submitted request into case handling when appropriate. They retain the requester's supplied context and identify information that still needs clarification. The outcome is a usable request record without requiring every contact to become a duplicate case.

### Create a case from an email in Dynamics 365 Customer Service (20.30.020.050)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Customer Service; Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/arc-email-sub-chg
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/arc-multiple-cases
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/automatically-create-case-from-email
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/set-up-queues-manage-activities-cases
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/use-case-creation-agent
https://learn.microsoft.com/en-us/troubleshoot/dynamics-365/customer-service/email/incoming-email-not-converted-case

In Dynamics 365 Customer Service, service staff record a request received by email and relate it to existing correspondence where appropriate. They distinguish a new issue from a continuation of work already represented by a case. The outcome is a usable request record without requiring every contact to become a duplicate case.

### Create a customer case manually in Dynamics 365 Customer Service (20.30.020.060)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Customer Service; Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Functional areas > Customer experience > Contact center > Customer service

In Dynamics 365 Customer Service, a representative records a customer issue directly when it needs case-based handling. The record identifies the concern and relevant customer context without implying that intake has resolved the request. The outcome is a usable request record without requiring every contact to become a duplicate case.

### Create a case manually for a disputed invoice in Dynamics 365 Customer Service (20.30.020.070)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Customer Service; Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Functional areas > Customer experience > Contact center > Customer service

In Dynamics 365 Customer Service, a case worker records a customer concern involving a disputed invoice. The case supports investigation and coordination without itself deciding the dispute or changing the financial transaction. The outcome is a usable request record without requiring every contact to become a duplicate case.

### Create a case manually for a product return/exchange in Dynamics 365 Customer Service (20.30.020.080)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Customer Service; Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Functional areas > Customer experience > Contact center > Customer service

In Dynamics 365 Customer Service, a case worker records a customer concern about a product return or exchange. The case retains the relevant product and transaction context without itself authorizing or posting the return. The outcome is a usable request record without requiring every contact to become a duplicate case.

### Create a case manually for an item warranty in Dynamics 365 Customer Service (20.30.020.090)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Customer Service; Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Functional areas > Customer experience > Contact center > Customer service

In Dynamics 365 Customer Service, a case worker records an issue concerning an item's warranty. The record captures the product and reported concern while leaving coverage and remedy decisions to the appropriate assessment. The outcome is a usable request record without requiring every contact to become a duplicate case.

### Capture and maintain case information in Dynamics 365 Customer Service (20.30.020.100)

- Work item type: Scenario
- Type: Transactional
- Status: 30 - Updated
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service

In Dynamics 365 Customer Service, representatives maintain case details, supporting documents, related records and progress context. The information enables subsequent participants to understand the request without repeating the customer's initial explanation. The outcome is a usable request record without requiring every contact to become a duplicate case.

#### Attach documents to a case in Dynamics 365 Customer Service (20.30.020.100.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service

A case worker attaches supporting documents to a Customer Service case. The documents should help explain or investigate the issue. Review considers relevance and the relationship between the material and the request. The outcome makes useful support material available with the case without treating an attachment as a verified conclusion. Request information distinguishes the service issue from the business records it concerns. The receiving team uses that context to decide who should investigate and what further information is needed.

Questions to ask include which documents are useful and how outdated or unrelated material is identified? Listen for indicators such as missing supporting material, duplicate attachments and important context held outside the case.

#### Create relationships to other records in Dynamics 365 Customer Service (20.30.020.100.020)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service

A case worker relates a Customer Service case to other relevant records. The relationship expresses how those records contribute to understanding the request. Review distinguishes a meaningful business relationship from a coincidental similarity. The outcome gives investigators access to connected context without creating a duplicate issue. Request information distinguishes the service issue from the business records it concerns. The receiving team uses that context to decide who should investigate and what further information is needed.

Questions to ask include which record relationships matter and how incorrect or ambiguous associations are corrected? Listen for indicators such as cases linked to unrelated records and investigators repeatedly searching for the same context.

#### Update the timeline on a case in Dynamics 365 Customer Service (20.30.020.100.030)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service

A case worker updates the case timeline with relevant progress and communication context. The timeline helps subsequent participants understand what has happened. Review considers what is complete, what remains open and which commitments were made. The outcome supports continuity without replacing the underlying business records with an unsupported narrative. Request information distinguishes the service issue from the business records it concerns. The receiving team uses that context to decide who should investigate and what further information is needed.

Questions to ask include which events need to be visible and who maintains the record of important commitments? Listen for indicators such as missing progress history, conflicting notes and customers repeating information to each new representative.

### Create a case manually to manage new product introduction in Dynamics 365 Supply Chain Management (20.30.020.110)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management; Business Central; Field Service; Finance
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

In Dynamics 365 Supply Chain Management, a case worker records a service or coordination concern related to new product introduction. The case identifies the product context while remaining distinct from the process that develops or releases the product. The outcome is a usable request record without requiring every contact to become a duplicate case.

#### Work with cases (Create a case manually to manage new product introduction in Dynamics 365 Supply Chain Management) (20.30.020.110.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

A case worker records an issue or coordination need related to a new product introduction. The case links the service concern with the relevant product context. Review distinguishes case management from the activities that create or release the product. The outcome provides an accountable place to investigate the introduction-related request. Request information distinguishes the service issue from the business records it concerns. The receiving team uses that context to decide who should investigate and what further information is needed.

Questions to ask include which introduction issues need case handling and who coordinates the affected product teams? Listen for indicators such as product launch concerns scattered across messages and cases with no identifiable product context.

Test cases:

- `20.30.020.110.010.010` View a Cases record — An existing record on the All cases page is required.

### Create a case manually from manager self-service in Dynamics 365 Human Resources (20.30.020.120)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Human Resources; Business Central; Field Service; Finance; Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Human resources > Human resources > Task management
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

In Dynamics 365 Human Resources, a manager submits a case through the manager self-service context. The request captures the concern and appropriate organizational information without completing a human-resources decision by implication. The outcome is a usable request record without requiring every contact to become a duplicate case.

#### Work with cases (Create a case manually from manager self-service in Dynamics 365 Human Resources) (20.30.020.120.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Human Resources
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Human resources > Human resources > Task management
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

A manager records a service request through the manager self-service context. The case captures the concern and the organizational context needed for handling. Review considers which information is appropriate to share with the receiving team. The outcome initiates case work rather than completing a human-resources decision. Request information distinguishes the service issue from the business records it concerns. The receiving team uses that context to decide who should investigate and what further information is needed.

Questions to ask include which manager requests become cases and how sensitive or incomplete information is handled? Listen for indicators such as informal requests with no owner and case details shared more widely than their purpose requires.

Test cases:

- `20.30.020.120.010.010` View a Cases record — An existing record on the All cases page is required.

### Create a case manually related to a supplier in Dynamics 365 Supply Chain Management (20.30.020.130)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management; Business Central; Field Service; Finance
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

In Dynamics 365 Supply Chain Management, a case worker records an issue relating to a supplier. The case organizes the concern and its business context separately from supplier-master maintenance or a purchasing transaction. The outcome is a usable request record without requiring every contact to become a duplicate case.

#### Work with cases (Create a case manually related to a supplier in Dynamics 365 Supply Chain Management) (20.30.020.130.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

A case worker records a service issue related to a supplier. The case identifies the supplier relationship and the matter needing investigation. Review separates the support concern from any purchasing or supplier-master transaction. The outcome gives the responsible team an organized supplier-related request. Request information distinguishes the service issue from the business records it concerns. The receiving team uses that context to decide who should investigate and what further information is needed.

Questions to ask include which supplier issues need a case and how the related business records are identified? Listen for indicators such as supplier concerns spread across unrelated records and purchasing actions assumed from opening a case.

Test cases:

- `20.30.020.130.010.010` View a Cases record — An existing record on the All cases page is required.

### Create a case manually related to a quality issue in Dynamics 365 Supply Chain Management (20.30.020.140)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management; Business Central; Field Service; Finance
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

In Dynamics 365 Supply Chain Management, a case worker records a quality-related issue that needs investigation or coordination. The record identifies the affected context without asserting a root cause or an approved corrective action. The outcome is a usable request record without requiring every contact to become a duplicate case.

#### Work with cases (Create a case manually related to a quality issue in Dynamics 365 Supply Chain Management) (20.30.020.140.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

A case worker records a quality-related issue in a service case. The case captures the concern and the business context required for investigation. Review considers whether further quality procedures are needed beyond ordinary case handling. The outcome records the issue without asserting that opening the case completes a quality assessment. Request information distinguishes the service issue from the business records it concerns. The receiving team uses that context to decide who should investigate and what further information is needed.

Questions to ask include how quality concerns are recognized and when another quality process must become involved? Listen for indicators such as quality issues treated as routine questions and cases missing the affected product or transaction context.

Test cases:

- `20.30.020.140.010.010` View a Cases record — An existing record on the All cases page is required.

### Create a case manually for a production order in Dynamics 365 Supply Chain Management (20.30.020.150)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management; Business Central; Field Service; Finance
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

In Dynamics 365 Supply Chain Management, a case worker records an issue associated with a production order. The case preserves relevant manufacturing context without changing or completing the production transaction. The outcome is a usable request record without requiring every contact to become a duplicate case.

#### Work with cases (Create a case manually for a production order in Supply Chain Management) (20.30.020.150.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

A case worker records a service issue associated with a production order. The case relates the concern to the production work involved. Review distinguishes investigation of the issue from changing or completing the production order. The outcome gives the receiving team the context needed to coordinate further action. Request information distinguishes the service issue from the business records it concerns. The receiving team uses that context to decide who should investigate and what further information is needed.

Questions to ask include which production-order issues require case handling and who owns the operational response? Listen for indicators such as cases with unclear production references and manufacturing actions assumed from a support note.

Test cases:

- `20.30.020.150.010.010` View a Cases record — An existing record on the All cases page is required.

### Create a case manually related to a project in Dynamics 365 Project Operations (20.30.020.160)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Project Operations; Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Functional areas > Finance > Accounts receivable > Project financials

In Dynamics 365 Project Operations, a case worker records a service concern related to a project. The record supplies project context for investigation without substituting for project planning or execution. The outcome is a usable request record without requiring every contact to become a duplicate case.

### Create a case related to purchases in Dynamics 365 Supply Chain Management (20.30.020.170)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management; Business Central; Field Service; Finance
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

In Dynamics 365 Supply Chain Management, a case worker records a request relating to purchasing activity. Relevant purchase context helps identify the responsible team without implying approval or posting of a purchasing transaction. The outcome is a usable request record without requiring every contact to become a duplicate case.

#### Work with cases (Create a case related to purchases in Dynamics 365 Supply Chain Management) (20.30.020.170.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

A case worker records a service request related to purchasing activity. The case captures the purchasing context that explains the issue. Review distinguishes the request from approval or posting of a purchasing transaction. The outcome supports investigation by the team responsible for the purchasing concern. Request information distinguishes the service issue from the business records it concerns. The receiving team uses that context to decide who should investigate and what further information is needed.

Questions to ask include which purchasing records are needed and how responsibility passes between service and procurement? Listen for indicators such as cases missing purchase context and unresolved requests circulating between procurement and support.

Test cases:

- `20.30.020.170.010.010` View a Cases record — An existing record on the All cases page is required.

### Create a CAPA case in Dynamics 365 Supply Chain Management (20.30.020.180)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management; Business Central; Field Service; Finance
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents
https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/capa-manage-cases

In Dynamics 365 Supply Chain Management, a quality worker establishes a CAPA case for a concern requiring corrective or preventive attention. The record states the issue and investigation context without determining the cause in advance. The outcome is a usable request record without requiring every contact to become a duplicate case.

#### Work with CAPA cases (Create a CAPA case in Dynamics 365 Supply Chain Management) (20.30.020.180.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents
https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/capa-manage-cases
https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/capa-overview
https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/capa-set-up-case-components

A quality worker creates a CAPA case for an issue requiring corrective or preventive attention. The case records the concern and the context needed to begin investigation. Review distinguishes opening the case from determining root cause or approving a corrective action. The outcome establishes an accountable record for the quality work. Request information distinguishes the service issue from the business records it concerns. The receiving team uses that context to decide who should investigate and what further information is needed.

Questions to ask include which issues justify a CAPA case and how duplicate or related investigations are recognized? Listen for indicators such as CAPA cases opened without a clear problem and corrective action assumed before investigation.

Test cases:

- `20.30.020.180.010.010` View a Cases record — An existing record on the All cases page is required.

### Assess spoken intent for assisted conversations in Dynamics 365 Contact Center (20.30.020.190)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

In Dynamics 365 Contact Center, a representative assesses the intent of a voice interaction using the conversation and available summary. Generated wording is checked against relevant context rather than treated as an authoritative statement of the customer's needs. The outcome is a usable request record without requiring every contact to become a duplicate case.

#### Review the conversation summary for a voice call in Dynamics 365 Contact Center (20.30.020.190.010)

- Work item type: System process
- Type: Analytical
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A representative reviews the summary associated with a voice conversation. The summary supplies an initial view of the customer's request and the interaction so far. Review compares important details with the available conversation context. The outcome supports understanding of spoken intent without treating generated wording as an authoritative case record. Request information distinguishes the service issue from the business records it concerns. The receiving team uses that context to decide who should investigate and what further information is needed.

Questions to ask include which summary details influence handling and how inaccuracies or missing commitments are corrected? Listen for indicators such as representatives relying on an incorrect summary and important request details lost between voice and case handling.

Test cases:

- `20.30.020.190.010.010` View the summary, issue and customer for a voice conversation in Dynamics 365 Contact Center — Design only; do not save, send or place a call. An existing voice conversation is required.

### Capture and maintain case information in Dynamics 365 Supply Chain Management (20.30.020.200)

- Work item type: Scenario
- Type: Transactional
- Status: 30 - Updated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

In Dynamics 365 Supply Chain Management, case workers maintain details, notes, documents and relevant record relationships for a Supply Chain Management case. The information supports investigation while preserving the distinction between the issue and the affected operational records. The outcome is a usable request record without requiring every contact to become a duplicate case.

#### Attach documents to a case  in Dynamics 365 Supply Chain Management (20.30.020.200.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

A case worker attaches relevant documents to a Supply Chain Management case. Supporting material is associated with the issue it helps explain. Review considers whether the document is current and appropriate for the receiving team. The outcome keeps useful investigation material with the case rather than in a separate informal exchange. Request information distinguishes the service issue from the business records it concerns. The receiving team uses that context to decide who should investigate and what further information is needed.

Questions to ask include which supporting documents are needed and how their relevance and currency are assessed? Listen for indicators such as missing attachments, obsolete supporting material and investigation evidence held only in email.

Test cases:

- `20.30.020.200.010.010` View a Cases record — An existing record on the All cases page is required.

#### Add notes to a case in Dynamics 365 Supply Chain Management (20.30.020.200.020)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

A case worker records notes explaining a Supply Chain Management case. Notes clarify the concern, investigation context or progress that another participant needs. Review distinguishes observations from conclusions that have not yet been established. The outcome supports a shared understanding of the case without changing the related operational transaction. Request information distinguishes the service issue from the business records it concerns. The receiving team uses that context to decide who should investigate and what further information is needed.

Questions to ask include what information belongs in notes and how important corrections are communicated? Listen for indicators such as contradictory notes, unexplained abbreviations and observations presented as confirmed causes.

Test cases:

- `20.30.020.200.020.010` View a Cases record — An existing record on the All cases page is required.

#### Create relationships to other records in Dynamics 365 Supply Chain Management (20.30.020.200.030)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

A case worker associates a Supply Chain Management case with other relevant records. The relationship explains which products, parties or transactions matter to the request. Review considers whether the association accurately represents the issue. The outcome supports investigation while preserving the distinction between the case and the underlying records. Request information distinguishes the service issue from the business records it concerns. The receiving team uses that context to decide who should investigate and what further information is needed.

Questions to ask include which relationships are useful and who corrects an association to the wrong business record? Listen for indicators such as missing transaction context and unrelated records linked merely because they share a customer or item.

Test cases:

- `20.30.020.200.030.010` View a Cases record — An existing record on the All cases page is required.

#### Work with cases (Capture details about a case in Dynamics 365 Supply Chain Management) (20.30.020.200.100)

- Work item type: System process
- Type: Transactional
- Status: 30 - Updated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

A case worker captures the business details needed to understand a Supply Chain Management case. The information explains the issue, affected context and current handling needs. Review identifies what is known and what still requires clarification. The outcome is an actionable case record rather than a completed investigation. Request information distinguishes the service issue from the business records it concerns. The receiving team uses that context to decide who should investigate and what further information is needed.

Questions to ask include which details the receiving team needs and how incomplete or disputed information is recorded? Listen for indicators such as cases opened with only a short title and investigations delayed by missing business context.

Test cases:

- `20.30.020.200.100.200` View a Cases record — An existing record on the All cases page is required.

### Start chat with customer and journey context in Dynamics 365 Contact Center (20.30.020.210)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

In Dynamics 365 Contact Center, a representative begins or continues chat using relevant customer and journey context. Supporting documents and interaction history clarify the issue without establishing authentication solely from record recognition. The outcome is a usable request record without requiring every contact to become a duplicate case.

#### Review the customer and journey context on an active conversation in Dynamics 365 Contact Center (20.30.020.210.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A representative reviews customer and journey context during an active conversation. The review considers how the current request relates to earlier interactions. Relevant history can clarify the issue without proving the customer's identity or desired outcome. The result informs intake and avoids assuming every conversation is a new unrelated request. Request information distinguishes the service issue from the business records it concerns. The receiving team uses that context to decide who should investigate and what further information is needed.

Questions to ask include which journey information affects assistance and how inconsistent history is resolved? Listen for indicators such as duplicate requests, repeated questions and prior interaction context used without checking relevance.

Test cases:

- `20.30.020.210.010.010` View the customer profile and context on an active conversation in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing conversation on the channel is required.

#### Receive documents during chat in Dynamics 365 Contact Center (20.30.020.210.020)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A representative receives supporting documents during a chat conversation. The material is considered in relation to the request being discussed. Review distinguishes receipt of a document from confirmation that its contents are correct. The outcome provides additional context for the service issue without promising a particular storage or validation mechanism. Request information distinguishes the service issue from the business records it concerns. The receiving team uses that context to decide who should investigate and what further information is needed.

Questions to ask include which documents customers may provide and how unclear or irrelevant material is handled? Listen for indicators such as documents received without request context and attachments treated as verified evidence without review.

Test cases:

- `20.30.020.210.020.010` View a note attached to a conversation transcript in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. A transcript note is required.

### Handle email intake and reply correlation in Dynamics 365 Contact Center (20.30.020.230)

- Work item type: Scenario
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

In Dynamics 365 Contact Center, service staff relate inbound email replies to the relevant customer and request context. Ambiguous associations are clarified rather than creating duplicate work or assuming that an email address verifies the sender. The outcome is a usable request record without requiring every contact to become a duplicate case.

#### Correlate inbound email replies to the existing customer record in Dynamics 365 Contact Center (20.30.020.230.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A representative reviews how an inbound email reply relates to an existing customer record. The review distinguishes a continuation of known correspondence from a separate request. Ambiguous associations need clarification before the context is relied upon. The outcome supports continuity without assuming that an email address authenticates the sender. Request information distinguishes the service issue from the business records it concerns. The receiving team uses that context to decide who should investigate and what further information is needed.

Questions to ask include how replies are associated with customers and how duplicate or uncertain matches are handled? Listen for indicators such as email attached to the wrong customer and repeated requests created from continuing correspondence.

Test cases:

- `20.30.020.230.010.010` View the regarding record of an email in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing email regarding a record is required.

### Capture and maintain CAPA case information in Dynamics 365 Supply Chain Management (20.30.020.300)

- Work item type: Scenario
- Type: Transactional
- Status: 30 - Updated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents
https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/capa-manage-cases

In Dynamics 365 Supply Chain Management, quality workers maintain the details, supporting material, relationships and activities associated with a CAPA case. The record distinguishes observations and outstanding work from confirmed findings or verified corrective outcomes. The outcome is a usable request record without requiring every contact to become a duplicate case.

#### Attach documents to a CAPA case in Dynamics 365 Supply Chain Management (20.30.020.300.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents
https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/capa-manage-cases

A quality worker attaches supporting documents to a CAPA case. The material provides context for investigation or follow-up actions. Review considers its relationship to the quality issue and the work already recorded. The outcome keeps relevant documentation with the CAPA record without presenting it as an approved finding. Request information distinguishes the service issue from the business records it concerns. The receiving team uses that context to decide who should investigate and what further information is needed.

Questions to ask include which documents support CAPA work and how superseded or disputed material is identified? Listen for indicators such as quality evidence held outside the case and obsolete documents used in an investigation.

Test cases:

- `20.30.020.300.010.010` View a Cases record — An existing record on the All cases page is required.

#### Add notes to a CAPA case in Dynamics 365 Supply Chain Management (20.30.020.300.020)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents
https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/capa-manage-cases

A quality worker records notes relevant to a CAPA case. Notes explain observations, investigation context and progress for other participants. Review distinguishes a suspected cause from a confirmed finding. The outcome maintains a useful quality-work narrative without approving corrective action merely through a note. Request information distinguishes the service issue from the business records it concerns. The receiving team uses that context to decide who should investigate and what further information is needed.

Questions to ask include how observations and confirmed findings are distinguished and who communicates important corrections? Listen for indicators such as unsupported conclusions in notes and investigation context lost when responsibility changes.

Test cases:

- `20.30.020.300.020.010` View a Cases record — An existing record on the All cases page is required.

#### Create relationships from CAPA case to other records in Dynamics 365 Supply Chain Management (20.30.020.300.030)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents
https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/capa-manage-cases

A quality worker relates a CAPA case to relevant business records. These associations help explain which products, transactions or other cases concern the quality issue. Review considers whether each relationship is accurate and useful for investigation. The outcome supports traceability without merging distinct investigations by implication. Request information distinguishes the service issue from the business records it concerns. The receiving team uses that context to decide who should investigate and what further information is needed.

Questions to ask include which records establish meaningful CAPA context and how incorrect relationships are corrected? Listen for indicators such as missing traceability, unrelated cases linked together and uncertainty about which transaction is affected.

Test cases:

- `20.30.020.300.030.010` View a Cases record — An existing record on the All cases page is required.

#### Update the timeline on a CAPA case and activities in Dynamics 365 Supply Chain Management (20.30.020.300.040)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents
https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/capa-manage-cases

A quality worker updates the timeline and activities associated with a CAPA case. The record helps participants understand completed work and outstanding responsibilities. Review considers whether important investigation and follow-up context is visible. The outcome supports continuity without equating a recorded activity with successful corrective action. Request information distinguishes the service issue from the business records it concerns. The receiving team uses that context to decide who should investigate and what further information is needed.

Questions to ask include which events and activities must be recorded and who keeps outstanding work current? Listen for indicators such as stale CAPA activities, missing investigation history and completed tasks mistaken for verified effectiveness.

Test cases:

- `20.30.020.300.040.010` View a Cases record — An existing record on the All cases page is required.

#### Work with CAPA cases (Capture details about a CAPA case in Dynamics 365 Supply Chain Management) (20.30.020.300.100)

- Work item type: System process
- Type: Transactional
- Status: 30 - Updated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents
https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/capa-manage-cases

A quality worker captures the details needed to understand a CAPA case. The record explains the issue, affected business context and reason for corrective or preventive attention. Review identifies missing information before subsequent investigation relies on it. The outcome establishes useful case context rather than determining the root cause in advance. Request information distinguishes the service issue from the business records it concerns. The receiving team uses that context to decide who should investigate and what further information is needed.

Questions to ask include what information is needed to begin CAPA investigation and how uncertainty is recorded? Listen for indicators such as vague problem statements, missing affected-record context and root cause asserted before investigation.

Test cases:

- `20.30.020.300.100.200` View a Cases record — An existing record on the All cases page is required.

### Prepare a case intake brief with Service for Cowork (20.30.020.400)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins

Service representatives use Copilot Cowork with the Service for Cowork plugin to prepare a case intake brief that brings together the customer profile, case history, entitlement and service-level status, and recent conversations. The representative reviews the brief before the next customer interaction, so that it starts with full context.

### Update case details from conversations using Case Management Agent in Dynamics 365 Customer Service (20.30.020.500)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/dynamics365/customer-service/use/use-case-creation-agent

The Case Management Agent in Dynamics 365 Customer Service reads the conversations and emails linked to a case and fills in or updates case fields automatically. Representatives spend less time on data entry, and case records stay complete and current as work progresses.

### Create cases from conversations and email using Case Management Agent in Dynamics 365 Customer Service (20.30.020.600)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/dynamics365/customer-service/use/use-case-creation-agent

The Case Management Agent in Dynamics 365 Customer Service creates cases from chat, digital messaging, and voice conversations and fills in case details from conversations and email. Representatives no longer enter case data manually, and every request is tracked from first contact.

## Create a case from a channel (20.30.030.000)

- Work item type: Process
- Type: Transactional
- Status: 60 - Deprecated
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Alt. sequence: 20.30.020.010; 20.30.020.020; 20.30.020.030; 20.30.020.040; 20.30.020.050
- Functional area: Business process catalog > Contact to resolution

As a Customer Support Manager, I want to ensure that cases are automatically created from various customer channels so that issues are tracked efficiently and resolved promptly.

STEPS TO CREATE A CASE FROM DIFFERENT CHANNELS IN D365 CUSTOMER SERVICE

Cases can be created manually by agents or automatically when customer interactions come from various channels like chat, phone calls, portal requests, emails, and product returns.

--------------------------------------------------------------------------------

STEPS TO CREATE A CASE FROM DIFFERENT CHANNELS

A. CREATE A CASE FROM A CHAT (OMNICHANNEL FOR CUSTOMER SERVICE)

- 1. Enable Omnichannel for Customer Service in Customer Service Admin Center.
- 2. Customer starts a chat session via Live Chat, SMS, or WhatsApp.
- 3. Agent receives the chat in the Omnichannel Agent Dashboard.
- 4. Click Create Case directly from the chat window.
- 5. The system auto-fills:
- Customer Name (if authenticated).
- Case Origin = Chat.
- Conversation Details from the chat.
- 6. Agent enters additional details and clicks Save & Close. The case is now linked to the chat conversation.

--------------------------------------------------------------------------------

B. CREATE A CASE FROM A LIVE PHONE CALL IN OMNICHANNEL

- 1. Open Omnichannel for Customer Service.
- 2. Navigate to the Omnichannel Agent Dashboard.
- 3. When a phone call request arrives, click Accept.
- 4. The call session will open in the conversation panel.
- 5. Click More Actions (⋮) → Create Case.
- 6. A new Case Form will open with the following auto-filled details:
- Customer Name
- Case Origin = Phone Call
- Call Transcript or Notes (if enabled)
- 7. Enter additional details:
- Case Title (brief issue summary).
- Case Type (Inquiry, Complaint, Service Request, etc.).
- Priority (Low, Normal, High, Critical).
- Detailed Description of the issue.
- 8. Assign the case to a specific agent, team, or queue (or let Routing Rules assign it automatically).
- 9. Click Save & Close to link the case to the phone call session. The phone call is logged, and the case is linked for further resolution.

--------------------------------------------------------------------------------

C. CREATE A CASE FROM A PORTAL REQUEST

- 1. Customer submits a request via the Customer Self-Service Portal.
- 2. The system automatically creates a case when the request is submitted.
- 3. The Case Record is auto-populated with:
- Customer Name & Contact Info.
- Case Title & Description (from the form submission).
- Case Origin = Portal.
- 4. Case routing rules assign the case to a team or queue.
- 5. Customer receives an automated email confirmation. The case is now in the system and ready for an agent to process.

--------------------------------------------------------------------------------

D. CREATE A CASE FROM AN EMAIL

- 1. Enable Email-to-Case Automation in Customer Service Admin Center.
- 2. Customer sends an email to a designated support email address.
- 3. The system automatically:
- Creates a Case Record.
- Links the email conversation to the case.
- Sets Case Origin = Email.
- 4. The case is placed in the Email Queue, ready for assignment. Agents can now respond directly from the case record.

### Create a case for a product return/exchange in Dynamics 365 Supply Chain Management (20.30.030.100)

- Work item type: Scenario
- Type: Transactional
- Status: 60 - Deprecated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Alt. sequence: 20.30.020.010
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

As a Customer Support Manager, I want to ensure that cases are automatically created from various customer channels so that issues are tracked efficiently and resolved promptly. STEPS TO CREATE A CASE FROM DIFFERENT CHANNELS IN DYNAMICS 365 CUSTOMER SERVICE Cases can be created manually by agents or automatically when customer interactions come from various channels like chat, phone calls, portal requests, emails, and product returns. -------------------------------------------------------------------------------- STEPS TO CREATE A CASE FROM DIFFERENT CHANNELS A. CREATE A CASE FROM A CHAT (OMNICHANNEL FOR CUSTOMER SERVICE) 1. Enable Omnichannel for Customer Service in Customer Service Admin Center. 2. Customer starts a chat session via Live Chat, SMS, or WhatsApp. 3. Agent receives the chat in the Omnichannel Agent Dashboard. 4. Click Create Case directly from the chat window. 5. The system auto-fills: * Customer Name (if authenticated). * Case Origin = Chat. * Conversation Details from the chat. 6. Agent enters additional details and clicks Save & Close. The case is now linked to the chat conversation. -------------------------------------------------------------------------------- B. CREATE A CASE FROM A LIVE PHONE CALL IN OMNICHANNEL 1. Open Omnichannel for Customer Service. 2. Navigate to the Omnichannel Agent Dashboard. 3. When a phone call request arrives, click Accept. 4. The call session will open in the conversation panel. 5. Click More Actions (⋮) → Create Case. 6. A new Case Form will open with the following auto-filled details: * Customer Name * Case Origin = Phone Call * Call Transcript or Notes (if enabled) 7. Enter additional details: * Case Title (brief issue summary). * Case Type (Inquiry, Complaint, Service Request, etc.). * Priority (Low, Normal, High, Critical). * Detailed Description of the issue. 8. Assign the case to a specific agent, team, or queue (or let Routing Rules assign it automatically). 9. Click Save & Close to link the case to the phone call session. The phone call is logged, and the case is linked for further resolution. -------------------------------------------------------------------------------- C. CREATE A CASE FROM A PORTAL REQUEST 1. Customer submits a request via the Customer Self-Service Portal. 2. The system automatically creates a case when the request is submitted. 3. The Case Record is auto-populated with: * Customer Name & Contact Info. * Case Title & Description (from the form submission). * Case Origin = Portal. 4. Case routing rules assign the case to a team or queue. 5. Customer receives an automated email confirmation. The case is now in the system and ready for an agent to process. -------------------------------------------------------------------------------- D. CREATE A CASE FROM AN EMAIL 1. Enable Email-to-Case Automation in Customer Service Admin Center. 2. Customer sends an email to a designated support email address. 3. The system automatically: * Creates a Case Record. * Links the email conversation to the case. * Sets Case Origin = Email. 4. The case is placed in the Email Queue, ready for assignment. Agents can now respond directly from the case record.

#### Work with cases (Create a case for a product return/exchange in Dynamics 365 Supply Chain Management) (20.30.030.100.100)

- Work item type: System process
- Type: Transactional
- Status: 60 - Deprecated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Alt. sequence: 20.30.020.010.010
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

On the Cases page, perform the work that backs "Create a case for a product return/exchange in Dynamics 365 Supply Chain Management".

Test cases:

- `20.30.030.100.100.200` View a Cases record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Create a case from a chat in Dynamics 365 Customer Service (20.30.030.200)

- Work item type: Scenario
- Type: Transactional
- Status: 60 - Deprecated
- Products: Customer Service
- Alt. sequence: 20.30.020.020
- Functional area: Functional areas > Customer experience > Contact center > Customer service

### Create a case from a phone call in Dynamics 365 Customer Service (20.30.030.300)

- Work item type: Scenario
- Type: Transactional
- Status: 60 - Deprecated
- Products: Customer Service
- Alt. sequence: 20.30.020.030
- Functional area: Functional areas > Customer experience > Contact center > Customer service

### Create a case from a portal request in Dynamics 365 Customer Service (20.30.030.400)

- Work item type: Scenario
- Type: Transactional
- Status: 60 - Deprecated
- Products: Customer Service
- Alt. sequence: 20.30.020.040
- Functional area: Functional areas > Customer experience > Contact center > Customer service

### Create a case from an email in Dynamics 365 Customer Service (20.30.030.500)

- Work item type: Scenario
- Type: Transactional
- Status: 60 - Deprecated
- Products: Customer Service
- Alt. sequence: 20.30.020.050
- Functional area: Functional areas > Customer experience > Contact center > Customer service

## Create a case manually (20.30.040.000)

- Work item type: Process
- Type: Transactional
- Status: 60 - Deprecated
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Alt. sequence: 20.30.020.060; 20.30.020.070; 20.30.020.080; 20.30.020.090; 20.30.020.110; 20.30.020.120; 20.30.020.130; 20.30.020.140; 20.30.020.150; 20.30.020.160; 20.30.020.170; 20.30.020.180
- Functional area: Business process catalog > Contact to resolution

As a Customer Support Agent, I want to manually create cases for different customer concerns so that issues are properly categorized, assigned, and resolved.

STEPS TO MANUALLY CREATE A CASE IN D365 CUSTOMER SERVICE

Creating a case manually ensures that customer issues are properly tracked and assigned, especially for cases such as customer complaints, product returns, and disputed invoices.

--------------------------------------------------------------------------------

- 1. STEPS TO MANUALLY CREATE A CASE

STEP 1: OPEN CUSTOMER SERVICE WORKSPACE

- 1. Navigate to Customer Service Workspace in Dynamics 365.
- 2. Click on Cases from the left navigation panel.
- 3. Click New Case to open the case creation form.

--------------------------------------------------------------------------------

STEP 2: ENTER GENERAL CASE INFORMATION

- 1. Customer Information

- Select Customer Name (Contact or Account).
- Add Primary Contact (if applicable).

- 2. Case Classification

- Case Title → Briefly describe the issue (e.g., "Damaged Product Received").
- Case Type → Select from predefined categories (e.g., Complaint, Product Return, Billing Issue).
- Case Subject → Select a relevant subject (e.g., "Shipping Issues", "Billing Disputes").
- Priority → Set based on urgency (Low, Normal, High, Critical).

- 3. Case Origin

- Choose how the issue was reported (Phone, Email, Chat, Web, In-Person).

--------------------------------------------------------------------------------

STEP 3: CAPTURE SPECIFIC CASE DETAILS BASED ON TYPE

A. EXAMPLE BASED ON CUSTOMER COMPLAINT

- 1. Case Type: Complaint
- 2. Description: Document the customer’s concern in detail.
- 3. Attachments: Upload any supporting files (screenshots, email evidence).
- 4. Resolution Expectations: Document what the customer expects as a resolution.
- 5. Assign Case:
- Assign to Customer Relations Team or a specific agent.
- Use Routing Rules if automated assignment is enabled.
- 6. Click Save & Close or Save & Continue. The customer complaint case is logged and ready for resolution.

--------------------------------------------------------------------------------

B. EXAMPLE BASED ON PRODUCT RETURN CASE

- 1. Case Type: Product Return
- 2. Order Number: Link the case to the corresponding order.
- 3. Reason for Return: Select from predefined options (Defective, Wrong Item, Not Needed).
- 4. Return Process:
- Attach return documents (receipts, images of the product).
- Provide shipping instructions if necessary.
- 5. Assign Case:
- Assign to Returns Processing Team.
- Move the case to a Product Return Queue.
- 6. Click Save & Close. The product return case is created and linked to the order.

--------------------------------------------------------------------------------

C. EXAMPLE BASED ON DISPUTED INVOICE CASE

- 1. Case Type: Billing Issue
- 2. Invoice Number: Enter or search for the disputed invoice.
- 3. Dispute Reason: Select from predefined options (Incorrect Amount, Duplicate Charge, Unauthorized Charge).
- 4. Supporting Evidence: Attach relevant documents (invoice copy, payment receipt, customer email).
- 5. Resolution Process:
- Specify the next steps (review invoice, credit/refund processing).
- Assign case to Billing/Accounts Team.
- 6. Click Save & Close. The disputed invoice case is logged and ready for financial review.

--------------------------------------------------------------------------------

STEP 4: FOLLOW UP & TRACK CASE PROGRESS

- 1. Use Case Timeline to document updates and customer follow-ups.
- 2. Attach relevant Knowledge Base Articles for agent reference.
- 3. Set up SLA tracking to ensure timely resolution.
- 4. If needed, escalate the case to a higher-priority team.

### Create a case manually for a customer complaint in Dynamics 365 Customer Service (20.30.040.100)

- Work item type: Scenario
- Type: Transactional
- Status: 60 - Deprecated
- Products: Customer Service
- Alt. sequence: 20.30.020.060
- Functional area: Functional areas > Customer experience > Contact center > Customer service

As a Customer Support Agent, I want to manually create cases for different customer concerns so that issues are properly categorized, assigned, and resolved. STEPS TO MANUALLY CREATE A CASE IN DYNAMICS 365 CUSTOMER SERVICE Creating a case manually ensures that customer issues are properly tracked and assigned, especially for cases such as customer complaints, product returns, and disputed invoices. --------------------------------------------------------------------------------
- 1. STEPS TO MANUALLY CREATE A CASE STEP 1: OPEN CUSTOMER SERVICE WORKSPACE 1. Navigate to Customer Service Workspace in Dynamics 365. 2. Click on Cases from the left navigation panel. 3. Click New Case to open the case creation form. -------------------------------------------------------------------------------- STEP 2: ENTER GENERAL CASE INFORMATION 1. Customer Information * Select Customer Name (Contact or Account). * Add Primary Contact (if applicable). 2. Case Classification * Case Title → Briefly describe the issue (e.g., "Damaged Product Received"). * Case Type → Select from predefined categories (e.g., Complaint, Product Return, Billing Issue). * Case Subject → Select a relevant subject (e.g., "Shipping Issues", "Billing Disputes"). * Priority → Set based on urgency (Low, Normal, High, Critical). 3. Case Origin * Choose how the issue was reported (Phone, Email, Chat, Web, In-Person). -------------------------------------------------------------------------------- STEP 3: CAPTURE SPECIFIC CASE DETAILS BASED ON TYPE A. EXAMPLE BASED ON CUSTOMER COMPLAINT 1. Case Type: Complaint 2. Description: Document the customer’s concern in detail. 3. Attachments: Upload any supporting files (screenshots, email evidence). 4. Resolution Expectations: Document what the customer expects as a resolution. 5. Assign Case: * Assign to Customer Relations Team or a specific agent. * Use Routing Rules if automated assignment is enabled. 6. Click Save & Close or Save & Continue. The customer complaint case is logged and ready for resolution. -------------------------------------------------------------------------------- B. EXAMPLE BASED ON PRODUCT RETURN CASE 1. Case Type: Product Return 2. Order Number: Link the case to the corresponding order. 3. Reason for Return: Select from predefined options (Defective, Wrong Item, Not Needed). 4. Return Process:
- Attach return documents (receipts, images of the product). * Provide shipping instructions if necessary. 5. Assign Case: * Assign to Returns Processing Team.
- Move the case to a Product Return Queue. 6. Click Save & Close. The product return case is created and linked to the order. -------------------------------------------------------------------------------- C. EXAMPLE BASED ON DISPUTED INVOICE CASE 1. Case Type: Billing Issue 2. Invoice Number: Enter or search for the disputed invoice. 3. Dispute Reason: Select from predefined options (Incorrect Amount, Duplicate Charge, Unauthorized Charge). 4. Supporting Evidence: Attach relevant documents (invoice copy, payment receipt, customer email). 5. Resolution Process: * Specify the next steps (review invoice, credit/refund processing). * Assign case to Billing/Accounts Team. 6. Click Save & Close. The disputed invoice case is logged and ready for financial review. -------------------------------------------------------------------------------- STEP 4: FOLLOW UP & TRACK CASE PROGRESS 1. Use Case Timeline to document updates and customer follow-ups. 2. Attach relevant Knowledge Base Articles for agent reference. 3. Set up SLA tracking to ensure timely resolution. 4. If needed, escalate the case to a higher-priority team.

### Create a case manually for a customer inquiry in Dynamics 365 Customer Service (20.30.040.150)

- Work item type: Scenario
- Type: Transactional
- Status: 60 - Deprecated
- Products: Customer Service
- Alt. sequence: 20.30.020.060
- Functional area: Functional areas > Customer experience > Contact center > Customer service

### Create a case manually for a disputed invoice in Dynamics 365 Customer Service (20.30.040.200)

- Work item type: Scenario
- Type: Transactional
- Status: 60 - Deprecated
- Products: Customer Service
- Alt. sequence: 20.30.020.070
- Functional area: Functional areas > Customer experience > Contact center > Customer service

### Create a case manually for a product return/exchange in Dynamics 365 Customer Service (20.30.040.250)

- Work item type: Scenario
- Type: Transactional
- Status: 60 - Deprecated
- Products: Customer Service
- Alt. sequence: 20.30.020.080
- Functional area: Functional areas > Customer experience > Contact center > Customer service

### Create a case manually warranty on an item in Dynamics 365 Customer Service (20.30.040.300)

- Work item type: Scenario
- Type: Transactional
- Status: 60 - Deprecated
- Products: Customer Service
- Alt. sequence: 20.30.020.090
- Functional area: Functional areas > Customer experience > Contact center > Customer service

### Create a case manually to manage new product introduction in Dynamics 365 Supply Chain Management (20.30.040.350)

- Work item type: Scenario
- Type: Transactional
- Status: 60 - Deprecated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Alt. sequence: 20.30.020.110
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

Case management is used to assist with customer service or internal service issues with items, customers, vendors, or order types.  Using cases with product management allows creation of an incident, issue, or customer inquiry, and further linking of joining orders to place efforts for resolution.

#### Work with cases (Create a case manually to manage new product introduction in Dynamics 365 Supply Chain Management) (20.30.040.350.100)

- Work item type: System process
- Type: Transactional
- Status: 60 - Deprecated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Alt. sequence: 20.30.020.110.010
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

On the Cases page, perform the work that backs "Create a case manually to manage new product introduction in Dynamics 365 Supply Chain Management".

Test cases:

- `20.30.040.350.100.200` View a Cases record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Create a case manually from manager self-service in Dynamics 365 Human Resources (20.30.040.400)

- Work item type: Scenario
- Type: Transactional
- Status: 60 - Deprecated
- Products: Human Resources
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Alt. sequence: 20.30.020.120
- Functional area: Functional areas > Human resources > Human resources > Task management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

Creating a case from manager self-service in Dynamics 365 Supply Chain Management empowers managers to initiate cases directly from their workspace, without relying on centralized support or IT. This feature streamlines the intake of issues, requests, or process improvements, allowing managers to track progress, assign tasks, and collaborate with relevant stakeholders. Cases created via self-service can be linked to employees, assets, or business processes as needed.

#### Work with cases (Create a case manually from manager self-service in Dynamics 365 Human Resources) (20.30.040.400.100)

- Work item type: System process
- Type: Transactional
- Status: 60 - Deprecated
- Products: Human Resources
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Alt. sequence: 20.30.020.120.010
- Functional area: Functional areas > Human resources > Human resources > Task management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

On the Cases page, perform the work that backs "Create a case manually from manager self-service in Dynamics 365 Human Resources".

Test cases:

- `20.30.040.400.100.200` View a Cases record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Create a case manually related to a supplier in Dynamics 365 Supply Chain Management (20.30.040.450)

- Work item type: Scenario
- Type: Transactional
- Status: 60 - Deprecated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Alt. sequence: 20.30.020.130
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

Creating a case related to a supplier in Dynamics 365 Supply Chain Management allows organizations to formally track and resolve supplier-related issues such as delivery discrepancies, quality concerns, or contract disputes. The case captures all relevant communications, documents, and actions, providing a structured approach to issue resolution and supplier performance management.

#### Work with cases (Create a case manually related to a supplier in Dynamics 365 Supply Chain Management) (20.30.040.450.100)

- Work item type: System process
- Type: Transactional
- Status: 60 - Deprecated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Alt. sequence: 20.30.020.130.010
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

On the Cases page, perform the work that backs "Create a case manually related to a supplier in Dynamics 365 Supply Chain Management".

Test cases:

- `20.30.040.450.100.200` View a Cases record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Create a case manually related to a quality issue in Dynamics 365 Supply Chain Management (20.30.040.500)

- Work item type: Scenario
- Type: Transactional
- Status: 60 - Deprecated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Alt. sequence: 20.30.020.140
- Functional area: Functional areas > Operations > Production > Manufacturing
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

Creating a case related to a quality issue in Dynamics 365 Supply Chain Management enables organizations to document, investigate, and resolve product or process quality concerns. The case serves as a central repository for test results, corrective actions, root cause analysis, and communications with internal and external stakeholders. This structured approach supports compliance, continuous improvement, and auditability.

#### Work with cases (Create a case manually related to a quality issue in Dynamics 365 Supply Chain Management) (20.30.040.500.100)

- Work item type: System process
- Type: Transactional
- Status: 60 - Deprecated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Alt. sequence: 20.30.020.140.010
- Functional area: Functional areas > Operations > Production > Manufacturing
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

On the Cases page, perform the work that backs "Create a case manually related to a quality issue in Dynamics 365 Supply Chain Management".

Test cases:

- `20.30.040.500.100.200` View a Cases record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Create a case manually for a production order in Supply Chain Management (20.30.040.550)

- Work item type: Scenario
- Type: Transactional
- Status: 60 - Deprecated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Alt. sequence: 20.30.020.150
- Functional area: Functional areas > Operations > Production > Manufacturing
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

Creating a case for a production order in Dynamics 365 Supply Chain Management allows organizations to track and resolve issues or exceptions that arise during the production process. Cases can be linked directly to production orders, capturing details such as equipment failures, material shortages, or process deviations. This ensures timely resolution, supports compliance, and provides a historical record for continuous improvement.

#### Work with cases (Create a case manually for a production order in Supply Chain Management) (20.30.040.550.100)

- Work item type: System process
- Type: Transactional
- Status: 60 - Deprecated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Alt. sequence: 20.30.020.150.010
- Functional area: Functional areas > Operations > Production > Manufacturing
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

On the Cases page, perform the work that backs "Create a case manually for a production order in Supply Chain Management".

Test cases:

- `20.30.040.550.100.200` View a Cases record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Create a case manually related to a project in Dynamics 365 Project Operations (20.30.040.600)

- Work item type: Scenario
- Type: Transactional
- Status: 60 - Deprecated
- Products: Project Operations
- Alt. sequence: 20.30.020.160
- Functional area: Functional areas > Finance > Accounts receivable > Project financials

Creating a case related to a project in Dynamics 365 Supply Chain Management enables organizations to track project-specific issues, risks, or change requests. Cases can be linked to project records, capturing all relevant communications, approvals, and supporting documents. This structured approach supports project governance, risk management, and auditability.

### Create a case related to purchases in Dynamics 365 Supply Chain Management (20.30.040.650)

- Work item type: Scenario
- Type: Transactional
- Status: 60 - Deprecated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Alt. sequence: 20.30.020.170
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

Creating a case related to purchases in Dynamics 365 Supply Chain Management allows organizations to track and resolve purchasing-related issues such as order discrepancies, invoice mismatches, or urgent vendor onboarding. Cases provide a structured approach to managing exceptions, ensuring timely resolution and compliance with procurement policies.

#### Work with cases (Create a case related to purchases in Dynamics 365 Supply Chain Management) (20.30.040.650.100)

- Work item type: System process
- Type: Transactional
- Status: 60 - Deprecated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Alt. sequence: 20.30.020.170.010
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

On the Cases page, perform the work that backs "Create a case related to purchases in Dynamics 365 Supply Chain Management".

Test cases:

- `20.30.040.650.100.200` View a Cases record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Create a CAPA case in Dynamics 365 Supply Chain Management (20.30.040.700)

- Work item type: Scenario
- Type: Transactional
- Status: 60 - Deprecated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Alt. sequence: 20.30.020.180
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

Creating a CAPA case manually can be done from 20+ places in SCM. We discussed one scenario with many test cases for each type of CAPA Case.

#### Work with CAPA cases (Create a CAPA case in Dynamics 365 Supply Chain Management) (20.30.040.700.100)

- Work item type: System process
- Type: Transactional
- Status: 60 - Deprecated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Alt. sequence: 20.30.020.180.010
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

On the Cases page, perform the work that backs "Create a CAPA case in Dynamics 365 Supply Chain Management".

Test cases:

- `20.30.040.700.100.200` View a Cases record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

## Send notification to customer (20.30.050.000)

- Work item type: Process
- Type: Transactional
- Status: 60 - Deprecated
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Alt. sequence: 20.40.020.010; 20.40.020.020
- Functional area: Business process catalog > Contact to resolution

AS A CUSTOMER SERVICE REPRESENTATIVE (CSR), I WANT TO AUTOMATICALLY NOTIFY CUSTOMERS WHEN A NEW CASE IS CREATED, UPDATED, OR RESOLVED, SO THAT I CAN ENSURE TIMELY COMMUNICATION, REDUCE MANUAL EFFORT, AND IMPROVE CUSTOMER SATISFACTION.

PROCESS FOR SENDING CUSTOMER NOTIFICATIONS IN D365 CE FOR CASE MANAGEMENT

This document outlines the process and detailed steps for automatically sending notifications to customers in Microsoft Dynamics 365 Customer Engagement (D365 CE) when a new case is created, updated, or resolved.

--------------------------------------------------------------------------------

- 1. PROCESS OVERVIEW

NOTIFICATION SCENARIOS

- New Case Acknowledgment: When a new case is created, the customer should receive a confirmation email with case details.
- Case Update Notification: When a case is updated (status change, assigned agent change, or important notes added), the customer should be informed.
- Case Resolution Notification: When a case is resolved or closed, the customer should receive a resolution summary.

TECHNOLOGY USED

- Power Automate: Automates email notifications triggered by case events.
- D365 Email Templates: Predefined templates ensure consistent messaging.
- Dataverse Triggers: Listens for case events in the system.
- SMS Gateway (Optional): For SMS notifications if required.

--------------------------------------------------------------------------------

- 2. PROCESS WORKFLOW

STEP 1: TRIGGER SETUP (DEFINE EVENT)

Define the trigger event for each type of notification:

- New Case Acknowledgment → Triggered when a new case is created.
- Case Update Notification → Triggered when a case status, owner, or priority is updated.
- Case Resolution Notification → Triggered when a case is marked as "Resolved" or "Closed."

STEP 2: FETCH CUSTOMER DETAILS

- Retrieve the customer's email or preferred notification channel from the Case record.
- Get related Account or Contact information.

STEP 3: SELECT NOTIFICATION TEMPLATE

- Use Email Templates in D365 CE for consistent messaging.
- Personalize the template with:
- Case Number
- Case Title
- Current Status
- Assigned Agent
- Resolution Summary (for closed cases)
- Case Portal Link (if applicable)

STEP 4: SEND NOTIFICATION VIA POWER AUTOMATE

- 1. New Case Acknowledgment:

- Trigger: When a new case is created.
- Action: Send an email to the customer with the case number and SLA details.

- 2. Case Update Notification:

- Trigger: When an important field changes (status, priority, owner, or a significant note is added).
- Action: Send an update email or SMS with the latest case details.

- 3. Case Resolution Notification:

- Trigger: When a case status is changed to "Resolved" or "Closed."
- Action: Send a resolution summary to the customer with next steps or feedback request.

STEP 5: LOG NOTIFICATION IN CASE TIMELINE

- Create a Case Timeline entry in D365 CE for audit purposes.
- Store notification details, including:
- Timestamp
- Email content
- Customer response (if applicable)

--------------------------------------------------------------------------------

- 3. DETAILED STEPS IN POWER AUTOMATE

Below are the detailed steps for implementing this using Power Automate.

A. FLOW FOR NEW CASE ACKNOWLEDGMENT

- 1. Trigger: When a new Case is created in D365 CE (Dataverse trigger).
- 2. Action: Retrieve related Contact/Account details.
- 3. Action: Retrieve the "New Case Acknowledgment" email template.
- 4. Action: Personalize the email with case details.
- 5. Action: Send an email to the customer.
- 6. Action (Optional): Send an SMS if preferred.
- 7. Action: Log the notification in the Case Timeline.

B. FLOW FOR CASE UPDATE NOTIFICATION

- 1. Trigger: When a Case record is updated (Dataverse modified trigger).
- 2. Condition: Check if key fields changed (Status, Priority, Assigned Agent, Notes).
- 3. Action: Retrieve the "Case Update" email template.
- 4. Action: Send the email to the customer.
- 5. Action: Log the notification in the Case Timeline.

C. FLOW FOR CASE RESOLUTION NOTIFICATION

- 1. Trigger: When a Case status changes to "Resolved" or "Closed."
- 2. Action: Retrieve the "Case Resolution" email template.
- 3. Action: Personalize the email with resolution details and next steps.
- 4. Action: Send an email with a customer feedback link.
- 5. Action: Log the notification in the Case Timeline.

### Send acknowledgement of a new case to a customer in Dynamics 365 Customer Service (20.30.050.100)

- Work item type: Scenario
- Type: Transactional
- Status: 60 - Deprecated
- Products: Customer Service
- Alt. sequence: 20.40.020.010
- Functional area: Functional areas > Customer experience > Contact center > Customer service

AS A CUSTOMER SERVICE REPRESENTATIVE (CSR), I WANT TO AUTOMATICALLY NOTIFY CUSTOMERS WHEN A NEW CASE IS CREATED, UPDATED, OR RESOLVED, SO THAT I CAN ENSURE TIMELY COMMUNICATION, REDUCE MANUAL EFFORT, AND IMPROVE CUSTOMER SATISFACTION. PROCESS FOR SENDING CUSTOMER NOTIFICATIONS IN DYNAMICS 365 CE FOR CASE MANAGEMENT This document outlines the process and detailed steps for automatically sending notifications to customers in Microsoft Dynamics 365 Customer Engagement (Dynamics 365 CE) when a new case is created, updated, or resolved. --------------------------------------------------------------------------------
- 1. PROCESS OVERVIEW NOTIFICATION SCENARIOS * New Case Acknowledgment: When a new case is created, the customer should receive a confirmation email with case details. * Case Update Notification: When a case is updated (status change, assigned agent change, or important notes added), the customer should be informed. * Case Resolution Notification: When a case is resolved or closed, the customer should receive a resolution summary. TECHNOLOGY USED * Power Automate: Automates email notifications triggered by case events. * Dynamics 365 Email Templates: Predefined templates ensure consistent messaging. * Dataverse Triggers: Listens for case events in the system. * SMS Gateway (Optional): For SMS notifications if required. --------------------------------------------------------------------------------
- 2. PROCESS WORKFLOW STEP 1: TRIGGER SETUP (DEFINE EVENT) Define the trigger event for each type of notification: * New Case Acknowledgment → Triggered when a new case is created. * Case Update Notification → Triggered when a case status, owner, or priority is updated. * Case Resolution Notification → Triggered when a case is marked as "Resolved" or "Closed." STEP 2: FETCH CUSTOMER DETAILS * Retrieve the customer's email or preferred notification channel from the Case record. * Get related Account or Contact information. STEP 3: SELECT NOTIFICATION TEMPLATE * Use Email Templates in Dynamics 365 CE for consistent messaging. * Personalize the template with: * Case Number * Case Title * Current Status * Assigned Agent * Resolution Summary (for closed cases)
- Case Portal Link (if applicable) STEP 4: SEND NOTIFICATION VIA POWER AUTOMATE
- 1. New Case Acknowledgment: * Trigger: When a new case is created. * Action: Send an email to the customer with the case number and SLA details. 2. Case Update Notification: * Trigger: When an important field changes (status, priority, owner, or a significant note is added). * Action: Send an update email or SMS with the latest case details. 3. Case Resolution Notification: * Trigger: When a case status is changed to "Resolved" or "Closed." * Action: Send a resolution summary to the customer with next steps or feedback request. STEP 5: LOG NOTIFICATION IN CASE TIMELINE * Create a Case Timeline entry in Dynamics 365 CE for audit purposes. * Store notification details, including: * Timestamp * Email content * Customer response (if applicable) --------------------------------------------------------------------------------
- 3. DETAILED STEPS IN POWER AUTOMATE Below are the detailed steps for implementing this using Power Automate. A. FLOW FOR NEW CASE ACKNOWLEDGMENT 1. Trigger: When a new Case is created in Dynamics 365 CE (Dataverse trigger). 2. Action: Retrieve related Contact/Account details. 3. Action: Retrieve the "New Case Acknowledgment" email template. 4. Action: Personalize the email with case details. 5. Action: Send an email to the customer. 6. Action (Optional): Send an SMS if preferred. 7. Action: Log the notification in the Case Timeline. B. FLOW FOR CASE UPDATE NOTIFICATION 1. Trigger: When a Case record is updated (Dataverse modified trigger). 2. Condition: Check if key fields changed (Status, Priority, Assigned Agent, Notes). 3. Action: Retrieve the "Case Update" email template. 4. Action: Send the email to the customer. 5. Action: Log the notification in the Case Timeline. C. FLOW FOR CASE RESOLUTION NOTIFICATION 1. Trigger: When a Case status changes to "Resolved" or "Closed." 2. Action: Retrieve the "Case Resolution" email template. 3. Action: Personalize the email with resolution details and next steps. 4. Action: Send an email with a customer feedback link. 5. Action: Log the notification in the Case Timeline.

### Send resolution of a case to a customer in Dynamics 365 Customer Service (20.30.050.200)

- Work item type: Scenario
- Type: Transactional
- Status: 60 - Deprecated
- Products: Customer Service
- Alt. sequence: 20.40.020.010
- Functional area: Functional areas > Customer experience > Contact center > Customer service

### Send an update of a case status to a customer in Dynamics 365 Customer Service (20.30.050.300)

- Work item type: Scenario
- Type: Transactional
- Status: 60 - Deprecated
- Products: Customer Service
- Alt. sequence: 20.40.020.010
- Functional area: Functional areas > Customer experience > Contact center > Customer service

### Send an update of a CAPA case status or CAPA activity to customer or other interested party in Dynamics 365 Supply Chain Management (20.30.050.400)

- Work item type: Scenario
- Type: Transactional
- Status: 60 - Deprecated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Alt. sequence: 20.40.020.020
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

Using email notifications on a CAPA Case, emails can be triggered based on CAPA case and CAPA activty status changes.

#### Work with CAPA cases (Send an update of a CAPA case status or CAPA activity to customer or other interested party in Dynamics 365 Supply Chain Management) (20.30.050.400.100)

- Work item type: System process
- Type: Transactional
- Status: 60 - Deprecated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Alt. sequence: 20.40.020.020.010
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

On the Cases page, perform the work that backs "Send an update of a CAPA case status or CAPA activity to customer or other interested party in Dynamics 365 Supply Chain Management".

Test cases:

- `20.30.050.400.100.200` View a Cases record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

## Verify requester identity (20.30.060.000)

- Work item type: Process
- Type: Setup
- Status: 10 - New
- Products: Contact Center
- Functional area: Business process catalog > Contact to resolution
- References: https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/case-to-resolution-introduction

Service staff establish whether the person requesting assistance has been identified and appropriately verified for the proposed interaction. Recognition of a contact or communication channel is distinguished from authentication and authority to act. Unsuccessful or ambiguous checks require a controlled fallback appropriate to the information or action involved. The outcome informs what assistance can be provided without defining a product-specific verification method.

### Authenticate with recognized identity and secure fallback in Dynamics 365 Contact Center (20.30.060.010)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

In Dynamics 365 Contact Center, service staff consider recognized identity context and the authentication attempts associated with an interaction. They use an appropriate fallback when verification is insufficient for the requested assistance. The outcome informs what assistance can be provided without defining a product-specific verification method.

#### Review the authentication attempts recorded for a conversation in Dynamics 365 Contact Center (20.30.060.010.020)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

Service staff review the authentication attempts recorded for a conversation. The review considers what verification was attempted and the context available for further assistance. An attempted check is distinguished from successful authentication. The outcome informs safe handling of the ongoing request without inventing a new verification result. Identity checks support decisions about the assistance and information a requester may receive. A recognized contact record is not, on its own, proof that the current person has been authenticated.

Questions to ask include how staff interpret unsuccessful or repeated attempts and who decides the permitted next step? Listen for indicators such as failed attempts treated as success and customer assistance continuing without a clear verification decision.

Test cases:

- `20.30.060.010.020.010` View the result and reason of an authentication attempt in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing authentication activity linked to a conversation is required.
