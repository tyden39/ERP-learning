# Manage service resolution (20.40.000.000)

End-to-end process: **Contact to resolution** (20.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Contact Center; Copilot Cowork; Customer Service; Microsoft 365 Copilot
- APQC: 6.2 Plan and manage customer service contacts
- Functional area: Business process catalog > Contact to resolution
- References: https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/case-to-resolution-introduction

Service resolution progresses an accepted request through assistance, investigation and coordinated action to an appropriate outcome. Representatives communicate with the requester, consult colleagues, use knowledge, manage follow-up and record how the issue was handled. Supervisors and coordinators address work distribution and interactions that need intervention. The outcome can be an answer, a completed request, an agreed next step or a documented reason for cancellation or reopening.


## Engage in service conversations (20.40.010.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Customer Service; Contact Center; Microsoft 365 Copilot
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Functional area: Business process catalog > Contact to resolution
- References: https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/case-to-resolution-introduction

Service representatives communicate with requesters to understand their needs and provide appropriate assistance. They use relevant customer and request context, consult approved knowledge and retain continuity when channels or participants change. Automated assistance can contribute within its defined limits, with human handover when needed. The outcome is an informed interaction whose commitments and next steps remain understandable.

### Serve customers through governed WhatsApp conversations in Dynamics 365 Contact Center (20.40.010.010)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/configure-whatsapp-acs
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-whatsapp-channel
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/migrate-config-data-for-whatsapp-through-twilio
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/whatsapp

In Dynamics 365 Contact Center, representatives handle WhatsApp conversations using the related customer and messaging context. Recognition of a channel identity is distinguished from permission to disclose information or act on an account. The outcome is an informed interaction whose commitments and next steps remain understandable.

#### Review the WhatsApp identity linked to a customer in Dynamics 365 Contact Center (20.40.010.010.010)

- Work item type: System process
- Type: Master data
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-whatsapp-channel
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/whatsapp

A representative reviews the WhatsApp identity associated with a customer interaction. The channel identity helps place the conversation in its messaging context. Review considers whether the association relates to the intended customer. The outcome supports continuity without assuming that a recognized messaging identity authorizes every account action. Representatives remain responsible for the customer interaction while using related record information. Channel identity provides context but is distinct from verified authority to act on an account.

Questions to ask include how messaging identities are related to customers and how disputed associations are handled? Listen for indicators such as messages attributed to the wrong customer and channel recognition confused with authentication.

Test cases:

- `20.40.010.010.010.010` View a social profile used for WhatsApp in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing social profile is required.

### Route branch support requests from Microsoft Teams in Dynamics 365 Contact Center (20.40.010.020)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-microsoft-teams
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/teams-channel

In Dynamics 365 Contact Center, representatives connect Microsoft Teams support requests with the relevant service record. The interaction retains the context needed to coordinate assistance rather than leaving the issue only in collaboration messages. The outcome is an informed interaction whose commitments and next steps remain understandable.

#### Review the record raised from a Microsoft Teams request in Dynamics 365 Contact Center (20.40.010.020.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-microsoft-teams
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/teams-channel

A representative reviews the business record associated with a Microsoft Teams support request. The record supplies the issue context beyond the incoming collaboration message. Review considers what work is already open and who is responsible for it. The outcome supports coordinated assistance without treating the Teams message as a completed case record. Representatives remain responsible for the customer interaction while using related record information. Channel identity provides context but is distinct from verified authority to act on an account.

Questions to ask include how Teams requests are related to service records and how duplicate or unclear requests are resolved? Listen for indicators such as requests handled only in chat and multiple teams acting on the same issue without shared context.

Test cases:

- `20.40.010.020.010.010` View a record created from a Teams request in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing record from a Teams request is required.

### Add voice and video to a chat conversation in Dynamics 365 Contact Center (20.40.010.030)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/azure/communication-services/concepts/analytics/logs/voice-and-video-logs

In Dynamics 365 Contact Center, a representative adds voice or video when a chat interaction needs a richer form of communication. The interaction retains a clear purpose and appropriate customer participation rather than treating channel escalation as resolution. The outcome is an informed interaction whose commitments and next steps remain understandable.

#### Start a voice or video call from a chat in Dynamics 365 Contact Center (20.40.010.030.020)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/azure/communication-services/concepts/analytics/logs/voice-and-video-logs
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/add-chat-widget
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/call-options-visual-engagement

A service representative starts a voice or video call when an active chat needs a spoken explanation or visual discussion to progress the customer's issue. In Dynamics 365 Contact Center, this work stays within the conversation's communication panel. The representative considers whether voice alone is sufficient or video adds value for the customer. Browser camera and microphone access need attention before relying on the call. Available call choices depend on the conversation configuration, so a voice option does not imply that video is also available. During the call, the representative manages the conversation using the available audio, video, and ending controls. The call consumes representative capacity while it runs, which matters when coordinating other service work. The discussion should leave the next service owner clear about the issue and the agreed follow-up rather than treating the change of medium as a resolution. Questions to ask include what makes a chat difficult to resolve in writing, how customers agree to a richer interaction, and who handles a call that cannot continue. Listen for indicators such as repeated written explanations, unavailable camera access, and competing conversations that make a prolonged call difficult to support.

Test cases:

- `20.40.010.030.020.010` Start a video call from the communication panel in Dynamics 365 Contact Center — An active chat is required, with calling options determined by the configuration and representative capacity planned for the call.

#### Review the context kept when a conversation is escalated in Dynamics 365 Contact Center (20.40.010.030.030)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A service lead reviews the context available after a conversation is escalated so the receiving representative can continue without making the customer repeat the issue. This review belongs to the transition from chat to voice in Dynamics 365 Contact Center. The Active Conversation form brings together the Customer profile, Conversation summary, and Issue snapshot. The reviewer compares the identified customer with the issue information and the account of the discussion so far. Transfer and escalation counts provide additional context about how often ownership has changed. A visible summary is useful only when its content reflects the conversation that the next representative needs to continue. Missing issue links or incomplete summaries should be treated as handoff gaps rather than evidence that the customer has no outstanding concern. The outcome is a clearer distinction between context that is available to the receiving team and information that still needs a human handover. Questions to ask include which facts customers most often repeat after escalation, how receiving representatives recognize a complete handoff, and who resolves conflicting summaries. Listen for indicators such as multiple transfers, inconsistent issue descriptions, and customers correcting information already supplied.

Test cases:

- `20.40.010.030.030.010` View the context on a voice conversation in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing voice conversation is required.

### Share screens during a chat conversation in Dynamics 365 Contact Center (20.40.010.040)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/develop/third-party-co-browse

In Dynamics 365 Contact Center, a representative uses screen sharing to clarify a customer's issue during chat. The assistance remains focused on the request and the information the customer intends to share. The outcome is an informed interaction whose commitments and next steps remain understandable.

#### Review the screen sharing capability of a conversation provider in Dynamics 365 Contact Center (20.40.010.040.010)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/develop/third-party-co-browse

A contact center administrator reviews a conversation provider's screen sharing capability before service teams rely on visual assistance during chat. In Dynamics 365 Contact Center, the review concerns the provider's channel capability and associated conversation action. The capability information distinguishes escalation modes such as audio, video, co-browse, screen sharing, and no escalation. The administrator checks that the provider and intended mode align with the service use case. Screen sharing is not interchangeable with co-browsing, because the business needs and exposure of customer information may differ. This is a capability review rather than the act of starting a screen sharing session. The findings inform the team responsible for deciding which visual assistance options representatives should offer. An absent capability or unsuitable mode needs follow-up before representatives promise that option to customers. Questions to ask include what information customers need to show, how sensitive material is protected during visual assistance, and who approves a provider for that purpose. Listen for indicators such as representatives promising unsupported sharing options, confusion between co-browsing and screen sharing, and unresolved ownership of privacy decisions.

Test cases:

- `20.40.010.040.010.010` View the escalation mode of a channel capability in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. A channel capability record is required.

### Co-browse the customer session during chat in Dynamics 365 Contact Center (20.40.010.050)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/develop/third-party-co-browse

In Dynamics 365 Contact Center, a representative uses co-browsing to help the customer navigate the relevant part of a session. The assistance respects the intended information boundary and does not by itself authorize an account action. The outcome is an informed interaction whose commitments and next steps remain understandable.

#### Review the co-browse capability and conversation actions in Dynamics 365 Contact Center (20.40.010.050.010)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A contact center administrator reviews co-browse capability and conversation actions before representatives use guided assistance with a customer. In Dynamics 365 Contact Center, the review connects the co-browse escalation mode with the actions available during a conversation. Action information includes the name, event, presentation order, icon, and function name where applicable. Events can relate to opening an application tab, sending a message, or invoking a custom function. The administrator considers what each action is intended to accomplish rather than assuming that a co-browse mode alone provides the complete experience. Action ordering and naming should help representatives distinguish customer assistance from other conversation work. Customer consent needs to be part of the agreed assistance policy before guided browsing begins. This review does not itself start a co-browse session or establish that a custom function has run successfully. Missing actions or unclear responsibilities should be handed to the team that maintains the provider and conversation configuration. Questions to ask include where customers struggle to navigate unaided, how representatives decide when guided assistance is appropriate, and who reviews actions that expose or change customer information. Listen for indicators such as confusing action names, assistance that depends on undocumented custom behavior, and uncertain boundaries between viewing and acting on the customer's behalf.

Test cases:

- `20.40.010.050.010.010` View the actions of a conversation action record in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. A conversation action record is required.

### Maintain chat continuity across disconnections and sessions in Dynamics 365 Contact Center (20.40.010.060)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-reconnect-chat
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/persistent-chat

In Dynamics 365 Contact Center, representatives continue an interrupted chat using the available conversation and customer context. They distinguish the continuing request from a separate issue and clarify anything lost during disconnection. The outcome is an informed interaction whose commitments and next steps remain understandable.

### Continue an SMS conversation across periods of inactivity in Dynamics 365 Contact Center (20.40.010.070)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/configure-sms-channel-infobip
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-sms-channel-acs
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-sms-channel-twilio
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/migrate-config-data-for-sms-channel
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/sms-channel-overview
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/sms-twilio

In Dynamics 365 Contact Center, representatives resume an SMS interaction after a period of inactivity. They review the earlier context and current customer need rather than assuming the circumstances are unchanged. The outcome is an informed interaction whose commitments and next steps remain understandable.

#### Review the phone number used to continue an SMS conversation in Dynamics 365 Contact Center (20.40.010.070.010)

- Work item type: System process
- Type: Master data
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/sms-channel-overview

A service representative reviews the customer's phone information before continuing an SMS conversation after a period of inactivity. In Dynamics 365 Contact Center, this review uses the contact information associated with the customer and the messaging identity. The contact information includes Business Phone, Mobile Phone, and Preferred Method of Contact. The messaging identity also carries a phone number that is relevant to recognizing the conversation participant. The representative considers which number belongs to the intended customer rather than assuming that every recorded phone number is suitable for the continuation. A preferred contact method provides useful context but does not replace the business decision about an appropriate follow-up. If numbers conflict or ownership is uncertain, clarification should precede further discussion of the customer's issue. The outcome supports a controlled handoff back into the existing SMS interaction without implying that reviewing a contact automatically resumes it. Questions to ask include how teams recognize a returning sender, what happens when a number changes or is shared, and who resolves disagreements between contact and messaging information. Listen for indicators such as replies reaching the wrong person, stale mobile numbers, and repeated creation of separate conversations for the same unresolved issue.

Test cases:

- `20.40.010.070.010.010` View a contact's phone numbers for SMS in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing contact with a mobile phone is required.

### Handle conversations and the CRM record in one session in Dynamics 365 Contact Center (20.40.010.080)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/active-enh-conv-settings
https://learn.microsoft.com/en-us/dynamics365/contact-center/use/ccw-overview
https://learn.microsoft.com/en-us/dynamics365/contact-center/use/oc-active-conv
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/enable-oc-disable-csw
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/productivity-pane
https://learn.microsoft.com/en-us/dynamics365/customer-service/implement/customer-service-workspace-system-requirements
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/csw-productivity-pane
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/oc-manage-sessions

In Dynamics 365 Contact Center, a representative works with a conversation and its relevant CRM record in a coordinated session. The record helps explain the issue while remaining distinct from the communication itself. The outcome is an informed interaction whose commitments and next steps remain understandable.

#### Review how a conversation record is linked to a customer and a record in Dynamics 365 Contact Center (20.40.010.080.020)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/use/oc-active-conv

A contact center administrator reviews how a conversation is associated with its customer and related service record when checking continuity between engagement and case work. In Dynamics 365 Contact Center, conversation information includes Customer, Record, Queue, Workstream, Active agent, Channel, and Status. These details help distinguish the person involved, the issue being handled, and the team currently responsible. The administrator examines the customer and record relationship together rather than treating either association as proof of the other. Queue and workstream information provide routing context for the review. An empty related record should be recognized as a possible handoff gap, not automatically treated as an invalid conversation. The review does not create or repair those associations. Findings should go to the service owner who decides whether a conversation needs a related issue record and how unresolved links are corrected. Questions to ask include when an interaction needs a formal issue record, who takes responsibility for missing associations, and how managers reconcile conversation reporting with case reporting. Listen for indicators such as orphaned interactions, cases that cannot be traced to customer discussions, and disagreement about whether the conversation or case owns the next action.

Test cases:

- `20.40.010.080.020.010` View the customer and record columns of a conversation record in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. At least one conversation record is required.

#### Review the customer profile and recent records of a conversation in Dynamics 365 Contact Center (20.40.010.080.080)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A service representative reviews the customer profile and recent records before or during a customer conversation to understand the relationship and avoid repeating recent work. In Dynamics 365 Contact Center, the Active Conversation form brings this information together on the Details tab. The Customer profile section identifies the matched customer and presents a customer card. The Issue snapshot provides context for the related service record where one is linked. Recent records and the Recent activities timeline help the representative understand earlier interactions and outstanding activity. The representative relates that history to the current concern rather than assuming that the most recent record is the issue the customer is raising. Missing or ambiguous customer matches need clarification before history is used to guide the response. The review prepares the representative to continue investigation or hand the conversation to someone who can address the relevant issue. Questions to ask include which earlier interactions change today's response, how representatives distinguish duplicate concerns from new issues, and who resolves an uncertain customer match. Listen for indicators such as customers repeatedly explaining recent work, unrelated records driving the conversation, and activity history that does not make ownership of follow-up clear.

Test cases:

- `20.40.010.080.080.010` View the customer profile and recent records on a conversation in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. A conversation with a matched customer is required.
- `20.40.010.080.080.020` View the issue snapshot of the record linked to a conversation in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. A conversation with a linked record is required.

#### Review the customer card shown for a matched contact or account in Dynamics 365 Contact Center (20.40.010.080.090)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A service representative reviews the customer card when a conversation is matched to a contact or account and a quick relationship overview is needed. In Dynamics 365 Contact Center, the card provides selected customer information without requiring the full customer record to be opened. For a contact, the customer card includes account name, email, mobile phone, address, and preferred method of contact. The account card includes account name, email, telephone, address, and preferred contact information. The representative uses these details to orient the discussion and recognize how the customer normally communicates. Contact and account cards serve different relationship contexts, so the reviewer considers which type of customer has been matched. Outdated or contradictory details should prompt clarification rather than an assumption that the card establishes identity or permission to disclose information. The outcome is an informed conversation and a clear referral to the customer data owner when corrections are needed. Questions to ask include which customer facts representatives need immediately, how shared account contact details are interpreted, and who maintains information customers say is wrong. Listen for indicators such as outdated phone details, confusion between a person and an organization, and representatives leaving the conversation repeatedly to find basic relationship information.

Test cases:

- `20.40.010.080.090.010` View the customer card of a matched contact in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. A conversation whose customer is a contact is required.
- `20.40.010.080.090.020` View the customer card of a matched account in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. A conversation whose customer is an account is required.

### Draft grounded responses and conversation summaries in Dynamics 365 Contact Center (20.40.010.090)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/copilot-email-enable
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/copilot-enable-help-pane
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/copilot-enable-summary
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/customize-copilot-conv-summary
https://learn.microsoft.com/en-us/dynamics365/contact-center/use/copilot-summarize-conversations
https://learn.microsoft.com/en-us/dynamics365/contact-center/use/copilot-use-summary
https://learn.microsoft.com/en-us/dynamics365/contact-center/use/draft-email-embedded-experience
https://learn.microsoft.com/en-us/dynamics365/contact-center/use/embed-summarize-conversation
https://learn.microsoft.com/en-us/dynamics365/contact-center/use/use-copilot-email
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/add-customer-summary-settings
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/add-prompt-email-template
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/customize-customer-summary
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/enable-self-service-settings
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/oc-customer-summary
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/oc-view-customer-summary-incoming-conversation-request
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/record-summaries
https://learn.microsoft.com/en-us/power-apps/user/copilot-case-summary

In Dynamics 365 Contact Center, representatives use relevant source material to draft responses and conversation summaries. They review the wording and important details before relying on generated text as customer guidance or retained context. The outcome is an informed interaction whose commitments and next steps remain understandable.

#### View a conversation summary in Dynamics 365 Contact Center (20.40.010.090.020)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/copilot-enable-summary
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/customize-copilot-conv-summary
https://learn.microsoft.com/en-us/dynamics365/contact-center/use/copilot-summarize-conversations
https://learn.microsoft.com/en-us/dynamics365/contact-center/use/embed-summarize-conversation
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/add-customer-summary-settings
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/customize-customer-summary
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/oc-customer-summary
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/oc-view-customer-summary-incoming-conversation-request
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/record-summaries

A service representative reads the conversation summary when joining, resuming, or handing over an interaction that needs a concise account of earlier discussion. In Dynamics 365 Contact Center, the Active Conversation form includes Conversation summary within Conversation details. The representative relates the summary to the customer's current concern and any linked issue information. The purpose is to understand what has been discussed and what still needs attention, not to assume the interaction is complete. A summary should support the next conversation owner without replacing professional judgment about its accuracy. If the summary is empty or omits a critical commitment, the representative needs another way to establish the current position. This review is separate from generating or editing a summary. The outcome supports a better handoff or continuation with unresolved points made clear to the receiving team. Questions to ask include which commitments must survive a handoff, how representatives check that a summary reflects the discussion, and who addresses misleading or missing content. Listen for indicators such as customers correcting summaries, repeated rereading of long conversations, and handoffs that omit the next promised action.

Test cases:

- `20.40.010.090.020.010` View the conversation summary on a conversation in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. A conversation with a generated summary is required.

#### Review the Copilot assistance recorded on a conversation in Dynamics 365 Contact Center (20.40.010.090.030)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/use/copilot-summarize-conversations

A contact center administrator reviews the assistance recorded against a conversation when assessing how Copilot supported service work. In Dynamics 365 Contact Center, the conversation information includes Copilot engaged, Conversation summary, Record fields updated by AI, Customer sentiment, and Active intent. The administrator considers these indicators together with the conversation context. Recorded engagement and a populated summary answer different questions and should not be treated as interchangeable measures. A missing summary does not by itself establish that no assistance was used. Likewise, an indication that AI updated record information does not explain the quality or business acceptance of that change. The review is observational and does not generate a response, update customer records, or establish that a particular recommendation was followed. Findings help service leaders decide where a more detailed quality or adoption review is warranted. Questions to ask include what evidence leaders use to assess helpful assistance, who reviews AI-influenced record changes, and how reporting distinguishes use from a successful customer outcome. Listen for indicators such as adoption figures being treated as quality measures, unclear review ownership, and summaries that cannot explain the next service action.

Test cases:

- `20.40.010.090.030.010` View the AI assistance columns of a conversation record in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. At least one conversation with Copilot engaged is needed.

### Engage in chat with customers in Dynamics 365 Customer Service (20.40.010.100)

- Work item type: Scenario
- Type: Transactional
- Status: 30 - Updated
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service

In Dynamics 365 Customer Service, a representative assists a customer through chat using the request and available customer context. Important commitments and further work remain understandable beyond the immediate exchange. The outcome is an informed interaction whose commitments and next steps remain understandable.

### Search and link knowledge during a live conversation in Dynamics 365 Contact Center (20.40.010.110)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/use/link-articles
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/oc-view-ai-suggested-cases-articles

In Dynamics 365 Contact Center, a representative searches for knowledge relevant to an active conversation and relates useful guidance to the issue. Article relevance is assessed rather than inferred merely from a search result. The outcome is an informed interaction whose commitments and next steps remain understandable.

#### Search knowledge from a conversation in Dynamics 365 Contact Center (20.40.010.110.010)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A service representative searches knowledge during a customer conversation when a reliable explanation or resolution is needed. In Dynamics 365 Contact Center, the Active Conversation form includes KB search and Omnichannel search tabs whose visibility depends on configuration. The representative uses the customer's issue to focus the knowledge inquiry rather than relying only on a broad topic label. The relevant article should be assessed against the concern being discussed before its guidance informs the response. Searching for an article is separate from linking it to the conversation. If the search experience is hidden, the representative needs an agreed alternative for obtaining guidance rather than assuming the feature is available in every session. Questions that cannot be answered from suitable knowledge should pass to the appropriate service or knowledge owner. The outcome is a better-grounded response and a clear basis for any subsequent article association or knowledge improvement request. Questions to ask include how representatives decide an article applies to a customer's circumstances, what happens when search results conflict, and how missing answers reach the knowledge owner. Listen for indicators such as repeated searches with no usable answer, guidance stored outside the managed knowledge base, and articles that are found but not trusted.

Test cases:

- `20.40.010.110.010.010` Open the KB search tab on a conversation in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. A conversation is required and the KB search tab must be made visible by configuration.

#### Review knowledge articles linked to a conversation in Dynamics 365 Contact Center (20.40.010.110.020)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/use/link-articles
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/oc-view-ai-suggested-cases-articles
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/overview-knowledge-management

A knowledge manager reviews articles associated with conversations when evaluating how published guidance supports customer service. In Dynamics 365 Contact Center, the relevant information is the association between a conversation and its linked knowledge articles. The reviewer considers the customer issue alongside the article association so that usage has business meaning. An association shows a recorded link, not proof that the article alone resolved the concern. The review helps identify which guidance representatives refer to during real service work. An interaction without a linked article may require follow-up about recording practices rather than a conclusion that no knowledge was consulted. This task reviews existing associations and does not itself search, attach, publish, or revise an article. Findings can be handed to knowledge owners for investigation of content gaps and the consistency of article usage reporting. Questions to ask include how representatives decide which guidance to associate with a discussion, what makes an article useful for resolution, and how usage evidence leads to content improvement. Listen for indicators such as frequently consulted guidance that is never linked, articles associated with unrelated issues, and reporting that equates article links with successful resolutions.

Test cases:

- `20.40.010.110.020.010` View knowledge articles linked to a conversation in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. A conversation with a linked article is required.

### Capture conversation follow-up and linked case context in Dynamics 365 Contact Center (20.40.010.120)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

In Dynamics 365 Contact Center, a representative records follow-up needs and relevant case context from a conversation. The result identifies what remains to be done without creating a duplicate issue or assuming the interaction completed the work. The outcome is an informed interaction whose commitments and next steps remain understandable.

#### Create and link a record from a conversation in Dynamics 365 Contact Center (20.40.010.120.010)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/use/link-note-to-entity-task
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/oc-create-record

A service representative creates a related service record when a conversation reveals an issue that needs tracked investigation or follow-up. In Dynamics 365 Contact Center, the enhanced Record form captures customer and issue context. Its information includes Type, Customer, Title, Product, Subject, Origin, Priority, and Entitlement. The representative decides how the issue should be described and classified so another service owner can understand the work. Existing customer issues should be considered before introducing another record for the same concern. The conversation can hold a related Issue reference, which needs attention separately from entering the issue details. Creating a record should not be assumed to complete that association automatically. The outcome is a trackable service issue with a clear relationship to the discussion and a handoff for investigation. Questions to ask include what makes an interaction need ongoing case work, how teams recognize an existing issue, and who checks that follow-up remains connected to the originating conversation. Listen for indicators such as duplicate issues, conversations with no follow-up owner, and inconsistent product or priority choices.

Test cases:

- `20.40.010.120.010.010` Create a record with a title, customer and priority in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. A customer and a permission to create records are required; do not save.

#### Resolve a record in Dynamics 365 Contact Center (20.40.010.120.020)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/case-to-resolution-areas
https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/case-to-resolution-introduction
https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/case-to-resolution-overview

A service representative resolves a service record when the customer's issue has been addressed and the outcome can be explained. In Dynamics 365 Contact Center, the Resolve Record dialog records the resolution rather than merely ending the conversation. Resolution Type distinguishes Problem Solved from Information Provided. Resolution, Total Time, Billable Time, and Remarks provide context about the work and its outcome. The representative considers whether the issue also reveals an opportunity to propose a knowledge article. Active, Resolved, and Cancelled describe different record states and should not be treated as equivalent outcomes. Unclear resolution content or disputed time should be referred to the service owner before the record is treated as complete. The resulting resolution information supports later review, repeat contact, and any separate time or knowledge follow-up. Questions to ask include how teams decide the customer's concern is answered, who reviews billable effort, and what knowledge gaps justify a new article proposal. Listen for indicators such as unexplained resolutions, time recorded without a business basis, and customers returning because the recorded outcome did not address their concern.

Test cases:

- `20.40.010.120.020.010` Review the Resolve Record dialog fields without resolving in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An active record is required. The dialog must be cancelled without resolving the record; do not click Resolve.

#### Reopen a resolved record in Dynamics 365 Contact Center (20.40.010.120.030)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A service representative or supervisor revisits a resolved service record when the customer returns with an unresolved aspect of the same concern. In Dynamics 365 Contact Center, Resolved Records and My Resolved Records provide context for finding earlier completed work. The reviewer first distinguishes a continuation of the earlier issue from a genuinely new request. The earlier resolution and customer relationship inform that decision. Reopening concerns the existing service record rather than replacing it with a duplicate. The business owner needs to establish who can authorize renewed work and who will take responsibility for it. If the returning concern is unrelated, it should be handled through the appropriate new-issue process instead of obscuring the earlier outcome. The intended handoff is renewed investigation with the prior service history still understandable. Questions to ask include how teams decide a return belongs to the previous issue, what review is needed before reversing closure, and how reopened work is distinguished in service reporting. Listen for indicators such as repeat contacts being counted as new issues, ambiguous reopening authority, and resolved records that conceal unfinished commitments.

Test cases:

- `20.40.010.120.030.010` Find a resolved record in the Resolved Records view in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. A resolved record is required.

#### Review and update a contact's details in place on the Contact form in Dynamics 365 Contact Center (20.40.010.120.040)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A service representative or support administrator reviews and updates an existing contact when customer details used in engagement are incomplete or have changed. In Dynamics 365 Contact Center, the Contact form keeps this work on the existing customer record. The Summary tab includes Email, Business Phone, Mobile Phone, Preferred Method of Contact, and Address within contact information. The Records area provides context for service work associated with that contact. The person making a change considers which detail the customer has corrected and how the organization governs contact information. Updating the same record avoids introducing a separate contact-center copy merely to hold revised details. Conflicting information should be referred to the customer data owner rather than resolved by creating another contact. The revised information supports later engagement, while the treatment of already-open conversations needs coordination with the service team. Questions to ask include how customers' corrections are checked, who decides which source takes precedence, and how changed phone details are communicated to teams handling open work. Listen for indicators such as duplicated contacts, competing address lists, and callbacks using a number that the customer has already replaced.

Test cases:

- `20.40.010.120.040.010` View a contact's email, phone numbers and records in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing contact is required and the signed-in user must be able to read contacts.
- `20.40.010.120.040.020` Update a contact's mobile phone in place in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. A disposable contact and a separate write approval are required; do not run this against a production customer.

#### Review and update a record and its customer on the Record form in Dynamics 365 Contact Center (20.40.010.120.050)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A service representative or supervisor reviews and updates an existing service record when the issue context or handling priority needs correction. In Dynamics 365 Contact Center, the Record form keeps the customer, contact, and issue details together. The Summary tab includes Record Title, ID, Subject, Customer, Origin, and Contact. The applicable service-level information includes First Response By and Resolve By. Priority, Status, and Owner provide additional handling context in the header. The reviewer considers changes against the customer's concern and the team's responsibility rather than creating a replacement record for another channel. A priority amendment should preserve the identity and history of the existing issue. Uncertain customer associations or conflicting service dates should pass to the responsible service owner for clarification. Questions to ask include what business events justify changing urgency, who resolves a wrong customer association, and how teams explain changes that affect service performance reporting. Listen for indicators such as channel-specific duplicate records, unexplained priority increases, and different teams maintaining separate versions of the same issue.

Test cases:

- `20.40.010.120.050.010` View a record, its customer and its support-level dates in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing record with a customer is required.
- `20.40.010.120.050.020` Update a record's priority in place in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. A disposable record and a separate write approval are required.

#### Review an account with its contacts and records on the Account form in Dynamics 365 Contact Center (20.40.010.120.060)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A service representative or supervisor reviews an account when a conversation concerns an organization and its associated people or service work. In Dynamics 365 Contact Center, the Account form provides the organization context from the shared customer record. The Summary tab includes Account Name, Phone, Website, and Parent Account. Address and Primary Contact help the representative understand how the organization is represented. The CONTACTS and Records areas provide related people and service issues. The reviewer distinguishes the organization from the individual speaking on its behalf. A missing primary contact or unclear organizational relationship should prompt clarification rather than an assumption about who owns the issue. This review supports the next conversation or case handoff without creating a separate contact-center account copy. Questions to ask include how teams establish which organization an individual represents, who maintains the primary contact, and how service issues spanning related organizations are reviewed. Listen for indicators such as contacts attached to the wrong organization, outdated primary-contact details, and account-level reporting that misses related service work.

Test cases:

- `20.40.010.120.060.010` View an account's primary contact, contacts and records in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing account is required.

#### Review the record record that receives conversation outcomes in Dynamics 365 Contact Center (20.40.010.120.070)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A contact center administrator reviews the service record intended to receive conversation outcomes when checking the continuity of customer follow-up. In Dynamics 365 Contact Center, the Record for Customer Card form presents Record Number, Description, Priority, Status, and Owner. The broader record information includes the title, customer, and origin. These details help distinguish the authoritative issue from the conversation in which an outcome was discussed. The reviewer considers where the outcome belongs and which team remains accountable after the interaction ends. A visible record card does not by itself establish that a conversation is linked or that notes have been transferred. Missing ownership or an unclear issue description should be raised with the service team. The outcome is a clearer handoff target for recording the agreed customer result without duplicating the underlying issue. Questions to ask include which conversation commitments belong on the service record, who owns unfinished work after the call, and how teams reconcile notes held in different places. Listen for indicators such as outcomes stranded in conversation notes, unclear record ownership, and multiple versions of the customer's issue.

Test cases:

- `20.40.010.120.070.010` View the record card that receives conversation outcomes in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. The signed-in user must be able to open the table designer in the target environment.

#### Review the link between a conversation and a record in Dynamics 365 Contact Center (20.40.010.120.080)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A contact center administrator reviews a conversation's related service record when checking that customer outcomes can be traced to ongoing issue work. In Dynamics 365 Contact Center, the conversation information includes Record, Customer, and Regarding. The service record contributes its number, origin, status, and customer. The reviewer compares these details to determine whether the association makes business sense for the discussion. A returning conversation may relate to an existing issue rather than justify another record. An empty association should be distinguished from an incorrect association because the follow-up decision may differ. This task reviews the relationship and does not create, repair, or resolve the linked issue. Findings should reach the owner responsible for completing the customer history and preserving continuity across contacts. Questions to ask include how repeat discussions are connected to one issue, what makes an association necessary, and who corrects a link discovered after wrap-up. Listen for indicators such as closed conversations with no traceable issue, unrelated customer records being linked, and case histories that omit earlier discussions.

Test cases:

- `20.40.010.120.080.010` View the record lookup of a conversation in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. At least one conversation record is required.

### Code the outcome of a conversation at wrap-up in Dynamics 365 Contact Center (20.40.010.130)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/configure-disposition-codes

In Dynamics 365 Contact Center, a representative records the outcome of an interaction during wrap-up. The selected disposition needs to reflect what occurred and is distinguished from proof that the wider customer issue is resolved. The outcome is an informed interaction whose commitments and next steps remain understandable.

#### Review the AI summary proposed for a finished conversation in Dynamics 365 Contact Center (20.40.010.130.020)

- Work item type: System process
- Type: Analytical
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A representative or supervisor reviews a proposed AI summary after a conversation finishes to prepare an accurate wrap-up. In Dynamics 365 Contact Center, the conversation insight information includes Copilot summary, Summary, call talk metrics, and the related conversation. The reviewer first relates the proposed content to the correct interaction. The summary can help organize the issue, discussion, and remaining commitments before an outcome classification is considered. It remains a proposal and should not be confused with a representative's confirmed disposition. Empty or incomplete content calls for another review of the interaction rather than an invented account of what occurred. Corrections need a clear business owner so inaccurate information is not carried into follow-up work. The outcome supports wrap-up classification and a more useful handoff to the service record owner. Questions to ask include which omissions make a summary unsafe to rely on, how corrections are reviewed, and what record of the original proposal is needed for quality analysis. Listen for indicators such as short calls with little useful summary content, proposals accepted without review, and corrections that erase the distinction between generated and confirmed information.

Test cases:

- `20.40.010.130.020.010` View the Copilot summary of a conversation in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing conversation insight is required.

#### Review the disposition code captured on a wrapped-up conversation in Dynamics 365 Contact Center (20.40.010.130.030)

- Work item type: System process
- Type: Governance
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Menu path: Customer support > Customer experience > Disposition code
- Menu item: &pagetype=control&controlName=MscrmControls.ModernAdmin.OCDispositionCodeConfigControl
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/configure-disposition-codes

A service supervisor reviews the disposition information recorded after conversation wrap-up to understand how the interaction was classified. In Dynamics 365 Contact Center, the conversation information includes Disposition code control data. The reviewer relates the recorded classification to the conversation and any proposed AI summary. A generated suggestion and a representative's confirmed outcome serve different business purposes. Their distinction matters when reporting why customers contacted service and what happened next. Empty or unclear classification information should be followed up rather than interpreted as a known outcome. Reviewing recorded data does not establish that a native approval or correction workflow has taken place. Findings should go to the owner of wrap-up definitions and service reporting so inconsistent usage can be addressed. Questions to ask include how representatives choose between similar outcomes, who reviews disputed classifications, and how reporting separates confirmed results from AI suggestions. Listen for indicators such as free-text alternatives for the same result, empty dispositions on completed interactions, and quality reports that cannot distinguish a proposal from an accepted outcome.

Test cases:

- `20.40.010.130.030.010` View the disposition code control data of a conversation in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. A wrapped-up conversation is required.

#### Review the record linked to a wrapped-up conversation in Dynamics 365 Contact Center (20.40.010.130.040)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A service representative reviews the record associated with a wrapped-up conversation so the recorded outcome relates to the correct customer issue. In Dynamics 365 Contact Center, the conversation's Issue reference provides the relationship to the service record. Record Title, Record Number, and Status help identify the linked issue. The representative compares that issue with what the customer discussed before relying on the wrap-up classification. A linked issue may still need investigation even though the conversation itself has ended. Missing or mistaken associations should be referred for correction rather than concealed by creating an unnecessary duplicate. This review does not resolve the service record. The outcome is a clearer connection between conversation reporting and the team that owns remaining case work. Questions to ask include how teams distinguish a completed discussion from a resolved issue, who corrects an incorrect wrap-up association, and how repeat contacts are reflected against the same case. Listen for indicators such as wrapped-up conversations linked to unrelated issues, duplicate case creation, and reporting that treats conversation closure as case resolution.

Test cases:

- `20.40.010.130.040.010` View the record linked to a conversation in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. A conversation with a linked record is required.

### Hand over automated conversations to a representative with context in Dynamics 365 Contact Center (20.40.010.140)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

In Dynamics 365 Contact Center, an automated interaction is handed to a representative when human assistance is needed. Relevant request and conversation context supports continuation without asking the customer to start the explanation again. The outcome is an informed interaction whose commitments and next steps remain understandable.

#### Review the conversation context a representative receives after handover (20.40.010.140.020)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A service representative reviews the context received after an automated conversation is handed over so human support can continue from the customer's current position. In Dynamics 365 Contact Center, the Active Conversation Details tab brings together Customer profile, Conversation summary, Issue snapshot, and Disposition Code. Recent records and Recent activities provide additional relationship history. The form also includes Proactive Engagement context. The representative uses the available information to understand the concern and identify what still needs human attention. The presence of a form section does not replace checking that its content relates to the actual discussion. Missing issue context or an incomplete summary should be clarified before the customer is asked to repeat the whole interaction. The review prepares an informed continuation or referral to the service owner responsible for the unresolved work. Questions to ask include which details from automated assistance are essential at arrival, how representatives recognize actions already attempted, and who resolves conflicting handover information. Listen for indicators such as empty arrival summaries, repeated identity questions, and recent records that do not explain why the interaction was escalated.

Test cases:

- `20.40.010.140.020.010` View the summary and issue snapshot of an active conversation in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing conversation handled by an AI agent is required.

#### Hand a voice call to an agent with the record context in Dynamics 365 Contact Center (20.40.010.140.030)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A receiving service representative reviews the customer and issue context when a voice interaction is escalated for human assistance. In Dynamics 365 Contact Center, the Active Conversation form includes Customer, Conversation summary, and Issue. Transfer and escalation counts provide context about earlier changes in handling. The related Record form includes title, customer, type, origin, priority, status, subject, and description. The representative relates this information to the caller's unresolved concern before continuing investigation. Earlier automated assistance and a linked service record are distinct sources of context and should not be assumed to contain identical information. If the issue reference is absent or the summary omits a critical action, the receiving team needs clarification. The intended outcome is a call handoff that preserves continuity and makes the next service responsibility understandable. Questions to ask include what callers have already explained before human support joins, which previous actions must not be repeated, and who repairs missing context after escalation. Listen for indicators such as callers repeating account details, summaries that omit attempted solutions, and escalations arriving without a usable issue reference.

Test cases:

- `20.40.010.140.030.010` Review the record context for an escalated conversation in Dynamics 365 Contact Center — Design only; do not save, send or place a call. An existing conversation and a linked record are required.

### Consult and complete a warm handover in Dynamics 365 Contact Center (20.40.010.150)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/set-up-consult-ai-agents
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/enable-transfer-consult
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-consult-microsoft-teams-user
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/voice-channel-transfer-consult

In Dynamics 365 Contact Center, a representative consults a receiving colleague and coordinates a warm handover. The transition distinguishes advice from the point at which responsibility for assisting the customer changes. The outcome is an informed interaction whose commitments and next steps remain understandable.

#### Record a warm handover note in Dynamics 365 Contact Center (20.40.010.150.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/enable-transfer-consult

A service representative records a warm handover note when consulting a colleague before transferring responsibility for a caller. In Dynamics 365 Contact Center, the Note quick create form provides Title, Note Text, and an attachment option. The note should explain the issue, relevant work so far, and the assistance the receiving colleague is being asked to provide. Consultation availability is a separate configuration concern represented by the consult settings. Queue information helps establish the intended receiving team, while transfer counts provide additional conversation context. The representative needs to consider how the note relates to the service record so it remains useful after the call moves on. Writing a note should not be treated as proof that consultation or transfer has completed. Missing recipient context or an unclear next action should be resolved before responsibility is considered handed over. Questions to ask include what a colleague needs before accepting a caller, how the handover is introduced, and where the receiving team finds the agreed next action. Listen for indicators such as callers repeating their issue after transfer, consultation notes detached from the service record, and uncertainty about which team accepted responsibility.

Test cases:

- `20.40.010.150.010.010` Draft a handover note in Dynamics 365 Contact Center — Design only; do not save, send or place a call. An active record for the note is required.

### Answer from approved knowledge with sources in Dynamics 365 Contact Center (20.40.010.160)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/knowledge-verbatim

In Dynamics 365 Contact Center, service assistance uses approved knowledge to form a response relevant to the customer's question. The source supports review of the answer rather than serving as a guarantee that every generated statement is correct. The outcome is an informed interaction whose commitments and next steps remain understandable.

#### Review the knowledge sources an AI agent answers from (20.40.010.160.010)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A knowledge owner reviews the sources available to an AI agent before relying on its answers to customer service questions. For Dynamics 365 Contact Center support, this review takes place in the agent's Knowledge area in Microsoft Copilot Studio. The Knowledge area distinguishes an authoritative Dynamics 365 documentation source from a structured search source over service and customer information. The structured-search scope includes service records, contacts, accounts, and service-level information. Source purpose and active status matter because approval and availability are different considerations. A source described as authoritative still needs a business owner who keeps its intended scope clear. An inactive source should not be assumed to contribute to the agent's answers. This review concerns knowledge grounding and does not itself configure citations or prove that a particular answer used a source. The findings support decisions about source maintenance, answer quality review, and escalation when approved information is insufficient. Questions to ask include how content becomes approved for customer answers, who retires outdated material, and how teams trace a disputed answer back to its supporting information. Listen for indicators such as inactive sources left unexplained, answers drawing on unapproved content, and no owner for correcting stale guidance.

Test cases:

- `20.40.010.160.010.010` View the knowledge sources of the Support Operations Agent in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. The signed-in user must be able to read the agent.
- `20.40.010.160.010.020` View the status of the Customer Service Structured Search source in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. The signed-in user must be able to read the agent.

### Answer authenticated routine questions without a queue in Dynamics 365 Contact Center (20.40.010.170)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

In Dynamics 365 Contact Center, an automated agent addresses a routine question within its defined assistance and authentication boundaries. Requests outside those boundaries require an appropriate next path rather than unrestricted automated action. The outcome is an informed interaction whose commitments and next steps remain understandable.

#### Verify the caller against the contact record in Dynamics 365 Contact Center (20.40.010.170.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A service representative compares a caller's details with an existing contact before discussing an account-specific concern. In Dynamics 365 Contact Center, the Contact form provides Full Name, Job Title, Account Name, Email, Business Phone, Mobile Phone, and Preferred Method of Contact. The Details tab also provides contact preferences such as Phone. These details help the representative recognize a possible customer match. Matching a name or number is not the same as completing the organization's authentication process. The representative needs to apply the agreed disclosure policy before sharing account information. An unmatched caller or a shared number should be referred through the appropriate verification route rather than resolved by assumption. The outcome supports a controlled continuation of service with the identity decision understood by the next owner. Questions to ask include how identity is established beyond a familiar phone number, which account facts require stronger assurance, and who handles callers whose contact information no longer matches. Listen for indicators such as identification based only on a name, shared business numbers, and representatives treating preferred contact information as proof of identity.

Test cases:

- `20.40.010.170.010.010` Match a caller to a contact by phone number in Dynamics 365 Contact Center — Design only; do not save, send or place a call. An existing contact with a phone number is required.

### Engage in email with customers in Dynamics 365 Customer Service (20.40.010.200)

- Work item type: Scenario
- Type: Transactional
- Status: 30 - Updated
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service

In Dynamics 365 Customer Service, a representative responds to a customer's service request through email. The correspondence retains enough issue and follow-up context for continued handling by the service team. The outcome is an informed interaction whose commitments and next steps remain understandable.

### Engage in person with customers in Dynamics 365 Customer Service (20.40.010.300)

- Work item type: Scenario
- Type: Transactional
- Status: 30 - Updated
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service

In Dynamics 365 Customer Service, a representative provides assistance during an in-person interaction. Relevant issue details, advice and outstanding actions are retained when the request needs continuing service work. The outcome is an informed interaction whose commitments and next steps remain understandable.

### Engage over the phone with customers in Dynamics 365 Customer Service (20.40.010.400)

- Work item type: Scenario
- Type: Transactional
- Status: 30 - Updated
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service

In Dynamics 365 Customer Service, a representative assists a customer over the telephone. The conversation clarifies the request and leaves important commitments or continuing work understandable after the call. The outcome is an informed interaction whose commitments and next steps remain understandable.

### Resolve customer requests through self-service using Customer Intent Agent in Dynamics 365 Contact Center (20.40.010.500)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/dynamics365/contact-center/administer/overview-customer-intent-agent
https://learn.microsoft.com/dynamics365/contact-center/administer/manage-customer-intent-agent

The Customer Intent Agent in Dynamics 365 Contact Center identifies what customers need during chat and voice self-service, asks follow-up questions, and carries out supported actions. When a request needs a person, the agent escalates the conversation and suggests next steps to the representative, so that customers resolve more requests without waiting.

### Work cases from Outlook and Teams using Service in Microsoft 365 Copilot (20.40.010.600)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/dynamics365/customer-service/use/service-agent-overview
https://learn.microsoft.com/dynamics365/customer-service/use/use-service-agent-outlook

Service representatives use Service in Microsoft 365 Copilot to get case and customer summaries, key details from email, and draft replies while they work in Outlook and Teams. They also complete service tasks such as updating case notes and status in Dynamics 365 Customer Service without switching apps, so customers receive faster, well-informed responses.

## Coordinate case work (20.40.015.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Functional area: Business process catalog > Contact to resolution
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/use/customer-service-hub-user-guide-create-a-case
https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases

Case coordinators organize the activities and relationships needed to progress case work. They identify related or duplicate work, maintain tasks and clarify responsibility for outstanding actions. Coordination preserves the difference between linking records and deciding that two records represent the same issue. The outcome is a coherent plan for handling the case without losing distinct customer concerns.

### Merge two cases together in Dynamics 365 Customer Service (20.40.015.010)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Customer Service; Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/use/customer-service-hub-user-guide-merge-cases

In Dynamics 365 Customer Service, a case coordinator considers whether two cases represent the same issue and should be combined. Distinct concerns and important context are preserved rather than assuming that similar customer details justify a merge. The outcome is a coherent plan for handling the case without losing distinct customer concerns.

### Merge or link two CAPA cases together in Dynamics 365 Supply Chain Management (20.40.015.020)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management; Business Central; Field Service; Finance
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

In Dynamics 365 Supply Chain Management, a quality coordinator examines whether CAPA cases concern the same or related quality work. Linking and merging are treated as different decisions so that distinct investigations are not combined without justification. The outcome is a coherent plan for handling the case without losing distinct customer concerns.

#### Work with CAPA cases (Merge or link two CAPA cases together in Dynamics 365 Supply Chain Management) (20.40.015.020.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

A quality case owner reviews two corrective and preventive action cases when they appear to describe the same concern or related investigation. In Dynamics 365 Supply Chain Management, the case is reviewed in Common, Cases, All cases. The owner compares the underlying issue and the responsibility for outstanding work before deciding how the cases should be treated. Duplicate records and related but distinct concerns need different business decisions. The review should identify which case carries the main investigation and which context must remain traceable. Combining ownership should not hide open actions or the history needed by quality reviewers. Where the relationship is unclear, the quality owner needs to resolve that ambiguity before the cases are treated as one body of work. The intended handoff is an understandable case history and clear responsibility for the remaining corrective work. Questions to ask include how teams recognize a true duplicate, what history must remain available, and who authorizes consolidation when investigations have different owners. Listen for indicators such as the same concern being investigated twice, conflicting action ownership, and quality reports counting related cases as separate incidents without explanation.

Test cases:

- `20.40.015.020.010.010` View a Cases record — An existing record on the All cases page is required.

### Create tasks for cases in Dynamics 365 Customer Service (20.40.015.100)

- Work item type: Scenario
- Type: Transactional
- Status: 30 - Updated
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/automatically-create-case-from-email
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/set-up-queues-manage-activities-cases
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/customer-service-hub-user-guide-create-a-case
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/customer-service-hub-user-guide-create-and-manage-parent-and-child-cases
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/use-case-creation-agent

In Dynamics 365 Customer Service, a case worker creates and maintains tasks representing the actions needed to progress a case. Each task contributes to an understandable plan without equating task creation with completion of the customer request. The outcome is a coherent plan for handling the case without losing distinct customer concerns.

### Create tasks for cases  in Dynamics 365 Supply Chain Management (20.40.015.200)

- Work item type: Scenario
- Type: Transactional
- Status: 30 - Updated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

In Dynamics 365 Supply Chain Management, a case worker creates and maintains tasks representing the actions needed to progress a case. Each task contributes to an understandable plan without equating task creation with completion of the customer request. The outcome is a coherent plan for handling the case without losing distinct customer concerns.

#### Work with cases (Create tasks for cases  in Dynamics 365 Supply Chain Management) (20.40.015.200.100)

- Work item type: System process
- Type: Transactional
- Status: 30 - Updated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

A case coordinator organizes follow-up tasks when a service case needs work beyond the current review. In Dynamics 365 Supply Chain Management, the case is reviewed in Common, Cases, All cases. The coordinator considers the outstanding action, the responsible person, and what completion needs to demonstrate. Follow-ups, documentation requests, and approval work are examples of the task purposes described in the case context. The case relationship keeps the action understandable as part of the wider issue. Assignment should distinguish the person doing the work from the person accountable for the case outcome. Unclear responsibility or dependencies should be resolved before the case is treated as progressing toward completion. The resulting task plan supports follow-up and a return of useful completion information to the case owner. Questions to ask include how work is divided when several teams contribute, what makes an action complete, and who intervenes when a dependent task stalls. Listen for indicators such as unassigned follow-ups, approvals tracked separately from the case, and tasks marked complete without the information needed to continue resolution.

Test cases:

- `20.40.015.200.100.200` View a Cases record — An existing record on the All cases page is required.

### Create tasks for CAPA cases in Dynamics 365 Supply Chain Management (20.40.015.300)

- Work item type: Scenario
- Type: Transactional
- Status: 30 - Updated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

In Dynamics 365 Supply Chain Management, a quality worker records tasks needed to investigate or progress a CAPA case. Outstanding activities remain distinguishable from approved corrective actions and demonstrated effectiveness. The outcome is a coherent plan for handling the case without losing distinct customer concerns.

#### Work with CAPA cases (Create tasks for CAPA cases in Dynamics 365 Supply Chain Management) (20.40.015.300.100)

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
https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/capa-set-up-case-components

A quality coordinator defines follow-up work when a corrective and preventive action case needs additional investigation or action. In Dynamics 365 Supply Chain Management, the case is reviewed in Common, Cases, All cases. The coordinator relates each proposed task to the concern being managed by the case. The business decision is who will carry out the action and what result the quality owner needs before continuing. Corrective work and preventive follow-up should remain distinguishable where they have different purposes or completion evidence. Dependencies between contributors need attention so one completed task does not conceal another unresolved obligation. A task with no accountable owner or unclear completion criteria should be clarified before it is relied on in case follow-up. The intended outcome is an understandable plan of work returned to the CAPA case owner for progress review. Questions to ask include how teams turn investigation findings into accountable actions, what demonstrates that preventive work is effective, and who resolves delays between quality and operational teams. Listen for indicators such as actions managed in separate spreadsheets, recurring concerns despite completed tasks, and case progress that cannot be explained by the underlying work.

Test cases:

- `20.40.015.300.100.200` View a Cases record — An existing record on the All cases page is required.

## Follow up on service requests (20.40.020.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Customer Service; Copilot Cowork
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Functional area: Business process catalog > Contact to resolution
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/set-up-case-closure
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/set-up-case-resolution-agent

Service staff maintain contact and agreed next steps while a request remains open. Follow-up can involve customers, colleagues, suppliers or an automated agent operating within a defined purpose. It includes communicating progress and arranging support callbacks or adviser discussions. The outcome sustains continuity of assistance without treating an adviser follow-up as deployment of a service-delivery resource.

### Communicate case lifecycle updates in Dynamics 365 Customer Service (20.40.020.010)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Customer Service; Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Functional areas > Customer experience > Contact center > Customer service

In Dynamics 365 Customer Service, service staff communicate meaningful lifecycle changes to people affected by a case. The update explains the relevant progress or next step without promising an outcome not yet established. The outcome sustains continuity of assistance without treating an adviser follow-up as deployment of a service-delivery resource.

### Send an update of a CAPA case status or CAPA activity to customer or other interested party in Dynamics 365 Supply Chain Management (20.40.020.020)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management; Business Central; Field Service; Finance
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

In Dynamics 365 Supply Chain Management, quality staff communicate CAPA status or activity progress to the relevant customer or interested party. The message distinguishes recorded progress from a confirmed quality outcome. The outcome sustains continuity of assistance without treating an adviser follow-up as deployment of a service-delivery resource.

#### Work with CAPA cases (Send an update of a CAPA case status or CAPA activity to customer or other interested party in Dynamics 365 Supply Chain Management) (20.40.020.020.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

A quality case owner prepares an update when a corrective and preventive action case or its related activity changes and interested parties need to understand the progress. In Dynamics 365 Supply Chain Management, the case is reviewed in Common, Cases, All cases. The owner distinguishes the overall case position from progress on an individual activity. The update should explain what changed and what the recipient needs to know about remaining work. Customer and internal recipients may need different levels of detail. The owner considers who may receive the information and who is responsible for explaining an unexpected delay. Notification arrangements are separate from the business review of the case status. An unclear recipient or unconfirmed activity outcome should be resolved before the update is relied on as an accurate account of progress. Questions to ask include which changes warrant a customer update, who checks the accuracy of activity progress, and how teams handle a notification that does not reach the intended recipient. Listen for indicators such as customers repeatedly requesting progress, inconsistent messages from different action owners, and status changes that nobody explains.

Test cases:

- `20.40.020.020.010.010` View a Cases record — An existing record on the All cases page is required.

#### Work with CAPA cases (Send CAPA case close notifications in Dynamics 365 Supply Chain Management) (20.40.020.020.020)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

A quality case owner prepares a closure notification when a corrective and preventive action case is ready to be communicated as complete. In Dynamics 365 Supply Chain Management, the case is reviewed in Common, Cases, All cases. The owner reviews the closing outcome and the work that justifies telling interested parties the case is finished. Closure communication is distinct from an interim update about an individual activity. The message should make the result understandable to the customer or other recipient without exposing unnecessary internal detail. Any remaining obligation needs a clear owner rather than disappearing behind a closed-case message. The notification should not be treated as evidence that the underlying corrective work was effective by itself. The outcome is a documented communication handoff with a clear route for questions or a returning concern. Questions to ask include what must be agreed before completion is communicated, who approves closure wording, and how customers respond when they believe the concern remains unresolved. Listen for indicators such as closure notices sent before action review, recipients surprised by completion, and reopened concerns with no reference to the original outcome.

Test cases:

- `20.40.020.020.020.010` View a Cases record — An existing record on the All cases page is required.

### Place a proactive fraud call from the active customer record in Dynamics 365 Contact Center (20.40.020.030)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

In Dynamics 365 Contact Center, a representative initiates a fraud-related follow-up from the relevant customer context. Contact permission and the sensitivity of the discussion govern what can be communicated or acted upon. The outcome sustains continuity of assistance without treating an adviser follow-up as deployment of a service-delivery resource.

#### Place a proactive call from a record in Dynamics 365 Contact Center (20.40.020.030.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A service representative prepares a proactive call when an active customer issue, such as a fraud concern, needs direct discussion. In Dynamics 365 Contact Center, the Phone Call form records Subject, Call From, Call To, Phone Number, Direction, Description, Regarding, and Duration. Priority, Due, Status, and Owner provide additional activity context. The related service record provides the title, customer, origin, priority, and issue status that explain why contact is needed. The representative checks the intended customer and the purpose of the call before disclosing sensitive information. The Regarding relationship helps keep the planned activity connected to the issue. Dialing and recording an outcome remain separate from drafting a call log. If customer identity or authority to make the contact is unclear, the responsible service lead should resolve it before outreach continues. Questions to ask include who authorizes proactive fraud contact, how callers establish identity before discussing the concern, and where unsuccessful attempts and agreed next actions are recorded. Listen for indicators such as calls from personal phones, activities with no related issue, and sensitive information disclosed before the customer is verified.

Test cases:

- `20.40.020.030.010.010` Draft a phone call log against a record in Dynamics 365 Contact Center — Design only; do not save, send or place a call. An existing record with a customer phone number is required.

### Initiate proactive contact on the preferred permitted channel in Dynamics 365 Contact Center (20.40.020.040)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/configure-proactive-engagement
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/overview-proactive-engagement
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/proactive-engagement-best-practices
https://learn.microsoft.com/en-us/dynamics365/contact-center/use/how-proactive-engagement-works
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/proactive-chat

In Dynamics 365 Contact Center, service staff initiate follow-up using a suitable channel that the customer is permitted and expected to receive. A recorded preference is considered with the purpose and authorization for the contact. The outcome sustains continuity of assistance without treating an adviser follow-up as deployment of a service-delivery resource.

#### Check a customer's preferred contact method before proactive contact in Dynamics 365 Contact Center (20.40.020.040.010)

- Work item type: System process
- Type: Master data
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/overview-proactive-engagement

A service representative reviews customer contact preferences before initiating proactive outreach. In Dynamics 365 Contact Center, the Contact form includes Preferred Method of Contact and permissions for Email, Phone, Fax, and Mail. The preference choices include Any, Email, Phone, Fax, and Mail. A preferred method expresses how the customer would like to be contacted, while permission affects whether that route is appropriate to use. The representative considers both before planning the next contact. A conflict between preference and permission needs resolution rather than an assumption that preference overrides the restriction. Updating a preference is separate from sending a message or placing a call. The outcome informs the outreach owner about a suitable contact route and any data correction needed first. Questions to ask include how preference changes are obtained from customers, who resolves conflicting permission information, and what happens when the preferred route cannot be used. Listen for indicators such as outreach on a restricted channel, stale preference records, and representatives choosing another route without understanding the customer's wishes.

Test cases:

- `20.40.020.040.010.010` View a contact's preferred contact method and channel permissions in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing contact is required.
- `20.40.020.040.010.020` Update a contact's preferred contact method in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. Updating requires separate execution approval and a disposable contact.

#### Review an open record before proactive contact in Dynamics 365 Contact Center (20.40.020.040.020)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/overview-proactive-engagement

A service representative reviews a customer's open issue before proactive outreach to avoid repeating or contradicting work already in progress. In Dynamics 365 Contact Center, the Record form provides Record Title, Customer, Contact, Origin, Priority, and Status. These details help establish whose issue is open and why it matters to the planned communication. The representative relates the outreach purpose to the existing issue rather than considering contact eligibility alone. An escalated or sensitive concern may need coordination with its current owner. The review should distinguish useful follow-up from another contact that creates confusion. Unclear status or conflicting ownership should be clarified before the customer receives a new message. The outcome is an informed decision about how outreach fits with the existing service plan. Questions to ask include which open issues change the timing of contact, who coordinates outreach with the case owner, and how contradictory customer messages are prevented. Listen for indicators such as proactive messages sent during an unresolved escalation, repeated requests for information already supplied, and outreach teams unaware of current case commitments.

Test cases:

- `20.40.020.040.020.010` View an open record for a customer in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing record for a contact is required.

### Complete low-risk outbound conversations with an AI agent in Dynamics 365 Contact Center (20.40.020.060)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/configure-agents-for-ai-led-proactive-engagement

In Dynamics 365 Contact Center, an AI agent conducts an outbound interaction for an accepted low-risk purpose. The engagement remains within its defined communication and action boundaries and has an appropriate path for exceptions. The outcome sustains continuity of assistance without treating an adviser follow-up as deployment of a service-delivery resource.

#### Review the input and result attributes of an automated outbound call in Dynamics 365 Contact Center (20.40.020.060.020)

- Work item type: System process
- Type: Analytical
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Menu path: Support experience > Productivity > Proactive engagements
- Menu item: &pagetype=control&controlName=MscrmControls.ModernAdmin.ProactiveEngagementControl
- Functional area: Functional areas > Customer experience > Contact center

A contact center administrator reviews the inputs and results associated with an automated outbound interaction when checking what context was provided and what came back. In Dynamics 365 Contact Center, the proactive delivery information includes keyword and value pairs associated with a delivery. An Input or Result type distinguishes information supplied to the interaction from information recorded afterward. The reviewer considers each pair in relation to the intended business purpose of the delivery. Input data should be meaningful to the automated conversation rather than merely present. Results need a clear interpretation and a downstream owner if they are to support follow-up. Missing or ambiguous values should prompt investigation instead of an assumption that the interaction completed successfully. This review is separate from launching an outbound call or acting on a result. Questions to ask include which customer context is necessary before an automated reminder begins, how returned results drive follow-up, and who controls retention of sensitive values. Listen for indicators such as excessive personal information in inputs, results that no team uses, and deliveries whose outcome cannot be explained from the recorded information.

Test cases:

- `20.40.020.060.020.010` View the input and result attributes of a proactive delivery in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. A proactive delivery with attributes is required; delivery data is created by support, not by this test.

### Book and maintain appointments in the adviser calendar in Dynamics 365 Contact Center (20.40.020.070)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/use/use-agent-calendar

In Dynamics 365 Contact Center, service staff arrange and maintain an adviser appointment that continues assistance on a request. The calendar arrangement is support follow-up rather than deployment of a technician for service delivery. The outcome sustains continuity of assistance without treating an adviser follow-up as deployment of a service-delivery resource.

#### Book an appointment with a customer on the Appointment form in Dynamics 365 Contact Center (20.40.020.070.010)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A service representative books an appointment when a customer needs time with an adviser rather than an immediate conversation. In Dynamics 365 Contact Center, the Appointment form captures the engagement and its schedule. The form includes Required and Optional attendees, Subject, Location, a Microsoft Teams meeting option, and Regarding. Start Time, End Time, All Day Event, and Duration describe the planned time. The adviser is represented as a required attendee and the customer is associated through Regarding for this appointment arrangement. The representative needs an agreed way to establish adviser availability before relying on the booking. An appointment record alone should not be treated as proof that a slot was reserved without conflict or that the customer was notified. Unavailable time or unclear attendee responsibility needs coordination before the appointment is handed over for delivery. Questions to ask include where authoritative adviser availability is held, how booking conflicts are resolved, and who confirms the arrangement and later changes with the customer. Listen for indicators such as double-booked advisers, appointments without a customer association, and separate calendars that disagree about the reserved time.

Test cases:

- `20.40.020.070.010.010` Create an appointment for a customer with an adviser in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. A disposable contact, an adviser user and a separate write approval are required; do not book against a real customer.
- `20.40.020.070.010.020` View an appointment's attendees, regarding customer and schedule in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing appointment is required.

#### Reschedule an existing appointment on the Appointment form in Dynamics 365 Contact Center (20.40.020.070.020)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A service representative or supervisor reschedules an existing appointment when the customer or adviser can no longer use the agreed time. In Dynamics 365 Contact Center, the Appointment form provides the existing booking context. Start Time and End Time in Scheduling Information describe the revised arrangement. Status in the form header helps the reviewer understand the booking's current position. The representative changes the existing appointment rather than creating another booking for the same commitment. The new time needs coordination with the adviser and customer before it is treated as agreed. Conflicting availability or an uncertain booking state should be resolved with the calendar owner. Maintaining the appointment record is separate from notifying attendees or releasing and reserving calendar capacity. Questions to ask include how a replacement time is agreed, who checks for conflicts with the adviser's other commitments, and how customers learn that the original time no longer applies. Listen for indicators such as appointments deleted and recreated, multiple bookings for one request, and customers arriving at an earlier time because the change was not communicated.

Test cases:

- `20.40.020.070.020.010` Change the start and end time of an existing appointment in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. A disposable appointment and a separate write approval are required.

#### Book an adviser appointment in Dynamics 365 Contact Center (20.40.020.070.030)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A service representative prepares an adviser appointment when a caller needs follow-up, including a request received outside support hours. In Dynamics 365 Contact Center, the Appointment form holds the planned engagement. Subject, Location, Regarding, and Description explain the purpose and customer relationship. Start Time, End Time, All Day Event, and Duration describe the planned timing. Required and Optional attendees identify the people involved, while Priority, Status, and Owner provide additional handling context. The representative considers which adviser should take responsibility and how the offered time is agreed with the caller. A drafted appointment is not a substitute for confirming availability or communicating the arrangement. A booking with no clear owner or uncertain customer association needs clarification before the follow-up is handed over. Questions to ask include how after-hours callers are offered suitable times, who confirms the appointment with the customer, and what happens when an adviser or customer misses the meeting. Listen for indicators such as bookings recorded on paper, follow-up promises without an assigned adviser, and customers receiving no confirmation of the planned time.

Test cases:

- `20.40.020.070.030.010` Draft an adviser appointment for a caller in Dynamics 365 Contact Center — Design only; do not save, send or place a call. A contact to book for is required.

### Follow up on a case with stakeholders in Dynamics 365 Customer Service (20.40.020.100)

- Work item type: Scenario
- Type: Transactional
- Status: 30 - Updated
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/set-up-case-closure

In Dynamics 365 Customer Service, a representative follows up with the customer or other stakeholders about an open case. The contact clarifies progress, required information or agreed next steps and leaves responsibility understandable. The outcome sustains continuity of assistance without treating an adviser follow-up as deployment of a service-delivery resource.

### Follow up with a customer about a case in Dynamics 365 Customer Service (20.40.020.200)

- Work item type: Scenario
- Type: Transactional
- Status: 60 - Deprecated
- Products: Customer Service
- Alt. sequence: 20.40.020.100
- Functional area: Functional areas > Customer experience > Contact center > Customer service

### Follow up with a vendor about a case in Dynamics 365 Customer Service (20.40.020.300)

- Work item type: Scenario
- Type: Transactional
- Status: 60 - Deprecated
- Products: Customer Service
- Alt. sequence: 20.40.020.100
- Functional area: Functional areas > Customer experience > Contact center > Customer service

### Follow up about a CAPA case in Dynamics 365 Customer Service (20.40.020.400)

- Work item type: Scenario
- Type: Transactional
- Status: 30 - Updated
- Products: Customer Service
- Functional area: Functional areas > Operations > Production > Manufacturing quality

In Dynamics 365 Customer Service, service staff coordinate a CAPA-related follow-up through the Customer Service context. The communication remains distinct from performing or approving corrective work in the underlying quality process. The outcome sustains continuity of assistance without treating an adviser follow-up as deployment of a service-delivery resource.

### Re-engage stalled cases with Copilot Cowork (20.40.020.500)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/

Service managers and representatives use Copilot Cowork to review stalled cases, identify who owns the next action, and draft tailored outreach to customers, colleagues, or vendors. The user reviews each message before it is sent, so that progress restarts without losing context.

### Follow up on pending cases using Case Management Agent in Dynamics 365 Customer Service (20.40.020.600)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/dynamics365/customer-service/administer/set-up-case-closure

The Case Management Agent in Dynamics 365 Customer Service sends follow-up email to customers on cases that are waiting for a reply and closes cases automatically when customers don't respond after a set number of follow-ups. Representatives spend less time chasing responses, and inactive cases close consistently according to policy.

## Merge cases (20.40.030.000)

- Work item type: Process
- Type: Transactional
- Status: 60 - Deprecated
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Alt. sequence: 20.40.015.010; 20.40.015.020
- Functional area: Business process catalog > Contact to resolution

As a Customer Service Representative (CSR),

I want to merge duplicate cases into a single case, So that I can avoid redundancy and improve case tracking.

STEPS TO MERGE CASES IN D365 CUSTOMER SERVICE

In Microsoft Dynamics 365 Customer Service, merging duplicate or related cases ensures a streamlined case management process by consolidating information into a single case record.

--------------------------------------------------------------------------------

- 1. WHEN TO MERGE CASES

Merging is useful when: A customer submits multiple cases for the same issue. Two agents create separate cases for the same customer request. A case is mistakenly duplicated.

--------------------------------------------------------------------------------

- 2. STEPS TO MERGE CASES IN D365 CUSTOMER SERVICE

STEP 1: OPEN THE CASE LIST VIEW

- 1. Navigate to Service > Cases in D365.
- 2. Identify the cases you want to merge.

STEP 2: SELECT CASES TO MERGE

- 1. Select the primary case (the case that will remain).
- 2. Select the secondary case(s) (the ones to be merged into the primary case).
- 3. Click on the "Merge Cases" option in the command bar.

STEP 3: CONFIRM THE MERGE DETAILS

- 1. A confirmation dialog will appear.
- 2. Choose how to handle activities:
- Keep activities and merge them into the primary case.
- Close activities in the secondary case(s).
- 3. Confirm that the selected primary case is correct.
- 4. Click Merge.

STEP 4: VERIFY THE MERGED CASE

- 1. Open the primary case.
- 2. Ensure that:
- Notes, emails, and activities from the secondary case(s) have been transferred.
- The case status and owner remain unchanged.
- 3. The merged cases are now marked as Canceled and linked in the Case Timeline.

--------------------------------------------------------------------------------

- 3. IMPORTANT CONSIDERATIONS

- Merging is irreversible – verify case details before merging.
- All activities from secondary cases will be linked to the primary case.
- SLAs on the primary case remain active; merged cases lose their SLA tracking.
- Security roles must allow merging cases.

### Merge two cases together in Dynamics 365 Customer Service (20.40.030.100)

- Work item type: Scenario
- Type: Transactional
- Status: 60 - Deprecated
- Products: Customer Service
- Alt. sequence: 20.40.015.010
- Functional area: Functional areas > Customer experience > Contact center > Customer service

As a Customer Service Representative (CSR), I want to merge duplicate cases into a single case, So that I can avoid redundancy and improve case tracking. STEPS TO MERGE CASES IN DYNAMICS 365 CUSTOMER SERVICE In Microsoft Dynamics 365 Customer Service, merging duplicate or related cases ensures a streamlined case management process by consolidating information into a single case record. --------------------------------------------------------------------------------
- 1. WHEN TO MERGE CASES Merging is useful when: A customer submits multiple cases for the same issue. Two agents create separate cases for the same customer request. A case is mistakenly duplicated. --------------------------------------------------------------------------------
- 2. STEPS TO MERGE CASES IN DYNAMICS 365 CUSTOMER SERVICE STEP 1: OPEN THE CASE LIST VIEW 1. Navigate to Service > Cases in Dynamics 365. 2. Identify the cases you want to merge. STEP 2: SELECT CASES TO MERGE 1. Select the primary case (the case that will remain). 2. Select the secondary case(s) (the ones to be merged into the primary case). 3. Click on the "Merge Cases" option in the command bar. STEP 3: CONFIRM THE MERGE DETAILS 1. A confirmation dialog will appear. 2. Choose how to handle activities: * Keep activities and merge them into the primary case. * Close activities in the secondary case(s). 3. Confirm that the selected primary case is correct. 4. Click Merge. STEP 4: VERIFY THE MERGED CASE
- 1. Open the primary case. 2. Ensure that: * Notes, emails, and activities from the secondary case(s) have been transferred. * The case status and owner remain unchanged. 3. The merged cases are now marked as Canceled and linked in the Case Timeline. --------------------------------------------------------------------------------
- 3. IMPORTANT CONSIDERATIONS * Merging is irreversible – verify case details before merging. * All activities from secondary cases will be linked to the primary case. * SLAs on the primary case remain active; merged cases lose their SLA tracking. * Security roles must allow merging cases.

### Merge or link two CAPA cases together in Dynamics 365 Supply Chain Management (20.40.030.200)

- Work item type: Scenario
- Type: Transactional
- Status: 60 - Deprecated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Alt. sequence: 20.40.015.020
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

#### Work with CAPA cases (Merge or link two CAPA cases together in Dynamics 365 Supply Chain Management) (20.40.030.200.100)

- Work item type: System process
- Type: Transactional
- Status: 60 - Deprecated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Alt. sequence: 20.40.015.020.010
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

On the Cases page, perform the work that backs "Merge or link two CAPA cases together in Dynamics 365 Supply Chain Management".

Test cases:

- `20.40.030.200.100.200` View a Cases record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

## Re-assign case to another team/individual (20.40.040.000)

- Work item type: Process
- Type: Transactional
- Status: 60 - Deprecated
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Alt. sequence: 20.30.010.010; 20.30.010.020; 20.30.010.030
- Functional area: Business process catalog > Contact to resolution

As a Customer Service Supervisor,

I want to reassign cases to the correct team or agent, So that the issue is handled efficiently by the appropriate resource.

STEPS TO REASSIGN CASES TO ANOTHER TEAM OR INDIVIDUAL IN D365 CUSTOMER SERVICE

Reassigning cases in Microsoft Dynamics 365 Customer Service ensures that the right team or agent handles the issue efficiently. This guide outlines the steps to reassign a case to another team or individual.

--------------------------------------------------------------------------------

- 1. WHEN TO REASSIGN A CASE

The case was assigned to the wrong agent. A different team specializes in the issue. The original agent is unavailable. The case requires escalation to a senior agent or supervisor.

--------------------------------------------------------------------------------

- 2. STEPS TO REASSIGN A CASE IN D365 CUSTOMER SERVICE

STEP 1: OPEN THE CASE RECORD

- 1. Navigate to Service > Cases in D365.
- 2. Locate the case that needs reassignment.
- 3. Click to open the case details.

STEP 2: CLICK ON "ASSIGN"

- 1. In the command bar, click Assign.
- 2. A new window will appear with assignment options.

STEP 3: CHOOSE THE NEW OWNER

- To assign the case to an individual:
- Select User, then choose the appropriate agent from the list.
- To assign the case to a team:
- Select Team, then pick the relevant support team.

STEP 4: CLICK "ASSIGN"

- The case ownership will be transferred immediately.
- The new owner or team will receive a notification (if configured).

--------------------------------------------------------------------------------

- 3. TRACKING AND MANAGING REASSIGNED CASES

View Assigned Cases: In the Case list, filter by "Owner" to see cases assigned to specific users/teams. Monitor SLAs: Ensure reassigned cases still meet SLA timelines. Update Case Notes: Document why the case was reassigned for transparency.

### Reassign a case in Dynamics 365 Customer Service (20.40.040.100)

- Work item type: Scenario
- Type: Transactional
- Status: 60 - Deprecated
- Products: Customer Service
- Alt. sequence: 20.30.010.010
- Functional area: Functional areas > Customer experience > Contact center > Customer service

As a Customer Service Supervisor, I want to reassign cases to the correct team or agent, So that the issue is handled efficiently by the appropriate resource. STEPS TO REASSIGN CASES TO ANOTHER TEAM OR INDIVIDUAL IN DYNAMICS 365 CUSTOMER SERVICE Reassigning cases in Microsoft Dynamics 365 Customer Service ensures that the right team or agent handles the issue efficiently. This guide outlines the steps to reassign a case to another team or individual. --------------------------------------------------------------------------------
- 1. WHEN TO REASSIGN A CASE The case was assigned to the wrong agent. A different team specializes in the issue. The original agent is unavailable. The case requires escalation to a senior agent or supervisor. --------------------------------------------------------------------------------
- 2. STEPS TO REASSIGN A CASE IN DYNAMICS 365 CUSTOMER SERVICE STEP 1: OPEN THE CASE RECORD 1. Navigate to Service > Cases in Dynamics 365. 2. Locate the case that needs reassignment. 3. Click to open the case details. STEP 2: CLICK ON "ASSIGN" 1. In the command bar, click Assign. 2. A new window will appear with assignment options. STEP 3: CHOOSE THE NEW OWNER * To assign the case to an individual: * Select User, then choose the appropriate agent from the list. * To assign the case to a team: * Select Team, then pick the relevant support team. STEP 4: CLICK "ASSIGN" * The case ownership will be transferred immediately. * The new owner or team will receive a notification (if configured). --------------------------------------------------------------------------------
- 3. TRACKING AND MANAGING REASSIGNED CASES View Assigned Cases: In the Case list, filter by "Owner" to see cases assigned to specific users/teams. Monitor SLAs: Ensure reassigned cases still meet SLA timelines. Update Case Notes: Document why the case was reassigned for transparency.

### Reassign a case in Dynamics 365 Supply Chain Management (20.40.040.200)

- Work item type: Scenario
- Type: Transactional
- Status: 60 - Deprecated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Alt. sequence: 20.30.010.020
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

Cases can be reassigned to different teams or individuals based on workload, expertise, or escalation needs. Dynamics 365 finance and operations apps supports manual and automated reassignment, with full audit trails.

#### Work with cases (Reassign a case in Dynamics 365 Supply Chain Management) (20.40.040.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

On the Cases page, perform the work that backs "Reassign a case in Dynamics 365 Supply Chain Management".

Test cases:

- `20.40.040.200.100.200` View a Cases record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Reassign a CAPA case in Dynamics 365 Supply Chain Management (20.40.040.300)

- Work item type: Scenario
- Type: Transactional
- Status: 60 - Deprecated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Alt. sequence: 20.30.010.030
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

#### Work with CAPA cases (Reassign a CAPA case in Dynamics 365 Supply Chain Management) (20.40.040.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

On the Cases page, perform the work that backs "Reassign a CAPA case in Dynamics 365 Supply Chain Management".

Test cases:

- `20.40.040.300.100.200` View a Cases record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

## Send knowledge article to customer (20.40.050.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Functional area: Business process catalog > Contact to resolution

As a Customer Service Representative (CSR),

I want to send a relevant Knowledge Article to a customer, So that they can quickly find answers and resolve their issue.

STEPS TO SEND A KNOWLEDGE ARTICLE TO A CUSTOMER IN D365 CUSTOMER SERVICE

Sharing a Knowledge Article with a customer helps provide quick resolutions and improve case efficiency. This guide outlines the steps to find, attach, and send a Knowledge Article in Microsoft Dynamics 365 Customer Service.

--------------------------------------------------------------------------------

- 1. WHEN TO SEND A KNOWLEDGE ARTICLE

- The article contains troubleshooting steps relevant to the case.
- The customer has a frequently asked question.
- The issue can be resolved using self-help instructions.
- The agent wants to provide additional reference material.

--------------------------------------------------------------------------------

- 2. STEPS TO SEND A KNOWLEDGE ARTICLE IN D365 CUSTOMER SERVICE

STEP 1: OPEN THE CASE RECORD

- 1. Navigate to Service > Cases in D365.
- 2. Select the case where you want to send an article.
- 3. Open the case details page.

STEP 2: SEARCH FOR A KNOWLEDGE ARTICLE

- 1. In the Case Form, locate the Knowledge Search pane (usually on the right side).
- 2. Type relevant keywords related to the issue.
- 3. Select the most appropriate Knowledge Article.
- 4. Click Associate to link the article to the case.

STEP 3: SEND THE KNOWLEDGE ARTICLE TO THE CUSTOMER

OPTION 1: SEND VIA EMAIL

- 1. Click Email a link or Attach to Email (based on your setup).
- 2. A new email window will open with the article attached or linked.
- 3. Personalize the email with:
- Case Number
- Customer Greeting
- Brief Explanation of the Article
- 4. Click Send.

OPTION 2: SEND VIA CHAT (OMNICHANNEL FOR CUSTOMER SERVICE)

- 1. If the customer is engaged in a live chat, select the article.
- 2. Click Send as a Chat Message.
- 3. The article link will be sent instantly in the chat.

OPTION 3: COPY & SHARE THE PUBLIC URL

- 1. Open the Knowledge Article.
- 2. Copy the public URL (if available).
- 3. Paste it into an email, chat, or case notes for the customer.

--------------------------------------------------------------------------------

- 3. TRACKING AND MANAGING SENT ARTICLES

- Check Email Activity – Ensure the article was sent successfully.
- Monitor Customer Engagement – If the customer hasn’t responded, follow up.
- Log Article Usage – Track how often a Knowledge Article is used.

### Send a knowledge article to a customer in Dynamics 365 Customer Service (20.40.050.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service

As a Customer Service Representative (CSR), I want to send a relevant Knowledge Article to a customer, So that they can quickly find answers and resolve their issue. STEPS TO SEND A KNOWLEDGE ARTICLE TO A CUSTOMER IN DYNAMICS 365 CUSTOMER SERVICE Sharing a Knowledge Article with a customer helps provide quick resolutions and improve case efficiency. This guide outlines the steps to find, attach, and send a Knowledge Article in Microsoft Dynamics 365 Customer Service. --------------------------------------------------------------------------------
- 1. WHEN TO SEND A KNOWLEDGE ARTICLE * The article contains troubleshooting steps relevant to the case. * The customer has a frequently asked question. * The issue can be resolved using self-help instructions. * The agent wants to provide additional reference material. --------------------------------------------------------------------------------
- 2. STEPS TO SEND A KNOWLEDGE ARTICLE IN DYNAMICS 365 CUSTOMER SERVICE STEP 1: OPEN THE CASE RECORD 1. Navigate to Service > Cases in Dynamics 365. 2. Select the case where you want to send an article. 3. Open the case details page. STEP 2: SEARCH FOR A KNOWLEDGE ARTICLE 1. In the Case Form, locate the Knowledge Search pane (usually on the right side). 2. Type relevant keywords related to the issue. 3. Select the most appropriate Knowledge Article. 4. Click Associate to link the article to the case. STEP 3: SEND THE KNOWLEDGE ARTICLE TO THE CUSTOMER OPTION 1: SEND VIA EMAIL 1. Click Email a link or Attach to Email (based on your setup). 2. A new email window will open with the article attached or linked. 3. Personalize the email with: * Case Number * Customer Greeting * Brief Explanation of the Article 4. Click Send. OPTION 2: SEND VIA CHAT (OMNICHANNEL FOR CUSTOMER SERVICE) 1. If the customer is engaged in a live chat, select the article. 2. Click Send as a Chat Message. 3. The article link will be sent instantly in the chat. OPTION 3: COPY & SHARE THE PUBLIC URL 1. Open the Knowledge Article. 2. Copy the public URL (if available). 3. Paste it into an email, chat, or case notes for the customer. --------------------------------------------------------------------------------
- 3. TRACKING AND MANAGING SENT ARTICLES * Check Email Activity – Ensure the article was sent successfully. * Monitor Customer Engagement – If the customer hasn’t responded, follow up. * Log Article Usage – Track how often a Knowledge Article is used.

### Send a knowledge article to a customer  in Dynamics 365 Supply Chain Management (20.40.050.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

Agents can share relevant knowledge articles with customers to assist in case resolution. Dynamics 365 finance and operations apps supports integrated knowledge base access and automated article sharing via email or portal.

#### Work with cases (Send a knowledge article to a customer  in Dynamics 365 Supply Chain Management) (20.40.050.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

On the Cases page, perform the work that backs "Send a knowledge article to a customer  in Dynamics 365 Supply Chain Management".

Test cases:

- `20.40.050.200.100.200` View a Cases record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Send a knowledge article to a customer from a CAPA case in Dynamics 365 Supply Chain Management (20.40.050.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

#### Work with CAPA cases (Send a knowledge article to a customer from a CAPA case in Dynamics 365 Supply Chain Management) (20.40.050.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

On the Cases page, perform the work that backs "Send a knowledge article to a customer from a CAPA case in Dynamics 365 Supply Chain Management".

Test cases:

- `20.40.050.300.100.200` View a Cases record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

## Collaborate on service requests (20.40.060.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Customer Service
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Functional area: Business process catalog > Contact to resolution
- References: https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/case-to-resolution-introduction

Service representatives bring relevant colleagues or specialists into the resolution of a request. Collaboration shares the issue context and clarifies who is contributing advice or taking responsibility for work. It can support a complex investigation without transferring the customer unnecessarily. The outcome is coordinated expertise applied to the request with clear accountability.

### Consult an expert without transferring the customer in Dynamics 365 Contact Center (20.40.060.010)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

In Dynamics 365 Contact Center, a representative seeks an expert's help while retaining the customer interaction. Advice and any agreed next action are related to the request without transferring ownership merely because another person was consulted. The outcome is coordinated expertise applied to the request with clear accountability.

#### Review swarms on a record in Dynamics 365 Contact Center (20.40.060.010.020)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A service representative reviews associated swarms when an issue needs input from colleagues without losing sight of the customer's service record. In Dynamics 365 Contact Center, the multisession Record experience includes Associated swarms on the Details tab. Swarm information includes Status, Name, Owner, and the related service record. The reviewer considers what specialist help is needed and which existing collaboration relates to the issue. Reviewing an associated swarm is different from creating one or transferring the customer. The service record owner remains an important point of continuity while colleagues contribute. An unclear swarm owner or unrelated record association should be resolved before the collaboration is relied on for follow-up. The review helps the representative find the right collaboration context and return useful conclusions to the case work. Questions to ask include what makes an issue need specialist collaboration, who closes the collaboration after advice is given, and where the specialist's reasoning is retained for later service work. Listen for indicators such as parallel chats outside the case history, swarms with no accountable owner, and advice that never reaches the person continuing resolution.

Test cases:

- `20.40.060.010.020.010` View the associated swarms on a record in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. A record with a swarm is required.

### Swarm on case with team in Dynamics 365 Customer Service (20.40.060.100)

- Work item type: Scenario
- Type: Transactional
- Status: 30 - Updated
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service

In Dynamics 365 Customer Service, service staff bring relevant colleagues together to address a case collaboratively. Participants share context and coordinate contributions while maintaining clear responsibility for progressing the issue. The outcome is coordinated expertise applied to the request with clear accountability.

## Track additional information against a case (20.40.070.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Functional area: Business process catalog > Contact to resolution

As a Customer Service Representative (CSR),

I want to attach documents, add notes, and create relationships between cases and other records, So that I can maintain a complete and organized case history for better resolution tracking.

STEPS TO TRACK ADDITIONAL INFORMATION AGAINST A CASE IN D365 CUSTOMER SERVICE

To ensure comprehensive case management, agents often need to attach documents, add notes, update the timeline, and create relationships between cases or other records in Microsoft Dynamics 365 Customer Service (D365 CE). This guide outlines the steps to track and manage additional case-related information efficiently.

--------------------------------------------------------------------------------

- 1. ACCESSING THE CASE IN CUSTOMER SERVICE WORKSPACE

STEP 1: OPEN THE CASE IN CUSTOMER SERVICE WORKSPACE

- 1. Navigate to Customer Service Workspace in D365.
- 2. Click on Cases from the left-hand navigation panel.
- 3. Use the search bar or filters to find the case you need.
- 4. Click on the case to open the record.

--------------------------------------------------------------------------------

- 2. ATTACHING DOCUMENTS TO A CASE

STEP 1: UPLOAD A FILE TO THE CASE TIMELINE

- 1. In the Timeline section, click + Add Note.
- 2. Type a brief description of the document.
- 3. Click Attach File, select the file from your system, and click Upload.
- 4. Click Save to link the document to the case.

STEP 2: UPLOAD TO SHAREPOINT (IF ENABLED)

- 1. Scroll to the Documents section in the case form.
- 2. Click Upload and select the file.
- 3. The document is now stored in the linked SharePoint folder.

--------------------------------------------------------------------------------

- 3. UPDATING THE TIMELINE ON A CASE

STEP 1: ADD A NOTE TO THE TIMELINE

- 1. In the Case Record, navigate to the Timeline section.
- 2. Click + Add Note.
- 3. Enter relevant case details, updates, or progress tracking.
- 4. (Optional) Use the "@" symbol to mention a colleague for collaboration.
- 5. Click Save – the note will now be visible in the Case Timeline.

STEP 2: LOG AN ACTIVITY (EMAIL, PHONE CALL, TASK, ETC.)

- 1. In the Timeline, click + Add Activity.
- 2. Choose the appropriate activity type (e.g., Phone Call, Email, Task).
- 3. Enter the necessary details:
- For Phone Calls: Log the conversation details.
- For Emails: Compose and send an email directly from the case.
- For Tasks: Assign follow-ups to agents.
- 4. Click Save – the activity is now recorded in the Case Timeline.

--------------------------------------------------------------------------------

- 4. CREATING RELATIONSHIPS TO OTHER RECORDS OR CASES

STEP 1: LINK A CASE TO ANOTHER CASE (PARENT/CHILD RELATIONSHIP)

- 1. Open the Case Record that will be the "Child" case.
- 2. Scroll to the Related Cases section.
- 3. Click + New Case Relationship.
- 4. Select the Parent Case from existing records.
- 5. Click Save & Close.

Use Case: When a case is related to a larger issue, linking it as a Child Case allows tracking under one Parent Case.

STEP 2: LINK A CASE TO OTHER RECORDS (CONTACTS, ACCOUNTS, WORK ORDERS, ETC.)

- 1. Open the Case Record.
- 2. Navigate to the Related Records section.
- 3. Select the type of record you want to link (e.g., Contacts, Accounts, Work Orders, Opportunities).
- 4. Click + Add Existing Record or + New Record if it doesn’t exist.
- 5. Click Save to establish the relationship.

Use Case: If a case is related to a specific customer account, asset, or work order, linking ensures better traceability.

- 5. BEST PRACTICES

- Use SharePoint Integration for secure and centralized document storage.
- Keep Notes Organized by adding timestamps and tagging relevant agents.
- Log All Interactions to maintain a full history of customer communications.
- Automate Case Documentation – Use Power Automate to generate reports when a case is updated.

### Attach documents to a case in Dynamics 365 Customer Service (20.40.070.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service

As a Customer Service Representative (CSR), I want to attach documents, add notes, and create relationships between cases and other records, So that I can maintain a complete and organized case history for better resolution tracking. STEPS TO TRACK ADDITIONAL INFORMATION AGAINST A CASE IN DYNAMICS 365 CUSTOMER SERVICE To ensure comprehensive case management, agents often need to attach documents, add notes, update the timeline, and create relationships between cases or other records in Microsoft Dynamics 365 Customer Service (Dynamics 365 CE). This guide outlines the steps to track and manage additional case-related information efficiently. --------------------------------------------------------------------------------
- 1. ACCESSING THE CASE IN CUSTOMER SERVICE WORKSPACE STEP 1: OPEN THE CASE IN CUSTOMER SERVICE WORKSPACE 1. Navigate to Customer Service Workspace in Dynamics
- 365. 2. Click on Cases from the left-hand navigation panel. 3. Use the search bar or filters to find the case you need. 4. Click on the case to open the record. --------------------------------------------------------------------------------
- 2. ATTACHING DOCUMENTS TO A CASE STEP 1: UPLOAD A FILE TO THE CASE TIMELINE 1. In the Timeline section, click + Add Note. 2. Type a brief description of the document. 3. Click Attach File, select the file from your system, and click Upload. 4. Click Save to link the document to the case. STEP 2: UPLOAD TO SHAREPOINT (IF ENABLED) 1. Scroll to the Documents section in the case form. 2. Click Upload and select the file. 3. The document is now stored in the linked SharePoint folder. --------------------------------------------------------------------------------
- 3. UPDATING THE TIMELINE ON A CASE STEP 1: ADD A NOTE TO THE TIMELINE 1. In the Case Record, navigate to the Timeline section. 2. Click + Add Note. 3. Enter relevant case details, updates, or progress tracking. 4. (Optional) Use the "@" symbol to mention a colleague for collaboration. 5. Click Save – the note will now be visible in the Case Timeline. STEP 2: LOG AN ACTIVITY (EMAIL, PHONE CALL, TASK, ETC.) 1. In the Timeline, click + Add Activity. 2. Choose the appropriate activity type (e.g., Phone Call, Email, Task). 3. Enter the necessary details: * For Phone Calls: Log the conversation details. * For Emails: Compose and send an email directly from the case. * For Tasks: Assign follow-ups to agents. 4. Click Save – the activity is now recorded in the Case Timeline. --------------------------------------------------------------------------------
- 4. CREATING RELATIONSHIPS TO OTHER RECORDS OR CASES STEP 1: LINK A CASE TO ANOTHER CASE (PARENT/CHILD RELATIONSHIP) 1. Open the Case Record that will be the "Child" case. 2. Scroll to the Related Cases section. 3. Click + New Case Relationship. 4. Select the Parent Case from existing records. 5. Click Save & Close. Use Case: When a case is related to a larger issue, linking it as a Child Case allows tracking under one Parent Case. STEP 2: LINK A CASE TO OTHER RECORDS (CONTACTS, ACCOUNTS, WORK ORDERS, ETC.) 1. Open the Case Record. 2. Navigate to the Related Records section. 3. Select the type of record you want to link (e.g., Contacts, Accounts, Work Orders, Opportunities). 4. Click + Add Existing Record or + New Record if it doesn’t exist. 5. Click Save to establish the relationship. Use Case: If a case is related to a specific customer account, asset, or work order, linking ensures better traceability. 5. BEST PRACTICES * Use SharePoint Integration for secure and centralized document storage. * Keep Notes Organized by adding timestamps and tagging relevant agents. * Log All Interactions to maintain a full history of customer communications. * Automate Case Documentation – Use Power Automate to generate reports when a case is updated.

### Attach documents to a case  in Dynamics 365 Supply Chain Management (20.40.070.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

This scenario enables users to upload and associate relevant documents—such as invoices, contracts, product specifications, images, or supporting evidence—directly to a case record within Dynamics 365 Supply Chain Management. The attached documents become part of the case’s audit trail, facilitating collaboration, compliance, and efficient resolution by ensuring all necessary information is accessible to authorized users. Document management features include version control, security permissions, and integration with the broader Dynamics 365 document handling framework.

#### Work with cases (Attach documents to a case  in Dynamics 365 Supply Chain Management) (20.40.070.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

On the Cases page, perform the work that backs "Attach documents to a case  in Dynamics 365 Supply Chain Management".

Test cases:

- `20.40.070.200.100.200` View a Cases record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Attach documents to a CAPA case in Dynamics 365 Supply Chain Management (20.40.070.250)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

#### Work with CAPA cases (Attach documents to a CAPA case in Dynamics 365 Supply Chain Management) (20.40.070.250.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

On the Cases page, perform the work that backs "Attach documents to a CAPA case in Dynamics 365 Supply Chain Management".

Test cases:

- `20.40.070.250.100.200` View a Cases record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Add notes to a case in Dynamics 365 Supply Chain Management (20.40.070.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

his scenario allows users to add freeform notes or comments to a case record in Dynamics 365 Supply Chain Management. Notes can capture contextual information, status updates, internal communications, or instructions related to the case. Notes are timestamped and attributed to the user, providing a chronological history of case activity and facilitating collaboration among team members. Notes are searchable and can be used to support decision-making and compliance requirements.

#### Work with cases (Add notes to a case in Dynamics 365 Supply Chain Management) (20.40.070.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

On the Cases page, perform the work that backs "Add notes to a case in Dynamics 365 Supply Chain Management".

Test cases:

- `20.40.070.300.100.200` View a Cases record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Add notes a CAPA case in Dynamics 365 Supply Chain Management (20.40.070.350)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

#### Work with CAPA cases (Add notes a CAPA case in Dynamics 365 Supply Chain Management) (20.40.070.350.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

On the Cases page, perform the work that backs "Add notes a CAPA case in Dynamics 365 Supply Chain Management".

Test cases:

- `20.40.070.350.100.200` View a Cases record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Create relationships to other records in Dynamics 365 Customer Service (20.40.070.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service

### Create relationships to other records in Dynamics 365 Supply Chain Management (20.40.070.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

This scenario enables users to link a case to other records within Dynamics 365, such as customers, vendors, sales orders, purchase orders, assets, or other cases. Establishing relationships provides context, traceability, and enables users to view related transactions or entities directly from the case record. This supports end-to-end process visibility, facilitates root cause analysis, and enhances reporting and workflow automation by connecting cases to relevant business data.

#### Work with cases (Create relationships to other records in Dynamics 365 Supply Chain Management) (20.40.070.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

On the Cases page, perform the work that backs "Create relationships to other records in Dynamics 365 Supply Chain Management".

Test cases:

- `20.40.070.500.100.200` View a Cases record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Create relationships from CAPA case to other records in Dynamics 365 Supply Chain Management (20.40.070.550)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

#### Work with CAPA cases (Create relationships from CAPA case to other records in Dynamics 365 Supply Chain Management) (20.40.070.550.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

On the Cases page, perform the work that backs "Create relationships from CAPA case to other records in Dynamics 365 Supply Chain Management".

Test cases:

- `20.40.070.550.100.200` View a Cases record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Update the timeline on a case in Dynamics 365 Customer Service (20.40.070.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service

### Update the timeline on a CAPA case and activities in Dynamics 365 Supply Chain Management (20.40.070.650)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

#### Work with CAPA cases (Update the timeline on a CAPA case and activities in Dynamics 365 Supply Chain Management) (20.40.070.650.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

On the Cases page, perform the work that backs "Update the timeline on a CAPA case and activities in Dynamics 365 Supply Chain Management".

Test cases:

- `20.40.070.650.100.200` View a Cases record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

## Use similar cases to find a solution (20.40.080.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Functional area: Business process catalog > Contact to resolution

Agents can search for and reference similar cases to inform resolution strategies. Dynamics 365 finance and operations apps supports case similarity search and solution reuse.

### Use similar cases to find a solution in Dynamics 365 Customer Service (20.40.080.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service

### Use similar CAPA cases to find a solution in Dynamics 365 Supply Chain Management (20.40.080.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

#### Work with CAPA cases (Use similar CAPA cases to find a solution in Dynamics 365 Supply Chain Management) (20.40.080.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

On the Cases page, perform the work that backs "Use similar CAPA cases to find a solution in Dynamics 365 Supply Chain Management".

Test cases:

- `20.40.080.200.100.200` View a Cases record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

## Investigate service issues (20.40.090.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Copilot Cowork; Customer Service
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Functional area: Business process catalog > Contact to resolution
- References: https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/case-to-resolution-introduction

Service staff investigate a reported issue using the request context, relevant knowledge and comparable prior cases. They assess whether an available explanation or solution fits the current circumstances. Advice is distinguished from a confirmed outcome, and uncertainty can require further information or specialist input. The outcome is an informed resolution approach rather than reuse of a similar case without review.

### Send a knowledge article to a customer in Dynamics 365 Customer Service (20.40.090.010)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Customer Service; Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/use/customer-service-hub-user-guide-convert-case-to-knowledge-article
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/email-articles

In Dynamics 365 Customer Service, a representative selects knowledge relevant to the customer's issue and shares suitable guidance. Sending an article is distinguished from confirmation that the customer has successfully resolved the problem. The outcome is an informed resolution approach rather than reuse of a similar case without review.

### Send a knowledge article to a customer  in Dynamics 365 Supply Chain Management (20.40.090.020)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management; Business Central; Field Service; Finance
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

In Dynamics 365 Supply Chain Management, a representative selects knowledge relevant to the customer's issue and shares suitable guidance. Sending an article is distinguished from confirmation that the customer has successfully resolved the problem. The outcome is an informed resolution approach rather than reuse of a similar case without review.

#### Work with cases (Send a knowledge article to a customer  in Dynamics 365 Supply Chain Management) (20.40.090.020.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

A case handler selects guidance for a customer when a service case can progress through a clear explanation or self-help information. In Dynamics 365 Supply Chain Management, the case is reviewed in Common, Cases, All cases. The handler relates the proposed article to the customer's actual issue before arranging to share it. The business decision is which guidance is appropriate and understandable for the intended recipient. Information that is obsolete or inconsistent with the case circumstances should be referred to the knowledge owner. Sharing an article does not by itself establish that the customer has resolved the concern. The case owner needs to know what further response or action is expected after the guidance is provided. The outcome is a controlled handoff of relevant information with continuing case responsibility made clear. Questions to ask include how handlers judge that guidance fits the customer's situation, who approves externally shared content, and how unanswered questions return to the case owner. Listen for indicators such as customers receiving conflicting instructions, articles shared without an explanation, and cases closed merely because a document was sent.

Test cases:

- `20.40.090.020.010.010` View a Cases record — An existing record on the All cases page is required.

### Send a knowledge article to a customer from a CAPA case in Dynamics 365 Supply Chain Management (20.40.090.030)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management; Business Central; Field Service; Finance
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

In Dynamics 365 Supply Chain Management, a quality worker shares knowledge relevant to a CAPA-related customer concern. Guidance is assessed for suitability without implying that communication alone completes corrective or preventive work. The outcome is an informed resolution approach rather than reuse of a similar case without review.

#### Work with CAPA cases (Send a knowledge article to a customer from a CAPA case in Dynamics 365 Supply Chain Management) (20.40.090.030.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

A quality case handler prepares customer guidance when a corrective and preventive action case needs an explanation or approved instructions to support progress. In Dynamics 365 Supply Chain Management, the case is reviewed in Common, Cases, All cases. The handler considers how the proposed article relates to the quality concern and the customer's role in addressing it. Advice intended for a customer should be distinguished from internal investigation material. The quality owner needs confidence that the guidance remains consistent with the case findings. Unapproved or outdated content should be referred for review instead of being presented as the agreed corrective response. Sending guidance is separate from accepting the customer's actions or closing the CAPA case. The handoff should make clear what the customer is expected to do and how the case owner will assess the response. Questions to ask include which quality instructions can be shared externally, who resolves conflicting guidance during an investigation, and what customer feedback is needed before the case progresses. Listen for indicators such as internal investigation notes sent as instructions, superseded quality advice, and customer actions that are never reviewed against the case.

Test cases:

- `20.40.090.030.010.010` View a Cases record — An existing record on the All cases page is required.

### Use similar cases to find a solution in Dynamics 365 Customer Service (20.40.090.040)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Customer Service; Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/suggest-similar-cases-for-a-case

In Dynamics 365 Customer Service, a representative considers similar cases as input to investigating the current issue. Similarity helps identify possible approaches but does not establish that the same cause or remedy applies. The outcome is an informed resolution approach rather than reuse of a similar case without review.

### Use similar CAPA cases to find a solution in Dynamics 365 Supply Chain Management (20.40.090.050)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management; Business Central; Field Service; Finance
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

In Dynamics 365 Supply Chain Management, a quality worker examines comparable CAPA cases for useful investigation context. Prior findings are evaluated against the current quality issue rather than copied as an established root cause. The outcome is an informed resolution approach rather than reuse of a similar case without review.

#### Work with CAPA cases (Use similar CAPA cases to find a solution in Dynamics 365 Supply Chain Management) (20.40.090.050.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

A quality investigator reviews similar corrective and preventive action cases when earlier experience may help address the current concern. In Dynamics 365 Supply Chain Management, the case is reviewed in Common, Cases, All cases. The investigator compares the underlying circumstances rather than assuming that a similar title means the same cause. Prior investigation findings and the work undertaken can inform the current resolution discussion where they are relevant. The reviewer needs to distinguish a useful precedent from a repeated problem whose earlier action was ineffective. Differences in circumstances should be made clear before an earlier solution is reused. An unclear conclusion or incomplete history should be referred to the owner of the previous investigation. The outcome supports a reasoned recommendation for the current case without treating precedent as automatic approval. Questions to ask include what makes an earlier concern genuinely comparable, how teams judge that its corrective action worked, and who approves reusing a solution under different circumstances. Listen for indicators such as recurring issues despite completed actions, copied conclusions without investigation, and earlier cases whose outcome cannot be explained.

Test cases:

- `20.40.090.050.010.010` View a Cases record — An existing record on the All cases page is required.

### Look up solutions in the Dynamics 365 Customer Service knowledge base (20.40.090.100)

- Work item type: Scenario
- Type: Transactional
- Status: 30 - Updated
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/use/link-articles
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/oc-view-ai-suggested-cases-articles

In Dynamics 365 Customer Service knowledge base, a representative searches available knowledge for guidance relevant to a case. Candidate solutions are considered in the circumstances of the request before they are used as advice. The outcome is an informed resolution approach rather than reuse of a similar case without review.

### Look up solutions in Dynamics 365 Supply Chain Management knowledge base (20.40.090.200)

- Work item type: Scenario
- Type: Transactional
- Status: 30 - Updated
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Contact center > Customer service

In Dynamics 365 Supply Chain Management knowledge base, a representative searches available knowledge for guidance relevant to a case. Candidate solutions are considered in the circumstances of the request before they are used as advice. The outcome is an informed resolution approach rather than reuse of a similar case without review.

### Look up solutions for CAPA cases in Dynamics 365 Supply Chain Management knowledge base (20.40.090.300)

- Work item type: Scenario
- Type: Transactional
- Status: 30 - Updated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

In Dynamics 365 Supply Chain Management knowledge base, a quality worker searches knowledge for guidance relevant to a CAPA case. The material informs investigation while remaining distinct from findings or approved actions for the current case. The outcome is an informed resolution approach rather than reuse of a similar case without review.

#### Work with CAPA cases (Look up solutions for CAPA cases in Dynamics 365 Supply Chain Management knowledge base) (20.40.090.300.100)

- Work item type: System process
- Type: Transactional
- Status: 30 - Updated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents
https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/capa-set-up-case-components

A quality investigator looks for documented solutions when a corrective and preventive action case needs guidance beyond the current investigation. In Dynamics 365 Supply Chain Management, the case is reviewed in Common, Cases, All cases. The investigator starts from the actual quality concern and the decision that needs support. A proposed solution should be assessed for relevance to the current circumstances before it shapes the response. Approved guidance and informal workarounds need to remain distinguishable. Conflicting or outdated material should be referred to the quality or knowledge owner. Looking up guidance does not establish that the solution has been applied or that the underlying concern is resolved. The outcome is a reasoned input to the case plan and a clear escalation when suitable guidance cannot be found. Questions to ask include where investigators find trusted solutions, how they judge that advice applies to the present concern, and who addresses gaps or contradictions in documented guidance. Listen for indicators such as repeated use of unofficial instructions, different teams relying on incompatible solutions, and investigations delayed because nobody owns missing knowledge.

Test cases:

- `20.40.090.300.100.200` View a Cases record — An existing record on the All cases page is required.

### Draft a knowledge-cited customer reply with Service for Cowork (20.40.090.400)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins

Representatives use Copilot Cowork with the Service for Cowork plugin to find the guidance that applies to a case, adapt it to the customer's situation, and draft a reply that cites the knowledge articles it draws on. The representative reviews the draft before it is sent, so responses stay accurate and traceable.

### Find answers and draft replies using Copilot in Dynamics 365 Customer Service (20.40.090.500)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/dynamics365/contact-center/use/overview-ai-agents-copilot-features

Representatives use Copilot in Dynamics 365 Customer Service to get answers to their questions from knowledge articles, summarize cases and conversations, draft email responses, and generate resolution notes. Copilot reduces research and writing time so that representatives resolve cases faster and more consistently.

### Diagnose the root cause of a case with Copilot Cowork (20.40.090.600)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/

Representatives use Copilot Cowork to reason across case history, similar cases, and knowledge articles to identify the likely root cause of a customer issue and the facts that support it. The representative reviews the findings before choosing a resolution, which helps prevent repeat issues.

## Resolve service requests (20.40.100.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Customer Service
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Functional area: Business process catalog > Contact to resolution
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/add-enhanced-case-management
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/modify-case-resolution-dialog
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/reopen-resolved-case
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/set-up-case-resolution-agent
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/update-resolved-canceled-cases
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/customer-service-hub-user-guide-resolve-cancel-reassign-a-case
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/use-case-resolution-agent
https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/case-to-resolution-areas
https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/case-to-resolution-introduction
https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/case-to-resolution-overview

Service staff determine and record the appropriate outcome of a request. They distinguish successful resolution from cancellation, incomplete work and the need to reopen an issue. The outcome includes an understandable explanation and any necessary communication or continuing responsibility. Closing a record is not by itself proof that the underlying customer or quality concern has been resolved.

### Send case close notifications in Dynamics 365 Supply Chain Management (20.40.100.010)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management; Business Central; Field Service; Finance
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

In Dynamics 365 Supply Chain Management, case workers communicate that a case has been closed to the relevant recipient. The message explains the recorded outcome without turning a closure notification into proof of customer agreement. Closing a record is not by itself proof that the underlying customer or quality concern has been resolved.

#### Work with cases (Send case close notifications in Dynamics 365 Supply Chain Management) (20.40.100.010.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

A case handler prepares a closure notification when a service case is ready to be communicated as complete. In Dynamics 365 Supply Chain Management, the case is reviewed in Common, Cases, All cases. The handler reviews the outcome and the customer's remaining expectations before preparing the communication. The message should distinguish the work completed from any separate follow-up that another team still owns. The intended recipient and appropriate level of detail matter as much as the case status. An unresolved commitment should be clarified rather than hidden behind a completion message. Preparing or sending a notification is separate from determining that the customer's concern has been resolved. The outcome supports a transparent handoff back to the customer and a clear route for responding if further work is needed. Questions to ask include how teams agree that closure can be communicated, who handles a customer's disagreement with the outcome, and how undelivered notices are followed up. Listen for indicators such as customers surprised that a case is closed, generic messages that omit the result, and open commitments with no owner after notification.

Test cases:

- `20.40.100.010.010.010` View a Cases record — An existing record on the All cases page is required.

### Reopen a case in Dynamics 365 Customer Service (20.40.100.020)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Customer Service; Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/reopen-resolved-case

In Dynamics 365 Customer Service, a case worker reopens a case when further handling is needed. The reason and continuing work are made understandable so that the earlier closure is not mistaken for the current state of the request. Closing a record is not by itself proof that the underlying customer or quality concern has been resolved.

### Reopen a case in Dynamics 365 Supply Chain Management (20.40.100.030)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management; Business Central; Field Service; Finance
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

In Dynamics 365 Supply Chain Management, a case worker reopens a case when further handling is needed. The reason and continuing work are made understandable so that the earlier closure is not mistaken for the current state of the request. Closing a record is not by itself proof that the underlying customer or quality concern has been resolved.

#### Work with cases (Reopen a case in Dynamics 365 Supply Chain Management) (20.40.100.030.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

A case owner reviews a closed service case when further work is needed on the same concern. In Dynamics 365 Supply Chain Management, the case is reviewed in Common, Cases, All cases. The owner compares the returning issue with the earlier case outcome before deciding how to continue. A genuine continuation should be distinguished from a new request that needs separate handling. The business decision includes who takes responsibility for renewed investigation. Earlier closure information should remain understandable so the team can explain why more work was required. A disputed outcome or uncertain ownership needs review rather than simply being hidden by another case. The intended handoff is renewed case work with the earlier history and current responsibility clear. Questions to ask include what events justify reversing closure, who approves that decision, and how repeat work is distinguished from new demand in management reporting. Listen for indicators such as new cases used to avoid revisiting earlier outcomes, reopening without an owner, and service reports that omit repeat concerns.

Test cases:

- `20.40.100.030.010.010` View a Cases record — An existing record on the All cases page is required.

### Reopen a CAPA case in Dynamics 365 Supply Chain Management (20.40.100.040)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management; Business Central; Field Service; Finance
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

In Dynamics 365 Supply Chain Management, a quality worker reopens a CAPA case that requires further attention. Continuing investigation or action is distinguished from the quality outcome previously recorded. Closing a record is not by itself proof that the underlying customer or quality concern has been resolved.

#### Work with CAPA cases (Reopen a CAPA case in Dynamics 365 Supply Chain Management) (20.40.100.040.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

A quality case owner revisits a closed corrective and preventive action case when new information or a recurring concern calls the earlier conclusion into question. In Dynamics 365 Supply Chain Management, the case is reviewed in Common, Cases, All cases. The owner considers what has changed since closure and how it relates to the original investigation. Renewed investigation should be distinguished from a separate quality issue. The decision needs an accountable owner and a clear explanation of why the earlier outcome is no longer sufficient. Where the organization uses electronic sign-off, the applicable approval expectations should be considered before renewed work proceeds. A returning concern should not erase the earlier evidence of closure or the reason for reopening. The handoff is renewed corrective work with traceable responsibility and an understandable quality history. Questions to ask include what evidence challenges the earlier corrective outcome, who authorizes reopening under the relevant sign-off policy, and how recurrence is measured across quality reviews. Listen for indicators such as repeated failures after signed closure, reopening decisions made outside quality governance, and corrective actions whose effectiveness was never checked.

Test cases:

- `20.40.100.040.010.010` View a Cases record — An existing record on the All cases page is required.

### Assess and sequence a compound customer request in Dynamics 365 Contact Center (20.40.100.050)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

In Dynamics 365 Contact Center, service staff identify the separate needs within a compound customer request and decide how to sequence them. The plan considers dependencies and responsibility rather than assuming one answer completes every part. Closing a record is not by itself proof that the underlying customer or quality concern has been resolved.

### Complete customer requests through automation and connected systems in Dynamics 365 Contact Center (20.40.100.060)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

In Dynamics 365 Contact Center, a defined automation path coordinates permitted request actions with connected systems. Service staff distinguish a requested or initiated action from a confirmed downstream result and retain responsibility for exceptions. Closing a record is not by itself proof that the underlying customer or quality concern has been resolved.

#### Record an appointment for a customer request on the Appointment form (20.40.100.060.010)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A service representative records an appointment when a customer request results in an agreed time for further service. In Dynamics 365 Contact Center, the Appointment form provides the customer engagement record. Required and Optional attendees, Subject, Location, and Regarding describe who is involved and why. Start Time, End Time, All Day Event, and Duration describe the timing in Scheduling Information. The representative relates the appointment to the customer request so later users can understand the commitment. Calendar ownership and availability need consideration before an automated or human process relies on the booking. An appointment with a missing customer association or uncertain timing needs clarification. Recording the appointment is separate from authorizing an AI agent to complete booking changes or confirming capacity in another calendar. Questions to ask include which appointment changes can be completed without a representative, who owns the authoritative calendar, and how conflicting bookings are reconciled. Listen for indicators such as double bookings, appointments detached from the customer request, and automation recording success before a calendar owner has accepted the commitment.

Test cases:

- `20.40.100.060.010.010` View an appointment's attendees, time and subject in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing appointment is required.
- `20.40.100.060.010.020` Create an appointment for a customer request in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. Separate write approval and a disposable fixture are required.

#### Review the record and issue linked to a digital conversation in Dynamics 365 Contact Center (20.40.100.060.030)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A digital-channel lead reviews the issue associated with a conversation before an unresolved customer request moves to human support. In Dynamics 365 Contact Center, the Active Conversation form includes an Issue snapshot linked to the service record. The Record form provides Record Title, Customer, Origin, Priority, and Status. Copilot Summary and Conversation Tabs provide additional context for understanding the discussion. The reviewer relates the issue to the request and identifies what the receiving representative still needs to know. A record link should not be treated as proof that an automated request was completed successfully. Missing or duplicate issues should be referred to the service owner before the handoff is considered clear. The outcome supports a more useful escalation with the existing issue and attempted work understandable to the receiving team. Questions to ask include how completed automated actions are distinguished from failed attempts, who creates or corrects the related issue, and where the next representative finds the remaining customer commitment. Listen for indicators such as conversations with no linked issue, duplicate records after escalation, and summaries that cannot explain what was already attempted.

Test cases:

- `20.40.100.060.030.010` View the record linked to a conversation in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing conversation on the channel is required.

### Capture resolution description in Dynamics 365 Customer Service (20.40.100.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service

### Capture resolution descriptions and codes for CAPA cases in Dynamics 365 Supply Chain Management (20.40.100.150)

- Work item type: Scenario
- Type: Transactional
- Status: 30 - Updated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Setup > Cases > CAPA > Resolutions
- Menu item: QMSCAPAResolution
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/capa-set-up-case-components

In Dynamics 365 Supply Chain Management, quality staff record an understandable resolution description and suitable code for a CAPA case. The outcome classification reflects the established case result rather than creating a finding by itself. Closing a record is not by itself proof that the underlying customer or quality concern has been resolved.

#### Set up CAPA resolutions (Capture resolution descriptions and codes for CAPA cases in Dynamics 365 Supply Chain Management) (20.40.100.150.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Setup > Cases > CAPA > Resolutions
- Menu item: QMSCAPAResolution
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/capa-set-up-case-components

On the CAPA resolution types page, perform the work that backs "Capture resolution descriptions and codes for CAPA cases in Dynamics 365 Supply Chain Management".

Test cases:

- `20.40.100.150.100.200` View a CAPA resolution types record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Close a case as canceled in Dynamics 365 Customer Service (20.40.100.200)

- Work item type: Scenario
- Type: Transactional
- Status: 30 - Updated
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/update-resolved-canceled-cases

In Dynamics 365 Customer Service, a case worker ends a case that will not continue to an ordinary resolution. The cancellation reason and any remaining responsibility are distinguished from a claim that the original concern was resolved. Closing a record is not by itself proof that the underlying customer or quality concern has been resolved.

### Close a CAPA case as canceled in Dynamics 365 Supply Chain Management (20.40.100.250)

- Work item type: Scenario
- Type: Transactional
- Status: 30 - Updated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

In Dynamics 365 Supply Chain Management, a quality worker cancels a CAPA case when it should no longer proceed in its current form. The reason is retained without implying successful corrective action or verified effectiveness. Closing a record is not by itself proof that the underlying customer or quality concern has been resolved.

#### Work with CAPA cases (Close a CAPA case as canceled in Dynamics 365 Supply Chain Management) (20.40.100.250.100)

- Work item type: System process
- Type: Transactional
- Status: 30 - Updated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

A quality case owner considers cancellation when a corrective and preventive action case should no longer proceed as an active investigation. In Dynamics 365 Supply Chain Management, the case is reviewed in Common, Cases, All cases. The owner needs to distinguish cancellation from a resolved quality concern. The reason for stopping work should remain understandable to anyone reviewing the case later. Outstanding actions and affected parties need consideration before responsibility is brought to an end. Where electronic sign-off applies under the organization's policy, the appropriate review needs to be understood. Cancellation should not imply that the original concern was corrected or that preventive work proved effective. The intended handoff is a clear record of why work stopped and who owns any remaining obligations. Questions to ask include what makes cancellation appropriate instead of resolution, who authorizes it under the applicable sign-off policy, and how unfinished actions are reassigned or withdrawn. Listen for indicators such as cancelled cases reported as successful corrections, unresolved actions with no owner, and quality reviewers unable to explain why an investigation ended.

Test cases:

- `20.40.100.250.100.200` View a Cases record — An existing record on the All cases page is required.

### Close a case as resolved in Dynamics 365 Customer Service (20.40.100.300)

- Work item type: Scenario
- Type: Transactional
- Status: 30 - Updated
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/add-enhanced-case-management
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/modify-case-resolution-dialog
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/reopen-resolved-case
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/set-up-case-closure
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/set-up-case-resolution-agent
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/update-resolved-canceled-cases
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/customer-service-hub-user-guide-resolve-cancel-reassign-a-case
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/use-case-resolution-agent
https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/case-to-resolution-areas
https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/case-to-resolution-introduction

In Dynamics 365 Customer Service, a case worker records that the request has reached the resolution appropriate to its circumstances. The explanation and continuing commitments are retained rather than treating a closed status as the whole outcome. Closing a record is not by itself proof that the underlying customer or quality concern has been resolved.

#### Capture resolution description in Dynamics 365 Customer Service (20.40.100.300.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/use/use-case-resolution-agent

A service representative captures the resolution description when preparing to close a customer case as resolved. In Dynamics 365 Customer Service, the description should make the outcome understandable to another person reviewing the case. The representative relates the explanation to the customer's original concern. Useful business content includes what was addressed and any remaining commitment that another owner must carry forward. The wording should distinguish a confirmed outcome from advice that still needs customer action. An unclear or disputed result needs review before the case is treated as fully resolved. Capturing the description is part of the resolution work rather than a substitute for deciding that closure is appropriate. The outcome supports later repeat-contact handling, quality review, and continuity when another representative reads the history. Questions to ask include what a colleague must learn from the resolution without replaying the whole case, who reviews disputed outcomes, and how uncompleted commitments are separated from completed work. Listen for indicators such as vague closure notes, customers returning with the same unanswered concern, and resolution reporting that cannot explain what was actually achieved.

### Close a CAPA case as resolved in Dynamics 365 Supply Chain Management (20.40.100.350)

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

In Dynamics 365 Supply Chain Management, a quality worker records the established resolution of a CAPA case. The description distinguishes the completed quality work from any additional monitoring or obligations that remain. Closing a record is not by itself proof that the underlying customer or quality concern has been resolved.

#### Work with CAPA cases (Close a CAPA case as resolved in Dynamics 365 Supply Chain Management) (20.40.100.350.100)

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

A quality case owner considers a corrective and preventive action case for resolution when the investigation and agreed work support a completed outcome. In Dynamics 365 Supply Chain Management, the case is reviewed in Common, Cases, All cases. The owner distinguishes the quality result from cancellation or a temporary pause in activity. The conclusion should explain how the concern was addressed and what follow-up remains outside the case. Completion of individual actions should be considered alongside the outcome expected from the investigation. Any electronic sign-off obligations need to be understood under the applicable quality policy. An unresolved effectiveness question or disputed action outcome should be referred to the accountable quality owner. The intended handoff is an understandable closure basis that supports later quality review and recognition of recurrence. Questions to ask include what demonstrates an acceptable corrective outcome, who approves closure when sign-off is involved, and how later effectiveness checks are owned. Listen for indicators such as cases closed solely because tasks ended, unresolved disputes over the result, and recurring concerns after apparently successful completion.

Test cases:

- `20.40.100.350.100.200` View a Cases record — An existing record on the All cases page is required.

### Resolve and close cases using Case Management Agent in Dynamics 365 Customer Service (20.40.100.400)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/dynamics365/customer-service/administer/set-up-case-resolution-agent
https://learn.microsoft.com/dynamics365/customer-service/administer/set-up-case-closure

The Case Management Agent in Dynamics 365 Customer Service identifies the intent of eligible cases, gathers missing information, and drafts email replies to resolve them, working semi-autonomously or fully autonomously based on administrator settings. It can also fill in resolution details so that cases close with a complete record.

## Convert a case to a knowledge article (20.40.110.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Customer Service
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Functional area: Business process catalog > Contact to resolution

Resolved cases can be converted into knowledge articles to support future case resolution and training. Dynamics 365 finance and operations apps supports article creation from case records.

### Convert a case to a knowledge article in Dynamics 365 Customer Service (20.40.110.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service

## Send case close notification (20.40.120.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Functional area: Business process catalog > Contact to resolution

Customers are notified when their case is closed, ensuring transparency and satisfaction. Dynamics 365 finance and operations apps supports automated and manual notifications via email or portal.

### Send case close notifications in Dynamics 365 Customer Service (20.40.120.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service

### Send case close notifications in Dynamics 365 Supply Chain Management (20.40.120.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

#### Work with cases (Send case close notifications in Dynamics 365 Supply Chain Management) (20.40.120.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

On the Cases page, perform the work that backs "Send case close notifications in Dynamics 365 Supply Chain Management".

Test cases:

- `20.40.120.200.100.200` View a Cases record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Send CAPA case close notifications in Dynamics 365 Supply Chain Management (20.40.120.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

#### Work with CAPA cases (Send CAPA case close notifications in Dynamics 365 Supply Chain Management) (20.40.120.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

On the Cases page, perform the work that backs "Send CAPA case close notifications in Dynamics 365 Supply Chain Management".

Test cases:

- `20.40.120.300.100.200` View a Cases record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

## Reopen a case (20.40.130.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Functional area: Business process catalog > Contact to resolution

Closed cases can be reopened if further action is required. Dynamics 365 finance and operations apps supports reopening workflows, audit trails, and reassignment.

### Reopen a case in Dynamics 365 Customer Service (20.40.130.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service

### Reopen a case in Dynamics 365 Supply Chain Management (20.40.130.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

#### Work with cases (Reopen a case in Dynamics 365 Supply Chain Management) (20.40.130.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

On the Cases page, perform the work that backs "Reopen a case in Dynamics 365 Supply Chain Management".

Test cases:

- `20.40.130.200.100.200` View a Cases record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Reopen a CAPA case in Dynamics 365 Supply Chain Management (20.40.130.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

Test cases should include with and without Electronic Signature triggered.

#### Work with CAPA cases (Reopen a CAPA case in Dynamics 365 Supply Chain Management) (20.40.130.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

On the Cases page, perform the work that backs "Reopen a CAPA case in Dynamics 365 Supply Chain Management".

Test cases:

- `20.40.130.300.100.200` View a Cases record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

## Balance service workload (20.40.140.000)

- Work item type: Process
- Type: Analytical
- Status: 10 - New
- Products: Customer Service
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Functional area: Business process catalog > Contact to resolution
- References: https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/case-to-resolution-introduction

Service managers review how open work is distributed across the team. They consider demand, urgency, expertise and available capacity before deciding whether reassignment is appropriate. Rebalancing preserves accountability and the context needed by the receiving owner. The outcome is a manageable workload rather than an equal case count regardless of complexity.

### Review case loads and rebalance case loads in Dynamics 365 Customer Service (20.40.140.010)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service

In Dynamics 365 Customer Service, service managers review the distribution of open cases and consider reassignment where workload is unsuitable. They take complexity and responsibility into account rather than balancing case counts alone. The outcome is a manageable workload rather than an equal case count regardless of complexity.

### Triage the queue by SLA risk with Service for Cowork (20.40.140.100)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins

Service managers and representatives use Copilot Cowork with the Service for Cowork plugin to rank open cases by time remaining before a service-level breach, explain what is blocking each case, and recommend the next action. Teams focus first on the cases most at risk of missing their commitments.

### Track cases that need manager intervention with Copilot Cowork (20.40.140.200)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/

Service managers use Copilot Cowork to surface open cases that need leadership attention, such as escalations, aging cases, or service-level risks, and keep a working list of owners and next actions. Managers review the list and step in where their involvement changes the outcome.

## Supervise support interactions (20.40.150.000)

- Work item type: Process
- Type: Setup
- Status: 10 - New
- Products: Contact Center
- Functional area: Business process catalog > Contact to resolution
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/use/supervise-ai-agents

Supervisors oversee active support interactions and identify situations needing guidance or intervention. They consider customer experience, service risk and the responsibilities of the representative handling the request. Intervention is proportionate to the situation and distinct from routine assignment or historical performance review. The outcome supports safe and effective assistance while retaining accountability for supervisory decisions.

### Monitor and intervene in active conversations in Dynamics 365 Contact Center (20.40.150.010)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/use/realtime-streaming-conversations
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/enable-monitor-assign-transfer-conv
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/monitor-conversations

In Dynamics 365 Contact Center, supervisors observe active conversations and intervene when support, risk or customer experience warrants it. The intervention has an understood purpose and does not remove accountability for how the interaction is handled. The outcome supports safe and effective assistance while retaining accountability for supervisory decisions.

#### Review the supervisor record view in Dynamics 365 Contact Center (20.40.150.010.020)

- Work item type: System process
- Type: Analytical
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/enable-monitor-assign-transfer-conv

A service supervisor reviews team case visibility when deciding where active customer work needs attention. In Dynamics 365 Contact Center, the record views include Agent Supervisor. Conversation views also distinguish all ongoing conversations, ongoing chats, and ongoing voice interactions. The supervisor uses the relevant view to understand the scope of work before considering intervention. A list of records provides context for prioritization but does not itself explain why a conversation is stalled. The reviewer needs to relate apparent delays to current responsibility and the customer's concern. Missing visibility or uncertain ownership should be raised with the team responsible for supervision. The outcome supports a targeted follow-up with the representative rather than an assumption that opening a view changes the conversation. Questions to ask include how supervisors recognize work that needs help, what information distinguishes a complex issue from a stalled interaction, and who decides the appropriate intervention. Listen for indicators such as supervisors relying entirely on separate reports, conversations with no clear owner, and delays noticed only after a customer complains.

Test cases:

- `20.40.150.010.020.010` View the Agent Supervisor record view in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. Supervisor access is required.

## Create and track service level agreements (20.40.200.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Functional area: Business process catalog > Contact to resolution

SLAs define expected response and resolution times for cases. Dynamics 365 finance and operations apps supports SLA creation, tracking, and enforcement, with automated alerts and reporting.

### Create and track service level agreements (SLA) in Dynamics 365 Customer Service (20.40.200.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service

### Create and track service level agreements (SLA) in Dynamics 365 Supply Chain Management (20.40.200.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Setup > Service management > Service level agreements
- Menu item: SMAServiceLevelAgreement
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-level-agreements

#### Set up service level agreements (Create and track service level agreements (SLA) in Dynamics 365 Supply Chain Management) (20.40.200.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Setup > Service management > Service level agreements
- Menu item: SMAServiceLevelAgreement
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-level-agreements

On the Service level agreements page, perform the work that backs "Create and track service level agreements (SLA) in Dynamics 365 Supply Chain Management".

Test cases:

- `20.40.200.200.100.100` Create a Service level agreements record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `20.40.200.200.100.200` View a Service level agreements record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `20.40.200.200.100.300` Update a Service level agreements record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `20.40.200.200.100.400` Delete a Service level agreements record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

## Create and schedule services (20.40.210.000)

- Work item type: Process
- Type: Setup
- Status: 30 - Updated
- Products: Customer Service
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Functional area: Business process catalog > Contact to resolution
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/workforce-management-enable-schedule-management
https://learn.microsoft.com/en-us/dynamics365/contact-center/use/workforce-management-shift-plan
https://learn.microsoft.com/en-us/dynamics365/contact-center/use/workforce-management-use-auto-schedule
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/create-customer-service-schedule-define-work-hours
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/entity-schedule-enable
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/resources-service-scheduling
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/set-up-holiday-schedule

Service coordinators arrange the service and timing needed to fulfil an agreed request. They relate the requested service to the resources and schedule needed for the planned work. This is distinguished from simply offering a support callback or scheduling an adviser follow-up. The outcome is an understandable service arrangement with an identifiable coordination responsibility.

### Create and schedule services in Dynamics 365 Customer Service (20.40.210.100)

- Work item type: Scenario
- Type: Setup
- Status: 30 - Updated
- Products: Customer Service
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/create-customer-service-schedule-define-work-hours
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/entity-schedule-enable
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/resources-service-scheduling
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/set-up-holiday-schedule

In Dynamics 365 Customer Service, service coordinators arrange a service and its intended timing in the Customer Service context. The arrangement is distinguished from an informal callback and needs an understandable connection to the work and resources involved. The outcome is an understandable service arrangement with an identifiable coordination responsibility.

## Define service terms (20.40.220.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Customer Service
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Functional area: Business process catalog > Contact to resolution

### Create entitlements in Dynamics 365 Customer Service (20.40.220.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service
