# Define service operations (20.20.000.000)

End-to-end process: **Contact to resolution** (20.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Contact Center
- APQC: 6.2 Plan and manage customer service contacts
- Functional area: Business process catalog > Contact to resolution
- References: https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/case-to-resolution-introduction

Service operations design establishes the reusable capabilities and rules needed to handle requests consistently. It covers representative skills, team organization, routing, resolution workflows, availability, service policies, commitments and performance measures. Service owners maintain templates and settings here rather than treating their configuration as part of every customer interaction. The outcome is an operating model that guides subsequent intake, assistance and resolution.


## Define service skills (20.20.010.000)

- Work item type: Process
- Type: Setup
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Functional area: Business process catalog > Contact to resolution
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/use/manage-skills

Service planners define the expertise and language coverage needed to support the service portfolio. They relate those needs to representative capabilities and identify gaps that require staffing, training or a different assistance path. Skills are considered separately from availability and workload capacity. The outcome provides a business basis for assigning suitable work and planning support coverage.

### Define agent skill sets in Dynamics 365 Customer Service (20.20.010.100)

- Work item type: Scenario
- Type: Setup
- Status: 30 - Updated
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/allow-agents-update-skills
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/setup-skills-assign-agents
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/manage-skills

In Dynamics 365 Customer Service, service planners describe representative expertise in a form that can inform service assignment. They consider how skill definitions and proficiency assessments relate to the requests the team receives. The outcome provides a business basis for assigning suitable work and planning support coverage.

### Use CAPA processes in Dynamics 365 Supply Chain Management (20.20.010.250)

- Work item type: Scenario
- Type: Setup
- Status: 60 - Deprecated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Setup > Cases > CAPA > Process definition
- Menu item: QMSCAPAProcessDefinition
- Alt. sequence: 20.20.040.010
- Functional area: Functional areas > Customer experience > Contact center > Customer service

#### Define the CAPA case process (Use CAPA processes in Dynamics 365 Supply Chain Management) (20.20.010.250.100)

- Work item type: System process
- Type: Setup
- Status: 60 - Deprecated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Setup > Cases > CAPA > Process definition
- Menu item: QMSCAPAProcessDefinition
- Alt. sequence: 20.20.040.010.010
- Functional area: Functional areas > Customer experience > Contact center > Customer service

On the None page, perform the work that backs "Use CAPA processes in Dynamics 365 Supply Chain Management".

Test cases:

- `20.20.010.250.100.200` View a None record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Enable representatives for routing in Dynamics 365 Contact Center (20.20.010.300)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-routing-on-agent-calendar

In Dynamics 365 Contact Center, service administrators prepare representative resource and skill information for routing. They distinguish a person's expertise from availability and the capacity to accept additional work. The outcome provides a business basis for assigning suitable work and planning support coverage.

#### Create bookable resources for representatives in Dynamics 365 Contact Center (20.20.010.300.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/workforce-management-user-management

A service administrator prepares a representative's resource record for workforce planning and routing. The review relates the resource to the intended representative and examines recorded availability. Resource identity and sign-in identity serve different purposes. The result is a resource record that service planners can evaluate without confusing it with an appointment booking. Service operations owners use this information when planning or reviewing staffing. Coverage decisions relate to the services and languages the team is expected to support.

Questions to ask include how representatives enter and leave the resource population and who maintains their availability? Listen for indicators such as duplicate resources, outdated working hours and representatives missing from planning.

Test cases:

- `20.20.010.300.010.010` Create a bookable resource for a representative in Dynamics 365 Contact Center — Prerequisite: the user exists and has the Omnichannel agent security role. Design only; do not save.
- `20.20.010.300.010.020` Review the availability hours of a representative in Dynamics 365 Contact Center — Prerequisite: a bookable resource exists for the representative. Design only; do not save.

#### Assign skills to representatives in Dynamics 365 Contact Center (20.20.010.300.020)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/workforce-management-user-management
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/setup-skills-assign-agents
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/manage-skills

A service administrator maintains the skills associated with a representative. Skill choices describe the expertise the person can contribute to routed work. Review compares the skill assignment with the services the representative actually handles. Availability is considered separately from competence. Service operations owners use this information when planning or reviewing staffing. Coverage decisions relate to the services and languages the team is expected to support.

Questions to ask include how skills are assessed, who approves changes and when skills are reviewed? Listen for indicators such as outdated expertise, unsupported skill claims and requests repeatedly reaching the wrong specialists.

Test cases:

- `20.20.010.300.020.010` Update skills for a representative in Dynamics 365 Contact Center — Prerequisite: skills exist in the Skills hub. Design only; do not save.
- `20.20.010.300.020.020` Assign a skill to a representative in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. Creating an assignment needs separate execution approval, a disposable representative and an existing skill.
- `20.20.010.300.020.030` View the skills assigned to a representative in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. A representative with a skill assignment is required.

### Define CAPA worker groups in Dynamics 365 Supply Chain Management (20.20.010.400)

- Work item type: Scenario
- Type: Setup
- Status: 60 - Deprecated
- Products: Supply Chain Management
- Alt. sequence: 20.20.020.020
- Functional area: Functional areas > Customer experience > Contact center > Customer service

#### Create and configure cAPA worker group in Dynamics 365 Supply Chain Management (20.20.010.400.710)

- Work item type: System process
- Type: Setup
- Status: 60 - Deprecated
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > CAPA management > CAPA worker groups
- Menu item: QMSCAPAWorkerGroup
- Alt. sequence: 20.20.020.020.010
- Functional area: Functional areas > Customer experience > Contact center > Customer service

Use the captured CAPA worker groups surface to create and configure cAPA worker group in Dynamics 365 Supply Chain Management. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `20.20.010.400.710.100` View cAPA worker group — Prerequisite: open the cached CAPA worker groups page and perform one profile-supported objective: View cAPA worker group. Do not infer continuation beyond captured controls.
- `20.20.010.400.710.200` Open in Microsoft Office — Prerequisite: open the cached CAPA worker groups page and perform one profile-supported objective: Open in Microsoft Office. Do not infer continuation beyond captured controls.

### Configure multilingual conversation delivery in Dynamics 365 Contact Center (20.20.010.500)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/configure-multilingual-agents
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/cs-region-availability-service-limits
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/set-up-multilingual-pva-bot

In Dynamics 365 Contact Center, service designers arrange language coverage, localized messages and the review of AI language context. The design identifies how customer language needs relate to the assistance paths the service can support. The outcome provides a business basis for assigning suitable work and planning support coverage.

#### Route conversations by customer language in Dynamics 365 Contact Center (20.20.010.500.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/configure-multilingual-agents
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-automated-message
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-route-to-queue-rules
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-work-classification
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/create-quick-replies

Routing designers consider the customer's language when arranging conversation delivery. The language requirement is compared with the support coverage available for that request. A language preference should not be confused with the representative's other technical skills. The design identifies how unsupported languages are handled without promising automatic translation. Service operations owners use this information when planning or reviewing staffing. Coverage decisions relate to the services and languages the team is expected to support.

Questions to ask include how language is identified and what happens when no suitable language coverage is available? Listen for indicators such as misidentified language, transfers caused by language mismatch and uncovered support periods.

Test cases:

- `20.20.010.500.010.010` Create a language-based route-to-queues rule in Dynamics 365 Contact Center — Prerequisite: one voice queue per language with representatives who speak it. Design only; do not save.
- `20.20.010.500.010.020` Match a multilingual voice AI to the voice channel language in Dynamics 365 Contact Center — Prerequisite: voice workstream and a voice-enabled Copilot agent supporting the languages. Design only; do not save.

#### Provide localized replies and messages in Dynamics 365 Contact Center (20.20.010.500.020)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/configure-multilingual-agents
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-automated-message
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-route-to-queue-rules
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-work-classification
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/create-quick-replies

Service administrators maintain localized replies and customer-facing messages. Content needs to convey the same service meaning across the languages in use. Review considers which messages require translation and who owns wording changes. The outcome is a maintained set of language-appropriate responses rather than an assumption that all content is translated automatically. Service operations owners use this information when planning or reviewing staffing. Coverage decisions relate to the services and languages the team is expected to support.

Questions to ask include which messages need localization, how translations are reviewed and who maintains them? Listen for indicators such as mixed-language replies, untranslated updates and inconsistent explanations across channels.

Test cases:

- `20.20.010.500.020.010` Create a quick reply for a second language in Dynamics 365 Contact Center — A separate quick reply is needed for each language because quick replies are not localized automatically. Design only; do not save.
- `20.20.010.500.020.020` Review localized automated messages in Dynamics 365 Contact Center — An automated message with a language code and localized text is required for review.

#### Review the language coverage of an AI agent (20.20.010.500.030)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/use/find-data-with-ai

Service designers review the language coverage intended for an AI agent. Coverage is assessed against the languages customers are expected to use. The review distinguishes a declared language from a demonstrated ability to handle the relevant service topic. Gaps inform support coverage and handover decisions. Service operations owners use this information when planning or reviewing staffing. Coverage decisions relate to the services and languages the team is expected to support.

Questions to ask include which languages and topics the agent is expected to support and how unsupported requests are handled? Listen for indicators such as language coverage assumed from a setting alone and repeated handovers for particular languages.

Test cases:

- `20.20.010.500.030.010` View the languages of the voice agent in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. The signed-in user must be able to read the voice agent.

#### Review the language recorded on an AI-handled conversation (20.20.010.500.040)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/use/find-data-with-ai

Service analysts inspect the language recorded on an AI-handled conversation. They compare that context with the interaction being reviewed. Differences can inform language classification and future support design. A recorded language is treated as an input to review rather than proof of a correct answer. Service operations owners use this information when planning or reviewing staffing. Coverage decisions relate to the services and languages the team is expected to support.

Questions to ask include how language discrepancies are recognized and who reviews their effect on customer assistance? Listen for indicators such as unexpected language changes, incorrect classification and unresolved multilingual requests.

Test cases:

- `20.20.010.500.040.010` View the customer locale of a conversation handled by an AI agent in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing conversation with Copilot engaged is required.

## Organize service teams (20.20.020.000)

- Work item type: Process
- Type: Setup
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Functional area: Business process catalog > Contact to resolution
- References: https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/case-to-resolution-introduction

Service managers organize people into teams and shared work destinations with understandable responsibilities. They define how membership and coverage are maintained and how teams relate to the requests they handle. Team organization is coordinated with routing and collaboration needs without assuming that organizational reporting lines dictate every service queue. The outcome clarifies which group is responsible for incoming work.

### Configure representative presence in Dynamics 365 Contact Center (20.20.020.010)

- Work item type: Scenario
- Type: Setup
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/extend/presence-status-sync
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/presence-custom-presence
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/oc-manage-presence-status
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/presence-faq

In Dynamics 365 Contact Center, service administrators maintain the presence vocabulary used to describe representative availability. The meanings need to support consistent operational interpretation rather than imply that every working state can receive conversations. The outcome clarifies which group is responsible for incoming work.

#### Configure custom presence values for support representatives (20.20.020.010.010)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Products: Contact Center
- Menu path: Support experience > Productivity > Custom presence
- Menu item: &pagetype=entitylist&etn=msdyn_presence&viewid=68cfcc1b-9401-4d94-b8db-e9225c060154&viewType=1039
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/presence-custom-presence
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/oc-manage-presence-status
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/presence-faq

A service administrator maintains the presence values used to describe representative availability. Presence meanings need to be understandable to representatives and supervisors. Review distinguishes readiness to receive work from other working states. The resulting vocabulary supports consistent availability decisions without prescribing a particular routing algorithm. Team design identifies who can receive work and who maintains group membership. Changes are coordinated with routing arrangements so that responsibility for incoming work remains clear.

Questions to ask include which presence states are needed, who changes them and how their meaning is communicated? Listen for indicators such as ambiguous states, inconsistent use and representatives appearing available when they cannot accept work.

### Define CAPA worker groups in Dynamics 365 Supply Chain Management (20.20.020.020)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/capa-set-up-case-components

In Dynamics 365 Supply Chain Management, quality administrators organize CAPA workers into groups that reflect investigation and action responsibilities. The group structure supports accountable assignment while remaining separate from handling a particular quality case. The outcome clarifies which group is responsible for incoming work.

#### Create and configure cAPA worker group in Dynamics 365 Supply Chain Management (20.20.020.020.010)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > CAPA management > CAPA worker groups
- Menu item: QMSCAPAWorkerGroup
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/capa-set-up-case-components

A quality administrator organizes workers into a CAPA worker group. Membership reflects responsibility for corrective and preventive action cases. The group provides an assignment destination that is distinct from an individual worker. Review considers coverage when membership or responsibilities change. Team design identifies who can receive work and who maintains group membership. Changes are coordinated with routing arrangements so that responsibility for incoming work remains clear.

Questions to ask include how CAPA groups are organized, who maintains membership and how work is covered during absences? Listen for indicators such as orphaned CAPA work, stale membership and uncertainty about the responsible quality team.

Test cases:

- `20.20.020.020.010.010` View cAPA worker group — An existing record on the CAPA worker groups page is required.
- `20.20.020.020.010.020` Open in Microsoft Office — The CAPA worker groups page must be available in the target environment.

### Define queues and teams in Dynamics 365 Customer Service (20.20.020.100)

- Work item type: Scenario
- Type: Setup
- Status: 30 - Updated
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/set-up-queues-manage-activities-cases

In Dynamics 365 Customer Service, case administrators organize shared work destinations and the teams responsible for them. The design clarifies membership and handling responsibilities without assuming that queue placement alone assigns a named owner. The outcome clarifies which group is responsible for incoming work.

### Define queues and teams in Dynamics 365 Supply Chain Management (20.20.020.200)

- Work item type: Scenario
- Type: Setup
- Status: 30 - Updated
- Products: Supply Chain Management
- Menu path: Organization administration > Setup > Teams
- Menu item: OMTeam
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/plan-case-management

In Dynamics 365 Supply Chain Management, case administrators organize shared work destinations and the teams responsible for them. The design clarifies membership and handling responsibilities without assuming that queue placement alone assigns a named owner. The outcome clarifies which group is responsible for incoming work.

#### Set up teams (Define queues and teams in Dynamics 365 Supply Chain Management) (20.20.020.200.100)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Products: Supply Chain Management
- Menu path: Organization administration > Setup > Teams
- Menu item: OMTeam
- Functional area: Functional areas > Customer experience > Contact center > Customer service

A case administrator maintains teams used to organize Supply Chain Management case work. Team membership reflects business responsibility rather than merely organizational reporting lines. The setup provides a recognizable group to which case responsibility can be related. Review distinguishes the team definition from assignment of a specific case. Team design identifies who can receive work and who maintains group membership. Changes are coordinated with routing arrangements so that responsibility for incoming work remains clear.

Questions to ask include which case responsibilities require a team and how membership changes are governed? Listen for indicators such as cases circulating between groups, overlapping responsibility and teams with no current owner.

Test cases:

- `20.20.020.200.100.100` Create a Teams record — The Teams page must be available in the target environment.
- `20.20.020.200.100.200` View a Teams record — An existing record on the Teams page is required.
- `20.20.020.200.100.300` Update a Teams record — An existing record on the Teams page is required.
- `20.20.020.200.100.400` Delete a Teams record — An existing record on the Teams page is required.

### Organize workstreams and queues by team in Dynamics 365 Contact Center (20.20.020.300)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/create-workstreams

In Dynamics 365 Contact Center, service administrators relate workstreams and queues to the teams that handle incoming conversations. They review representative participation so that coverage and responsibility remain understandable. The outcome clarifies which group is responsible for incoming work.

#### Configure omnichannel routing and transfer settings in Dynamics 365 Contact Center (20.20.020.300.010)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

Routing administrators review how conversations reach representatives and move between recipients. Routing and transfer choices need to reflect the service team's responsibilities. The design considers the information a receiving team needs during a handoff. Configuration review is separate from transferring a live customer conversation. Team design identifies who can receive work and who maintains group membership. Changes are coordinated with routing arrangements so that responsibility for incoming work remains clear.

Questions to ask include which transfers are allowed, how destinations are chosen and what context must accompany a handoff? Listen for indicators such as repeated transfers, unclear ownership and customers repeating information after a handoff.

Test cases:

- `20.20.020.300.010.010` View the routing and transfer settings in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. The Omnichannel Configuration record must exist.

#### Organize workstreams and queues for routing in Dynamics 365 Contact Center (20.20.020.300.020)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/create-workstreams
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/enable-entities-for-queues
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/queues-omnichannel

Service administrators organize workstreams and queues around how incoming work is handled. The arrangement relates channels and request categories to responsible teams. Queue organization should make responsibility understandable to operations staff. The result supports routing design without implying that one queue must correspond to one department. Team design identifies who can receive work and who maintains group membership. Changes are coordinated with routing arrangements so that responsibility for incoming work remains clear.

Questions to ask include how workstreams relate to queues and teams and where shared responsibilities arise? Listen for indicators such as duplicate queues, unclear queue ownership and workstreams serving conflicting purposes.

Test cases:

- `20.20.020.300.020.010` View the queues used by workstreams in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. Workstreams and queues must exist.

#### Review the queues a representative takes conversations from in Dynamics 365 Contact Center (20.20.020.300.030)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/enable-entities-for-queues
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/queues-omnichannel

A supervisor reviews the queues from which a representative is expected to receive conversations. The review compares queue participation with the person's responsibilities. Unexpected participation can identify a membership or coverage issue. Queue membership is considered alongside skills and availability rather than as proof of suitability for every request. Team design identifies who can receive work and who maintains group membership. Changes are coordinated with routing arrangements so that responsibility for incoming work remains clear.

Questions to ask include who approves queue participation and how temporary coverage is recorded and ended? Listen for indicators such as unintended queue membership, missed coverage and representatives receiving unfamiliar work.

Test cases:

- `20.20.020.300.030.010` View the default omnichannel queue in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing omnichannel queue is required.

## Define routing rules (20.20.030.000)

- Work item type: Process
- Type: Setup
- Status: 30 - Updated
- Products: Customer Service; Contact Center
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Functional area: Business process catalog > Contact to resolution
- References: https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/case-to-resolution-introduction

Service owners define how incoming work is classified, prioritized and directed to an appropriate handling destination. Routing decisions consider the request, relevant customer context, required expertise and available service capacity. The design includes how unmatched, exceptional or excess demand should be handled. The outcome is a maintainable routing policy, separate from the assignment of any particular live request.

### Configure conversation classification and prioritization in Dynamics 365 Contact Center (20.20.030.010)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-work-classification
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/use-sentiment-prediction-for-routing

In Dynamics 365 Contact Center, service designers establish how conversation context, classification and priority should inform handling. The design distinguishes the issue itself from analytical signals or support-level assumptions that need interpretation. The outcome is a maintainable routing policy, separate from the assignment of any particular live request.

#### Classify a record by subject, product and type in Dynamics 365 Contact Center (20.20.030.010.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A representative or service analyst classifies a record using its subject, product and type. These classifications describe the request and help distinguish it from unrelated work. Review considers whether the selected categories reflect the customer's issue. Classification is kept distinct from deciding which person will handle the work. Routing administrators review these decisions when demand, representative capability or queue organization changes. Requests within the same queue can have different priorities, skill needs and response expectations.

Questions to ask include how categories are defined and how staff handle requests that fit more than one category? Listen for indicators such as inconsistent categorization, excessive use of miscellaneous values and misleading demand reports.

Test cases:

- `20.20.030.010.010.010` View the classification attributes of a record in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing record is required and the signed-in user must be able to read records.
- `20.20.030.010.010.020` Update the subject and type of a record in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. Updating requires separate execution approval and a disposable record; never reclassify a real customer's record in a test.

#### Review the contact context before classifying conversations in Dynamics 365 Contact Center (20.20.030.010.020)

- Work item type: System process
- Type: Master data
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A representative examines customer context before classifying a conversation. Relevant history helps distinguish a new issue from an existing request. The review identifies what is known about the customer without assuming that recognition establishes authentication. The resulting classification reflects the issue and its context rather than a channel label alone. Routing administrators review these decisions when demand, representative capability or queue organization changes. Requests within the same queue can have different priorities, skill needs and response expectations.

Questions to ask include which customer information changes classification and how incomplete or conflicting context is handled? Listen for indicators such as duplicate requests, wrong-customer context and classifications based only on the entry channel.

Test cases:

- `20.20.030.010.020.010` View the customer context on a contact in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing contact is required.

#### Review the sentiment of a record as a classification input in Dynamics 365 Contact Center (20.20.030.010.030)

- Work item type: System process
- Type: Analytical
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/use-sentiment-prediction-for-routing

A service analyst considers recorded sentiment as one input to conversation classification. Sentiment can help identify interactions needing closer attention. It does not replace review of the request's actual subject and circumstances. The outcome is a classification decision that distinguishes an analytical signal from confirmed business facts. Routing administrators review these decisions when demand, representative capability or queue organization changes. Requests within the same queue can have different priorities, skill needs and response expectations.

Questions to ask include how sentiment is interpreted and when a representative should challenge or supplement it? Listen for indicators such as sentiment treated as a definitive risk rating and negative interactions classified inconsistently.

Test cases:

- `20.20.030.010.030.010` View the sentiment score of a record in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing record is required; the score may be blank if sentiment analysis is not enabled.

#### Set the priority of a record by risk and support level in Dynamics 365 Contact Center (20.20.030.010.040)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

Service staff assess a record's priority in relation to risk and the support level involved. Priority expresses the relative urgency of attention. The decision considers the service issue rather than merely the customer's latest message. The result informs handling order without creating a new contractual commitment. Routing administrators review these decisions when demand, representative capability or queue organization changes. Requests within the same queue can have different priorities, skill needs and response expectations.

Questions to ask include how risk and support level influence priority and who can revise that assessment? Listen for indicators such as priority inflation, inconsistent urgent handling and contractual expectations confused with queue order.

Test cases:

- `20.20.030.010.040.010` View the priority, support level and escalation of a record in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing record is required.
- `20.20.030.010.040.020` Raise the priority of a record in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. Updating requires separate execution approval and a disposable record.

#### Review the support-level exposure of a record in Dynamics 365 Contact Center (20.20.030.010.050)

- Work item type: System process
- Type: Analytical
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A representative reviews the support-level context associated with a record. The review identifies which expectations are relevant to the request. Unclear coverage is distinguished from a confirmed service commitment. The result informs classification and escalation discussions without assuming a particular entitlement rule. Routing administrators review these decisions when demand, representative capability or queue organization changes. Requests within the same queue can have different priorities, skill needs and response expectations.

Questions to ask include how support coverage is established and how disputed or missing coverage is resolved? Listen for indicators such as unclear entitlements, competing service promises and escalation caused by misunderstood coverage.

Test cases:

- `20.20.030.010.050.010` View the response and resolution deadlines of a record in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing record with an applicable SLA is needed to see deadlines.

### Configure representative capacity and presence matching in Dynamics 365 Contact Center (20.20.030.020)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/extend/presence-status-sync
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/capacity-profiles
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/presence-custom-presence
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/oc-manage-presence-status
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/presence-faq

In Dynamics 365 Contact Center, service administrators maintain the capacity information used when considering representatives for work. They compare profiles and assignments with the intended cross-channel workload rather than treating skill and capacity as equivalent. The outcome is a maintainable routing policy, separate from the assignment of any particular live request.

#### Assign capacity profiles to representatives in Dynamics 365 Contact Center (20.20.030.020.010)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/capacity-profiles

A service administrator associates capacity profiles with representatives. Profiles describe workload capacity for the kinds of work being planned. Review considers the combination of profiles assigned to the person. The outcome supports workload matching while keeping capacity distinct from skill proficiency. Routing administrators review these decisions when demand, representative capability or queue organization changes. Requests within the same queue can have different priorities, skill needs and response expectations.

Questions to ask include how capacity is determined and how profile assignments change with a representative's duties? Listen for indicators such as overlapping profiles, unrealistic capacity assumptions and uneven workload distribution.

Test cases:

- `20.20.030.020.010.010` View the capacity profile of a representative in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. A representative with a profile is required.

#### Review the record behind a routed conversation in Dynamics 365 Contact Center (20.20.030.020.020)

- Work item type: System process
- Type: Analytical
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/workforce-management-enable-shift-based-routing
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/routing-trigger

A representative inspects the business record associated with a routed conversation. The record provides context for the issue that arrived through the queue. Review considers whether the conversation is related to the intended record. Any mismatch needs clarification before the context is relied upon for assistance. Routing administrators review these decisions when demand, representative capability or queue organization changes. Requests within the same queue can have different priorities, skill needs and response expectations.

Questions to ask include how routed conversations are related to records and how incorrect associations are corrected? Listen for indicators such as conversations linked to the wrong case and representatives working from incomplete request context.

Test cases:

- `20.20.030.020.020.010` View the record linked to a conversation in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. A conversation with a linked record is required.

#### Define a capacity profile for cross-channel workload in Dynamics 365 Contact Center (20.20.030.020.030)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Menu path: Customer support > User management > Capacity profile
- Menu item: &pagetype=control&controlName=MscrmControls.ModernAdmin.CapacityProfilesControl
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/capacity-profiles

Routing administrators define capacity profiles for work received across channels. The profile expresses how the organization intends to account for representative workload. Cross-channel choices consider competing demands rather than treating every interaction as identical. The resulting design supplies a common basis for reviewing workload allocation. Routing administrators review these decisions when demand, representative capability or queue organization changes. Requests within the same queue can have different priorities, skill needs and response expectations.

Questions to ask include how simultaneous work is assessed and which channel combinations require different capacity treatment? Listen for indicators such as capacity values chosen without operational input and representatives overloaded by mixed-channel work.

Test cases:

- `20.20.030.020.030.010` View an existing capacity profile in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. At least one capacity profile is needed.
- `20.20.030.020.030.020` Create a capacity profile in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. Creating requires separate execution approval and a disposable profile name; never change a profile in use.
- `20.20.030.020.030.030` Update the default maximum units of a capacity profile in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. Updating requires separate execution approval and a disposable profile; never change a profile that representatives use.

#### Review the capacity profiles assigned to representatives in Dynamics 365 Contact Center (20.20.030.020.040)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Menu path: Customer support > User management > Capacity profile
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/capacity-profiles

A supervisor reviews the capacity profiles currently associated with representatives. The review compares profile assignments with the work people actually handle. Changes in duties or channel coverage can reveal outdated assignments. The result identifies profile maintenance needs rather than assuming observed workload proves the configuration is correct. Routing administrators review these decisions when demand, representative capability or queue organization changes. Requests within the same queue can have different priorities, skill needs and response expectations.

Questions to ask include when profile assignments are reviewed and who resolves conflicting or obsolete assignments? Listen for indicators such as capacity profiles retained after role changes and unexplained differences between comparable representatives.

Test cases:

- `20.20.030.020.040.010` View the capacity profile assigned to a representative in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. A representative with a capacity profile assignment is required.

### Configure custom conversation assignment policies in Dynamics 365 Contact Center (20.20.030.030)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/assignment-methods
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-assignment-rules

In Dynamics 365 Contact Center, routing designers select and organize assignment methods and rulesets for queues. They consider precedence and competing conditions so that the intended assignment policy can be explained. The outcome is a maintainable routing policy, separate from the assignment of any particular live request.

#### Configure ordered assignment rules for a queue in Dynamics 365 Contact Center (20.20.030.030.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-assignment-rules

Routing designers arrange assignment rules in the intended order for a queue. Order matters to the organization's interpretation of how eligible work should be considered. Review examines the relationship between more specific and broader conditions. The result is an understandable assignment policy rather than a collection of unrelated rules. Routing administrators review these decisions when demand, representative capability or queue organization changes. Requests within the same queue can have different priorities, skill needs and response expectations.

Questions to ask include which conditions should take precedence and how overlapping rules are reviewed? Listen for indicators such as broad rules overshadowing specific ones and unexplained differences in assignment outcomes.

Test cases:

- `20.20.030.030.010.010` Create an assignment ruleset for a queue in Dynamics 365 Contact Center — Prerequisite: an advanced queue exists. Design only; do not save.
- `20.20.030.030.010.020` Add an assignment rule to a ruleset in Dynamics 365 Contact Center — Prerequisite: an assignment ruleset exists. Design only; do not save.
- `20.20.030.030.010.030` Order the assignment rules from strictest to least strict in Dynamics 365 Contact Center — Prerequisite: a ruleset with at least one strict rule. Design only; do not save.

#### Choose which assignment ruleset runs in Dynamics 365 Contact Center (20.20.030.030.020)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-assignment-rules

A routing administrator selects the assignment ruleset intended for a routing context. The decision relates the selected ruleset to the queue's service purpose. Review considers whether the chosen set is current and suitable for the work involved. The outcome identifies the policy to be evaluated without assuming that every available ruleset should run. Routing administrators review these decisions when demand, representative capability or queue organization changes. Requests within the same queue can have different priorities, skill needs and response expectations.

Questions to ask include how the active ruleset is chosen and how replacement or rollback decisions are made? Listen for indicators such as obsolete rulesets, uncertainty about the active policy and changes applied to the wrong queue.

Test cases:

- `20.20.030.030.020.010` Define selection criteria for assignment rulesets in Dynamics 365 Contact Center — Prerequisite: two or more assignment rulesets exist. Design only; do not save.

#### Create a custom assignment method for a queue in Dynamics 365 Contact Center (20.20.030.030.030)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-assignment-rules
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/queues-omnichannel

Routing administrators define a custom assignment method for a queue. The design addresses a service need not adequately expressed by the method otherwise in use. Review considers eligibility, prioritization and the intended handling of competing requests. The outcome is a documented assignment approach whose business purpose can be explained. Routing administrators review these decisions when demand, representative capability or queue organization changes. Requests within the same queue can have different priorities, skill needs and response expectations.

Questions to ask include what business need requires customization and how unusual or unmatched work should be handled? Listen for indicators such as custom rules without an owner and assignment behavior that no one can explain.

Test cases:

- `20.20.030.030.030.010` Design an assignment ruleset with a rule in Dynamics 365 Contact Center — Prerequisite: an advanced queue exists. Design only; do not save.
- `20.20.030.030.030.020` Design selection criteria for several assignment rulesets in Dynamics 365 Contact Center — Prerequisite: more than one assignment ruleset exists. Design only; do not save.

#### Compare standard assignment methods in Dynamics 365 Contact Center (20.20.030.030.040)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/assignment-methods
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-assignment-rules

Routing designers compare the standard assignment methods available for their service model. The comparison considers how each approach relates to representative workload and request priority. It separates a preferred operational outcome from assumptions about implementation. The result informs method selection before a custom alternative is designed. Routing administrators review these decisions when demand, representative capability or queue organization changes. Requests within the same queue can have different priorities, skill needs and response expectations.

Questions to ask include which assignment tradeoffs matter and how the team would recognize an unsuitable method? Listen for indicators such as customization proposed before alternatives are understood and methods selected solely by their names.

Test cases:

- `20.20.030.030.040.010` Review assignment method options on a queue in Dynamics 365 Contact Center — Prerequisite: an advanced queue exists. Design only; do not save.

### Configure conversation routing policies in Dynamics 365 Contact Center (20.20.030.040)

- Work item type: Scenario
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/configure-bullseye-routing
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/configure-conversation-orchestration
https://learn.microsoft.com/en-us/dynamics365/contact-center/implement/conversation-orchestration-rai-faq
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-route-to-queue-rules
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/manage-routing-diagnostics-data
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/unified-routing-diagnostics

In Dynamics 365 Contact Center, routing administrators maintain distribution choices, rule order and justified caller exceptions. They review the customer and CRM context on which those decisions rely rather than assuming all available attributes are complete. The outcome is a maintainable routing policy, separate from the assignment of any particular live request.

#### Change queue allocation percentages in Dynamics 365 Contact Center (20.20.030.040.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-route-to-queue-rules

Routing administrators review the allocation percentages used to distribute work between queues. The percentages express an intended distribution rather than proof of the eventual workload received. Review considers the capacity and purpose of the affected queues. Changes need a clear business reason and an owner for subsequent operational review. Routing administrators review these decisions when demand, representative capability or queue organization changes. Requests within the same queue can have different priorities, skill needs and response expectations.

Questions to ask include how allocation proportions are chosen and when demand or staffing should trigger a change? Listen for indicators such as persistent imbalance, unexplained percentage changes and allocation targets mistaken for guaranteed volumes.

Test cases:

- `20.20.030.040.010.010` Set percentage allocation in a route-to-queue rule in Dynamics 365 Contact Center — Prerequisite: a workstream and up to five queues. Design only; do not save.
- `20.20.030.040.010.020` Remove percentage allocation from a rule in Dynamics 365 Contact Center — A route-to-queues rule with percentage allocations is required. Design only; do not save.

#### Reorder and copy routing rules in Dynamics 365 Contact Center (20.20.030.040.020)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-route-to-queue-rules

A routing administrator rearranges or copies routing rules while maintaining their intended meaning. Review compares the resulting order and conditions with the service policy. A copied rule still needs an appropriate purpose in its destination. The outcome avoids treating reuse as evidence that the copied logic is suitable. Routing administrators review these decisions when demand, representative capability or queue organization changes. Requests within the same queue can have different priorities, skill needs and response expectations.

Questions to ask include why rules are copied or reordered and how duplicate or conflicting conditions are identified? Listen for indicators such as unnecessary duplicate rules, accidental precedence changes and copied logic with outdated assumptions.

Test cases:

- `20.20.030.040.020.010` Reorder rules in a decision list in Dynamics 365 Contact Center — Prerequisite: a ruleset with several rules. Design only; do not save.

#### Apply caller routing exceptions in Dynamics 365 Contact Center (20.20.030.040.030)

- Work item type: System process
- Type: Master data
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/manage-routing-diagnostics-data

Routing designers identify caller circumstances that require an exception to ordinary handling. The exception has a defined business reason and an intended destination or treatment. Review considers how it interacts with the broader routing policy. The outcome distinguishes an exceptional case from a permanent alternative service model. Routing administrators review these decisions when demand, representative capability or queue organization changes. Requests within the same queue can have different priorities, skill needs and response expectations.

Questions to ask include which caller situations justify exceptions and who approves and retires them? Listen for indicators such as exceptions becoming the default and special handling persisting after its original purpose ends.

Test cases:

- `20.20.030.040.030.010` Create a preferred agent for a contact in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. Creating requires separate execution approval, a disposable contact and a representative user; never assign a real customer's preferred agent in a test.
- `20.20.030.040.030.020` View the preferred agent of a customer in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing preferred agent record is required.

#### Review the customer attributes available to routing in Dynamics 365 Contact Center (20.20.030.040.040)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

Routing administrators review which customer attributes are available to routing decisions. They relate each attribute to the service purpose it is meant to support. Missing, stale or ambiguous values need explicit consideration in the policy design. The result identifies usable context without assuming that an available attribute is always reliable. Routing administrators review these decisions when demand, representative capability or queue organization changes. Requests within the same queue can have different priorities, skill needs and response expectations.

Questions to ask include which attributes affect routing and how missing or contradictory values are handled? Listen for indicators such as rules relying on unreliable customer data and undocumented assumptions about attribute completeness.

Test cases:

- `20.20.030.040.040.010` View the routing-relevant attributes of an account in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing account is required.

#### Review the workstream routing settings that read CRM context in Dynamics 365 Contact Center (20.20.030.040.050)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-route-to-queue-rules

Routing administrators examine workstream settings that use CRM context. The review connects customer and request information to the intended routing outcome. It distinguishes a configured input from a validated business interpretation of that input. The result identifies where CRM context influences the service path. Routing administrators review these decisions when demand, representative capability or queue organization changes. Requests within the same queue can have different priorities, skill needs and response expectations.

Questions to ask include which CRM information is consumed and who owns the quality of that information? Listen for indicators such as routing changes caused by stale CRM data and unclear responsibility for context mapping.

Test cases:

- `20.20.030.040.050.010` View the routing settings of a workstream in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. The Contact center voice workstream must exist.

### Configure voice queue overflow handling in Dynamics 365 Contact Center (20.20.030.050)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/configure-customer-first-callback
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/average-wait-time
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/manage-overflow
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-direct-callback

In Dynamics 365 Contact Center, service administrators design how voice queues handle demand that cannot follow the ordinary path. The design relates overflow actions, callback options and waiting messages to the service's operating policy. The outcome is a maintainable routing policy, separate from the assignment of any particular live request.

#### Review the callback overflow action in Dynamics 365 Contact Center (20.20.030.050.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/manage-overflow

Service administrators review the callback action used when a voice queue cannot offer ordinary handling. Review considers how the callback fits the customer's service expectation. A callback is follow-up on the support interaction rather than a field-service appointment. The outcome identifies the overflow choice to maintain and assess. Routing administrators review these decisions when demand, representative capability or queue organization changes. Requests within the same queue can have different priorities, skill needs and response expectations.

Questions to ask include when callers should be offered a callback and what follow-up commitment is communicated? Listen for indicators such as callbacks without a clear owner and callers misunderstanding whether they remain in a service queue.

Test cases:

- `20.20.030.050.010.010` View the direct callback overflow action in Dynamics 365 Contact Center — Design only; do not save, send or place a call. The Contoso Direct Callback Action record or an equivalent is required.

#### Set up a planned overflow action for a voice queue in Dynamics 365 Contact Center (20.20.030.050.020)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/manage-overflow

Routing administrators plan the response to excess demand in a voice queue. The chosen overflow action needs to match the service's capacity and customer communication approach. Review distinguishes planned overflow from an emergency continuity decision. The result gives operations staff a defined policy for periods when normal handling is insufficient. Routing administrators review these decisions when demand, representative capability or queue organization changes. Requests within the same queue can have different priorities, skill needs and response expectations.

Questions to ask include what conditions justify overflow and how customers should be informed of alternative handling? Listen for indicators such as unplanned overflow behavior, conflicting queue policies and repeated abandonment during peaks.

Test cases:

- `20.20.030.050.020.010` Draft a voicemail overflow action in Dynamics 365 Contact Center — Design only; do not save, send or place a call. Administrator access is required.

#### Review the voice queue settings in Dynamics 365 Contact Center (20.20.030.050.030)

- Work item type: System process
- Type: Analytical
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A service administrator reviews the voice queue settings relevant to incoming calls. The review relates the settings to routing, waiting and overflow expectations. Queue configuration is considered as a coordinated service design rather than a set of isolated options. The outcome identifies inconsistencies that could affect caller handling. Routing administrators review these decisions when demand, representative capability or queue organization changes. Requests within the same queue can have different priorities, skill needs and response expectations.

Questions to ask include which settings shape the caller's experience and who owns their combined design? Listen for indicators such as contradictory queue settings and uncertainty about which configuration governs a call.

Test cases:

- `20.20.030.050.030.010` View an omnichannel queue in Dynamics 365 Contact Center — Design only; do not save, send or place a call. An existing omnichannel queue is required.

#### Tell waiting callers their position and expected wait in Dynamics 365 Contact Center (20.20.030.050.040)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/average-wait-time
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-automated-message
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/show-queue

Service administrators maintain the messages that explain queue position and expected waiting to callers. The content should make the waiting experience understandable. Review distinguishes an estimate from a guaranteed response commitment. The outcome is a communication approach aligned with how the voice queue is operated. Routing administrators review these decisions when demand, representative capability or queue organization changes. Requests within the same queue can have different priorities, skill needs and response expectations.

Questions to ask include what waiting information callers need and how uncertainty in wait estimates is communicated? Listen for indicators such as misleading wait promises, inconsistent queue announcements and callers unable to understand their options.

Test cases:

- `20.20.030.050.040.010` Turn on customer wait time for a channel in Dynamics 365 Contact Center — Prerequisite: a workstream with the channel. Design only; do not save.
- `20.20.030.050.040.020` Review the wait time messages for callers in Dynamics 365 Contact Center — The automated messages Customer's position in queue, Customer is next in line and Average wait time for customers: Minutes must be available for review. The average wait time message applies to live chat and voice only. Design only; do not save.

### Configure and validate intelligent skill-finder models in Dynamics 365 Contact Center (20.20.030.060)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/set-up-isf-model

In Dynamics 365 Contact Center, routing designers prepare and assess a skill-finder model against representative requests. They compare proposed matches with the expertise needed for the work before relying on the model in service design. The outcome is a maintainable routing policy, separate from the assignment of any particular live request.

#### Build an intelligent skill finder model in Dynamics 365 Contact Center (20.20.030.060.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/model-tables-as-skills-ur
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/set-up-isf-model

Routing designers prepare an intelligent skill-finder model to relate requests to relevant skills. The design depends on the service categories and examples used to represent the work. Review considers whether those examples reflect the requests the team receives. The outcome is a model candidate for assessment rather than proof of correct skill prediction. Routing administrators review these decisions when demand, representative capability or queue organization changes. Requests within the same queue can have different priorities, skill needs and response expectations.

Questions to ask include which request examples represent the service and who owns the skill definitions they reference? Listen for indicators such as unrepresentative examples, overlapping skills and predictions that cannot be explained operationally.

Test cases:

- `20.20.030.060.010.010` Design a skill finder model with training data in Dynamics 365 Contact Center — Prerequisites: AI Builder preview models are enabled and AI Builder is available in the region. Design only; do not save.
- `20.20.030.060.010.020` Design approving, training and publishing a skill finder model in Dynamics 365 Contact Center — Prerequisite: training data is loaded. Design only; do not publish.

#### Test a skill finder model in Dynamics 365 Contact Center (20.20.030.060.020)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/model-tables-as-skills-ur
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/set-up-isf-model
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/setup-skills-assign-agents

Routing designers assess a skill-finder model against representative requests. They compare proposed skill matches with the expertise the service team considers appropriate. Disagreements identify coverage or interpretation issues for review. The outcome informs model refinement without treating a small successful sample as universal accuracy. Routing administrators review these decisions when demand, representative capability or queue organization changes. Requests within the same queue can have different priorities, skill needs and response expectations.

Questions to ask include which examples challenge the model and how disagreements with operational experts are resolved? Listen for indicators such as poor matches on unusual requests and confidence in results based only on familiar examples.

Test cases:

- `20.20.030.060.020.010` Run a quick test of a skill finder model in Dynamics 365 Contact Center — Prerequisite: the model exists in the environment.

### Configure customer-record matching for contact intake in Dynamics 365 Contact Center (20.20.030.070)

- Work item type: Scenario
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/extend/enable-fields-identify-customers
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/record-identification-rule

In Dynamics 365 Contact Center, service administrators review how an incoming interaction is associated with a customer record. The design addresses ambiguous or missing matches without treating recognition as proof of authenticated identity. The outcome is a maintainable routing policy, separate from the assignment of any particular live request.

#### Review how a workstream identifies the customer record in Dynamics 365 Contact Center (20.20.030.070.010)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

Service administrators review how a workstream identifies a customer record during intake. Matching is considered in relation to the available contact details and request context. Ambiguous or absent matches need an understood handling approach. The outcome supports record association without equating a match with authenticated identity. Routing administrators review these decisions when demand, representative capability or queue organization changes. Requests within the same queue can have different priorities, skill needs and response expectations.

Questions to ask include which information is used to identify a customer and how duplicate or missing matches are handled? Listen for indicators such as incorrect customer associations, duplicate contacts and matching treated as proof of identity.

Test cases:

- `20.20.030.070.010.010` View the record identification rule of a voice workstream in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. The Contact center voice workstream must exist.

### Configure intent discovery and classification improvement in Dynamics 365 Contact Center (20.20.030.080)

- Work item type: Scenario
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/enable-intent-for-service-reps
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/manage-customer-intent-agent
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/overview-customer-intent-agent
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/set-up-intent-agent
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/set-up-voice-agents-to-use-intents
https://learn.microsoft.com/en-us/dynamics365/contact-center/use/bot-intent-historical
https://learn.microsoft.com/en-us/dynamics365/contact-center/use/realtime-intent-group-report
https://learn.microsoft.com/en-us/dynamics365/contact-center/use/use-intent-suggestions
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-intent-driven-routing

In Dynamics 365 Contact Center, service analysts use unresolved conversations to identify candidate intent and classification improvements. Findings are reviewed against existing categories before they are treated as changes to the routing policy. The outcome is a maintainable routing policy, separate from the assignment of any particular live request.

#### Configure intent discovery from unresolved conversations in Dynamics 365 Contact Center (20.20.030.080.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/manage-customer-intent-agent
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/overview-customer-intent-agent

Service analysts configure the use of unresolved conversations in intent discovery. Review considers which conversations represent an unmet customer need rather than an unrelated failure. Candidate intents are compared with the categories already maintained by the service. The outcome informs classification improvement without automatically approving a new routing policy. Routing administrators review these decisions when demand, representative capability or queue organization changes. Requests within the same queue can have different priorities, skill needs and response expectations.

Questions to ask include how unresolved conversations are selected and who decides whether a candidate intent is useful? Listen for indicators such as duplicate intents, noisy source conversations and new categories with no operational owner.

Test cases:

- `20.20.030.080.010.010` Design an intent discovery setup for a line of business in Dynamics 365 Contact Center — Prerequisites: pay-as-you-go plan, Intent Manager role and CSR Manager role. Design only; do not save.
- `20.20.030.080.010.020` Review an intent discovery simulation in Dynamics 365 Contact Center — Prerequisite: a simulation was run with Test. Design only; do not add to schedule.

### Create case routing rules in Dynamics 365 Customer Service (20.20.030.100)

- Work item type: Scenario
- Type: Setup
- Status: 30 - Updated
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/use/customer-service-hub-user-guide-case-queues-and-routing

In Dynamics 365 Customer Service, service designers maintain the rules intended to direct cases to suitable handling destinations. They consider case context, responsibility and exceptional situations as part of a coherent routing design. The outcome is a maintainable routing policy, separate from the assignment of any particular live request.

### Create channel routing rules (phone, email, chat, etc.) in Dynamics 365 Customer Service (20.20.030.200)

- Work item type: Scenario
- Type: Setup
- Status: 30 - Updated
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-routing-for-email-records

In Dynamics 365 Customer Service, service designers define how requests arriving through different channels enter the intended service path. They distinguish a channel entry condition from the expertise or responsibility needed to resolve the issue. The outcome is a maintainable routing policy, separate from the assignment of any particular live request.

### Route conversations by detected intent in Dynamics 365 Contact Center (20.20.030.300)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/dynamics365/customer-service/administer/configure-intent-driven-routing
https://learn.microsoft.com/dynamics365/contact-center/use/overview-ai-agents-copilot-features

Administrators configure intent-driven routing in Dynamics 365 Contact Center so that the customer intent detected in a conversation determines which queue or representative receives it. Conversations reach the representatives best suited to handle them, which helps customers get the right help sooner.

## Define resolution workflows (20.20.040.000)

- Work item type: Process
- Type: Setup
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Functional area: Business process catalog > Contact to resolution
- References: https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/case-to-resolution-introduction

Service owners define reusable workflows, templates and assistance settings for progressing requests toward resolution. They consider investigation stages, workspace context, knowledge access, automation, collaboration, handover and wrap-up. Responsibilities and exceptional paths are made understandable before the workflow is used on individual requests. The outcome is a consistent resolution design without assuming that every request follows an identical sequence.

### Use CAPA processes in Dynamics 365 Supply Chain Management (20.20.040.010)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Setup > Cases > CAPA > Process definition
- Menu item: QMSCAPAProcessDefinition
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/capa-set-up-case-components

In Dynamics 365 Supply Chain Management, quality administrators maintain the reusable process for CAPA investigation and follow-up. The definition relates stages to accountable responsibilities rather than executing corrective or preventive work on a live case. The outcome is a consistent resolution design without assuming that every request follows an identical sequence.

#### Define the CAPA case process (Use CAPA processes in Dynamics 365 Supply Chain Management) (20.20.040.010.010)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Setup > Cases > CAPA > Process definition
- Menu item: QMSCAPAProcessDefinition
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/capa-set-up-case-components

Quality administrators define a reusable process for handling CAPA cases. The process identifies the stages and responsibilities needed for corrective and preventive action work. Review considers how the template relates to the organization's quality procedures. The outcome is a maintained process definition rather than execution of a particular CAPA investigation. Service operations owners maintain reusable settings separately from their use on an individual request. Configuration choices support the information and handoffs that service teams need during resolution.

Questions to ask include which CAPA stages require assigned responsibility and how process changes are controlled? Listen for indicators such as unclear stage ownership, inconsistent quality procedures and templates that do not match actual work.

Test cases:

- `20.20.040.010.010.010` View a None record — The Process definition page under Cases and CAPA must be available in the target environment.

### Configure the representative conversation workspace in Dynamics 365 Contact Center (20.20.040.020)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/active-enh-conv-settings
https://learn.microsoft.com/en-us/dynamics365/contact-center/use/ccw-overview
https://learn.microsoft.com/en-us/dynamics365/contact-center/use/oc-active-conv
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/add-profile-default
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/application-tab-templates
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-automated-message
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/create-agent-experience-profile
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/create-quick-replies
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/enable-oc-disable-csw
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/enable-personal-quick-replies
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/faq-agent-experience-profile
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/notification-templates
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/overview
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/preconfig-auto-message-triggers-async-channels
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/productivity-pane
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/security-roles
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/session-templates
https://learn.microsoft.com/en-us/dynamics365/customer-service/implement/customer-service-workspace-system-requirements
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/create-personal-quick-replies
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/csw-productivity-pane
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/oc-manage-sessions

In Dynamics 365 Contact Center, workspace administrators maintain the session, notification and experience templates used by representatives. They relate those assets to the customer and record context needed during a conversation. The outcome is a consistent resolution design without assuming that every request follows an identical sequence.

#### Create and organize quick replies in Dynamics 365 Contact Center (20.20.040.020.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/create-quick-replies
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/enable-personal-quick-replies
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/create-personal-quick-replies

Service content owners maintain quick replies for recurring customer interactions. Replies need to express approved service information in a reusable form. Organization of the content helps representatives choose an appropriate response. The outcome supports consistent communication without replacing judgment about the customer's circumstances. Service operations owners maintain reusable settings separately from their use on an individual request. Configuration choices support the information and handoffs that service teams need during resolution.

Questions to ask include which responses are reused and how wording is approved, reviewed and retired? Listen for indicators such as outdated replies, duplicate wording and representatives selecting content that does not fit the request.

Test cases:

- `20.20.040.020.010.010` Create a quick reply in Dynamics 365 Contact Center — The Quick replies page must be available, with the title, locale and message text prepared for the new reply. Design only; do not save.
- `20.20.040.020.010.020` Tag quick replies in Dynamics 365 Contact Center — At least two quick replies must exist for tagging. Design only; do not save.
- `20.20.040.020.010.030` Associate a quick reply with a workstream in Dynamics 365 Contact Center — An existing quick reply and a workstream are required for the association. Design only; do not save.

#### Review customer context beside a conversation in Dynamics 365 Contact Center (20.20.040.020.020)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

Workspace designers review the customer context presented alongside a conversation. They identify which information representatives need to understand the request. Review distinguishes useful context from information that distracts from or misrepresents the issue. The outcome informs the design of the conversation workspace. Service operations owners maintain reusable settings separately from their use on an individual request. Configuration choices support the information and handoffs that service teams need during resolution.

Questions to ask include which customer details support resolution and how conflicting context should be recognized? Listen for indicators such as representatives switching repeatedly between records and irrelevant or incorrect context beside conversations.

Test cases:

- `20.20.040.020.020.010` View recent records and activities on a conversation in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. A conversation of the representative with a known customer is required.

#### Review a contact and account in the multisession workspace in Dynamics 365 Contact Center (20.20.040.020.030)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/use/ccw-overview

Service administrators review how contact and account information is presented in a multisession workspace. The review considers the relationship between the person requesting assistance and the organization involved. Representatives need to distinguish those records when interpreting an interaction. The outcome identifies workspace information needs without defining a new account relationship rule. Service operations owners maintain reusable settings separately from their use on an individual request. Configuration choices support the information and handoffs that service teams need during resolution.

Questions to ask include when both contact and account context are needed and how staff distinguish their responsibilities? Listen for indicators such as confusion between a caller and an account and repeated navigation to recover basic relationship context.

Test cases:

- `20.20.040.020.030.010` View a contact's general information and related records in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing contact is required.
- `20.20.040.020.030.020` View an account's information and related records in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing account is required.

#### Review a record in the multisession workspace in Dynamics 365 Contact Center (20.20.040.020.040)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/use/ccw-overview

Workspace designers inspect how a business record is available within a conversation session. The review considers the information needed while a representative handles the interaction. Record context is related to the active request rather than assumed to be relevant because a tab is open. The outcome informs workspace usability and context design. Service operations owners maintain reusable settings separately from their use on an individual request. Configuration choices support the information and handoffs that service teams need during resolution.

Questions to ask include which records representatives need during a session and how incorrect context is recognized? Listen for indicators such as frequent context switching, stale record views and unrelated records mistaken for the active request.

Test cases:

- `20.20.040.020.040.010` View the record details and status in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing record is required.

#### Create a session template in Dynamics 365 Contact Center (20.20.040.020.050)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/create-workstreams
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/session-templates

Service administrators define a reusable session template for representative work. The template describes the workspace arrangement intended for a type of interaction. Review considers which information should accompany the conversation. The result is a maintained configuration asset rather than an individual live session. Service operations owners maintain reusable settings separately from their use on an individual request. Configuration choices support the information and handoffs that service teams need during resolution.

Questions to ask include which interaction types need different session experiences and who maintains their templates? Listen for indicators such as too many similar templates, missing context and workspace layouts that no longer fit the service.

Test cases:

- `20.20.040.020.050.010` Design a custom chat session template in Dynamics 365 Contact Center — Prerequisite: out-of-the-box templates cannot be customized, so a new one is needed. Design only; do not save.
- `20.20.040.020.050.020` Design additional application tabs for a session template in Dynamics 365 Contact Center — Prerequisite: the session template is saved and application tab templates exist. Design only; do not save.

#### Apply a session template to a workstream in Dynamics 365 Contact Center (20.20.040.020.060)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/create-workstreams
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/session-templates

A service administrator associates a session template with the workstream it is intended to support. The choice relates the incoming work to an appropriate representative experience. Review compares the template's purpose with the workstream's service context. The outcome is an explicit configuration relationship rather than an assumption that a template applies everywhere. Service operations owners maintain reusable settings separately from their use on an individual request. Configuration choices support the information and handoffs that service teams need during resolution.

Questions to ask include how templates are selected for workstreams and how unintended associations are found? Listen for indicators such as inappropriate layouts on particular channels and template changes affecting unexpected workstreams.

Test cases:

- `20.20.040.020.060.010` Design association of a session template with a workstream in Dynamics 365 Contact Center — Prerequisite: the session template exists. Design only; do not save.

#### Assign experience profiles and app tabs to representative roles in Dynamics 365 Contact Center (20.20.040.020.070)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/add-profile-default
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/create-agent-experience-profile
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/faq-agent-experience-profile
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/overview
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/security-roles

Workspace administrators relate experience profiles and application tabs to representative roles. The design considers the information each type of representative needs. Experience design is distinct from granting authority to business data. The outcome supports a relevant workspace without assuming that a visible tab establishes permission to its contents. Service operations owners maintain reusable settings separately from their use on an individual request. Configuration choices support the information and handoffs that service teams need during resolution.

Questions to ask include which roles need different experiences and who coordinates workspace design with access governance? Listen for indicators such as overloaded workspaces, irrelevant tabs and experience assignment confused with data authorization.

Test cases:

- `20.20.040.020.070.010` Create an experience profile in Dynamics 365 Contact Center — Prerequisite: the App Profile Manager Administrator role and the Basic User role. Design only; do not save.
- `20.20.040.020.070.020` Map a security role and rank to an experience profile in Dynamics 365 Contact Center — Prerequisite: a custom profile; out-of-the-box profiles cannot take roles or rank, and team membership based assignment is not allowed. Design only; do not save.
- `20.20.040.020.070.030` Configure the application tabs and productivity pane of a profile in Dynamics 365 Contact Center — A custom profile and its linked entity session template are required for the application tabs. Design only; do not save.
- `20.20.040.020.070.040` Verify the experience profile assigned to a user in Dynamics 365 Contact Center — Prerequisite: profiles and role mappings exist.

#### Review the customer and record cards shown with a conversation in Dynamics 365 Contact Center (20.20.040.020.080)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/use/oc-active-conv

Workspace designers review the customer and record cards shown with conversations. The cards summarize information that representatives use to orient themselves. Review considers whether the summary reflects the intended customer and request. The outcome identifies context presentation needs without treating a compact card as a complete record. Service operations owners maintain reusable settings separately from their use on an individual request. Configuration choices support the information and handoffs that service teams need during resolution.

Questions to ask include which card details influence assistance and how staff recognize missing or inconsistent summaries? Listen for indicators such as misleading summaries, incorrect customer cards and representatives relying on incomplete context.

Test cases:

- `20.20.040.020.080.010` View the contact card form used with a conversation in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. The signed-in user must be able to open the table designer in the target environment.
- `20.20.040.020.080.020` View the record card form used with a conversation in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. The signed-in user must be able to open the table designer in the target environment.

#### Create and maintain conversation notification templates in Dynamics 365 Contact Center (20.20.040.020.090)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Menu path: Support experience > Workspaces > Notifications
- Menu item: &pagetype=entityrecord&etn=msdyn_omnichannelconfiguration&id=d4d91600-6f21-467b-81fe-6757a2791fa1&formid=314f315e-ec03-464c-979c-24f63726d794
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/create-workstreams
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/enable-sound-notifications
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/notification-templates
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/oc-notifications

Service administrators maintain reusable conversation notification templates. Notifications need to communicate what representatives require when work is offered. Review considers wording and presentation in relation to the interaction being offered. The outcome is maintained notification content rather than a decision to accept an individual conversation. Service operations owners maintain reusable settings separately from their use on an individual request. Configuration choices support the information and handoffs that service teams need during resolution.

Questions to ask include what representatives must understand from a notification and who approves template changes? Listen for indicators such as ambiguous notifications, inconsistent wording and important request context missing from offers.

Test cases:

- `20.20.040.020.090.010` View the notification templates grid in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. The signed-in user must be able to open the Notifications page.
- `20.20.040.020.090.020` Open a notification template to review its timeout and title in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. At least one notification template exists.
- `20.20.040.020.090.030` Design a notification template in Dynamics 365 Contact Center — Prerequisite: out-of-the-box templates cannot be customized. Design only; do not save.
- `20.20.040.020.090.040` Design notification fields for a template in Dynamics 365 Contact Center — Prerequisite: the template is saved. Design only; do not save.

#### Configure missed notification, agent reject and sound settings in Dynamics 365 Contact Center (20.20.040.020.100)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Menu path: Support experience > Workspaces > Notifications
- Menu item: &pagetype=entityrecord&etn=msdyn_omnichannelconfiguration&id=d4d91600-6f21-467b-81fe-6757a2791fa1&formid=314f315e-ec03-464c-979c-24f63726d794
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/enable-agent-reject-notifications
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/enable-sound-notifications
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/manage-missed-notifications
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/notification-templates

Service administrators review the settings associated with missed notifications, rejected offers and notification sounds. These choices affect how representatives notice and respond to offered work. Review considers working conditions and the operational meaning of an unanswered offer. The outcome aligns notification behavior with service policy without assuming a particular reassignment result. Service operations owners maintain reusable settings separately from their use on an individual request. Configuration choices support the information and handoffs that service teams need during resolution.

Questions to ask include how missed and rejected offers are interpreted and which notification cues staff need? Listen for indicators such as unnoticed work offers, unclear reject behavior and sound settings unsuitable for the working environment.

Test cases:

- `20.20.040.020.100.010` View the missed notification, agent reject and sound settings in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. The signed-in user must be able to open the Notifications page.

#### Assign and review notification templates for workstreams in Dynamics 365 Contact Center (20.20.040.020.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/create-workstreams
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/notification-templates

A service administrator reviews the notification template associated with a workstream. The association should reflect the type of work representatives receive. Review considers whether the selected template is current and appropriate for that workstream. The outcome identifies configuration changes separately from the wording maintained within the template. Service operations owners maintain reusable settings separately from their use on an individual request. Configuration choices support the information and handoffs that service teams need during resolution.

Questions to ask include how template associations are approved and how changes are checked across workstreams? Listen for indicators such as outdated associations and representatives receiving notifications intended for another service.

Test cases:

- `20.20.040.020.110.010` View the notification template assignments of a workstream in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. The Contact center voice workstream must exist.
- `20.20.040.020.110.020` Design association of notification templates with a workstream in Dynamics 365 Contact Center — Prerequisite: notification templates exist. Design only; do not save.

### Configure knowledge search and self-service in Dynamics 365 Contact Center (20.20.040.030)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/add-knowledge-base-search-control-forms
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/add-search-provider
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-knowledge-article-origin-allow-list
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-knowledge-search-control-productivity-pane
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/enable-knowledge-article-search-filters
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/enable-knowledge-search-insights
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/int-data-mapping
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/set-up-knowledge-management-embedded-knowledge-search
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/filter-articles
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/knowledge-base-search-methods
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/knowledge-search-analytics-cs
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/search-knowledge-articles-csh
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/search-operators

In Dynamics 365 Contact Center, knowledge administrators maintain search sources, filters and customer self-service settings. The design supports relevant guidance while distinguishing search availability from content accuracy or editorial approval. The outcome is a consistent resolution design without assuming that every request follows an identical sequence.

#### Configure external knowledge search parameters (20.20.040.030.010)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Contact Center
- Menu path: Support experience > Knowledge > External search parameters
- Menu item: &pagetype=entitylist&etn=msdyn_kmfederatedsearchconfig&viewid=6533a954-aae4-4a15-be2e-5bfe28d7b646&viewType=1039
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/add-knowledge-base-search-control-forms
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-knowledge-search-control-productivity-pane
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/enable-knowledge-article-search-filters
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/enable-knowledge-search-insights
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/set-up-knowledge-management-embedded-knowledge-search
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/set-up-search-providers
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/knowledge-base-search-methods
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/knowledge-search-analytics-cs
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/search-knowledge-articles-csh
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/search-operators

Knowledge administrators maintain the parameters used for external knowledge search. The design considers which external content is relevant to support questions. Search configuration is distinguished from endorsement of every returned result. The outcome supports access to useful knowledge while preserving responsibility for source quality. Service operations owners maintain reusable settings separately from their use on an individual request. Configuration choices support the information and handoffs that service teams need during resolution.

Questions to ask include which external sources are appropriate and how their search behavior is reviewed? Listen for indicators such as irrelevant results, obsolete source settings and external content treated as automatically approved.

#### Configure knowledge search filters (20.20.040.030.020)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Contact Center
- Menu path: Support experience > Knowledge > Filters
- Menu item: &pagetype=control&controlName=MscrmControls.ModernAdmin.KnowledgeSettingControl&data=%7B"settingType"%3A"filters"%7D
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/add-knowledge-base-search-control-forms
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-knowledge-search-control-productivity-pane
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/enable-knowledge-article-search-filters
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/enable-knowledge-search-insights
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/set-up-knowledge-management-embedded-knowledge-search
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/knowledge-base-search-methods
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/knowledge-search-analytics-cs
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/search-knowledge-articles-csh
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/search-operators

Knowledge administrators configure the filters used to narrow knowledge searches. Filters express useful distinctions such as audience or subject when those distinctions exist in the source. Review considers whether the filtering approach helps users find suitable content. The outcome balances relevance against the risk of excluding needed articles. Service operations owners maintain reusable settings separately from their use on an individual request. Configuration choices support the information and handoffs that service teams need during resolution.

Questions to ask include which distinctions users need and how overly restrictive search results are recognized? Listen for indicators such as empty searches, hidden relevant articles and inconsistent use of content classifications.

#### Configure integrated knowledge search providers (20.20.040.030.030)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Contact Center
- Menu path: Support experience > Knowledge > Integration search providers
- Menu item: &pagetype=control&controlName=MscrmControls.ModernAdmin.KnowledgeSettingControl&data=%7B"settingType"%3A"unifiedsearch"%7D
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/add-search-provider
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/set-up-search-providers

Knowledge administrators maintain the providers connected to integrated knowledge search. Each provider has a defined content purpose and an accountable owner. Review considers how its information complements the service's other knowledge sources. The outcome supports a coherent search experience without assuming identical behavior across providers. Service operations owners maintain reusable settings separately from their use on an individual request. Configuration choices support the information and handoffs that service teams need during resolution.

Questions to ask include which providers are needed and how duplicated or conflicting results are handled? Listen for indicators such as unowned sources, repeated results and differing versions of the same guidance.

#### Configure the customer knowledge portal (20.20.040.030.040)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Contact Center
- Menu path: Support experience > Knowledge > Portal
- Menu item: &pagetype=control&controlName=MscrmControls.ModernAdmin.KnowledgeSettingControl&data=%7B"settingType"%3A"portals"%7D
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/set-up-knowledge-management-embedded-knowledge-search

Knowledge and self-service owners configure the customer-facing knowledge experience. They consider which guidance is appropriate for customers rather than only internal staff. Review distinguishes content availability from the process used to maintain and approve that content. The outcome supports self-service within the intended knowledge boundaries. Service operations owners maintain reusable settings separately from their use on an individual request. Configuration choices support the information and handoffs that service teams need during resolution.

Questions to ask include which customers and topics the portal serves and how unsuitable content is kept out of the experience? Listen for indicators such as internal guidance exposed to the wrong audience and customers unable to find current answers.

#### Configure knowledge record types (20.20.040.030.050)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Contact Center
- Menu path: Support experience > Knowledge > Record types
- Menu item: &pagetype=control&controlName=MscrmControls.ModernAdmin.KnowledgeSettingControl&data=%7B"settingType"%3A"recordtypes"%7D
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/set-up-knowledge-management-embedded-knowledge-search

Knowledge administrators define the record types considered by the knowledge experience. The design distinguishes the kinds of content users are expected to find. Review considers the relationship between the source records and the service questions they support. The outcome gives knowledge maintenance and search a shared content model. Service operations owners maintain reusable settings separately from their use on an individual request. Configuration choices support the information and handoffs that service teams need during resolution.

Questions to ask include which record types contribute knowledge and how their ownership and use differ? Listen for indicators such as unrelated records included in search and confusion about which source contains the maintained answer.

### Configure support automation and handover workflows in Dynamics 365 Contact Center (20.20.040.040)

- Work item type: Scenario
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/ai-agents-security-faqs
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/autonomous-agents-overview
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/bot-scenario-configure
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/configure-fallback-actions-ivr-agent
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/create-rollout-plans
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/transfer-to-agents
https://learn.microsoft.com/en-us/dynamics365/contact-center/extend/build-your-azure-agent
https://learn.microsoft.com/en-us/dynamics365/contact-center/implement/faq-rai-ai-agents
https://learn.microsoft.com/en-us/dynamics365/contact-center/implement/natural-language-ai-faq
https://learn.microsoft.com/en-us/dynamics365/contact-center/use/overview-ai-agents-copilot-features
https://learn.microsoft.com/en-us/dynamics365/contact-center/use/workforce-management-credit-estimation
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-agent-feed
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-bot-azure
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-bot-best-practices
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-bot-virtual-agent
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/context-variables-for-bot
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/manage-your-bots
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/overview-bots

In Dynamics 365 Contact Center, service designers establish the boundaries of automated assistance and its handover to people or connected processes. They consider interpretation, unresolved requests and responsibility for incomplete downstream actions. The outcome is a consistent resolution design without assuming that every request follows an identical sequence.

#### Review how an AI agent transfers a caller to a representative (20.20.040.040.010)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/ai-agents-security-faqs
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/transfer-to-agents
https://learn.microsoft.com/en-us/dynamics365/contact-center/implement/faq-rai-ai-agents
https://learn.microsoft.com/en-us/dynamics365/contact-center/implement/natural-language-ai-faq
https://learn.microsoft.com/en-us/dynamics365/contact-center/use/overview-ai-agents-copilot-features

Service designers review the handover from an AI agent to a representative. The design considers when human assistance is needed and what context should accompany the caller. A transfer is distinguished from confirmation that the receiving team has resolved the issue. The outcome informs the maintained handover policy. Service operations owners maintain reusable settings separately from their use on an individual request. Configuration choices support the information and handoffs that service teams need during resolution.

Questions to ask include which situations require a representative and what information must survive the handover? Listen for indicators such as customers repeating their request, transfers without context and unclear ownership after automation ends.

Test cases:

- `20.20.040.040.010.010` View the Escalate topic of the voice agent in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. The signed-in user must be able to read the voice agent.

#### Review how an AI agent interprets and routes a customer request (20.20.040.040.020)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/ai-agents-security-faqs
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/transfer-to-agents
https://learn.microsoft.com/en-us/dynamics365/contact-center/extend/build-your-azure-agent
https://learn.microsoft.com/en-us/dynamics365/contact-center/implement/faq-rai-ai-agents
https://learn.microsoft.com/en-us/dynamics365/contact-center/implement/natural-language-ai-faq
https://learn.microsoft.com/en-us/dynamics365/contact-center/use/overview-ai-agents-copilot-features

Service designers review how an AI agent interprets a request and chooses an assistance path. The review distinguishes a candidate interpretation from a confirmed customer intention. Ambiguous requests need an understood route to clarification or human assistance. The outcome informs automation design without implying unrestricted authority to act. Service operations owners maintain reusable settings separately from their use on an individual request. Configuration choices support the information and handoffs that service teams need during resolution.

Questions to ask include how ambiguous intentions are clarified and who approves the request categories used by automation? Listen for indicators such as confident but incorrect routing and unsupported requests forced into an existing category.

Test cases:

- `20.20.040.040.020.010` View the topics that route a caller request in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. The signed-in user must be able to read the Contact Center voice agent.
- `20.20.040.040.020.020` View how ambiguous or unrecognized requests are handled in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. The signed-in user must be able to read the Contact Center voice agent.

#### Review the automated flows that complete requests through connected systems (20.20.040.040.030)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

Automation owners review the flows used to complete requests through connected systems. The review relates each flow to a defined service purpose and business owner. It distinguishes access to a connector from authorization to perform a business transaction. The outcome identifies the intended handoffs and exception responsibilities. Service operations owners maintain reusable settings separately from their use on an individual request. Configuration choices support the information and handoffs that service teams need during resolution.

Questions to ask include which requests may invoke a flow and who handles a failed or incomplete downstream action? Listen for indicators such as unclear transaction ownership, repeated actions and customers promised outcomes not confirmed by the connected system.

Test cases:

- `20.20.040.040.030.010` View the state of the flows an agent can call in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. The signed-in user must be able to read cloud flows in the environment.

### Configure consultation and supervisor intervention controls in Dynamics 365 Contact Center (20.20.040.050)

- Work item type: Scenario
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/set-up-consult-ai-agents
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/enable-transfer-consult
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-consult-microsoft-teams-user
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/voice-channel-transfer-consult

In Dynamics 365 Contact Center, service administrators define the consultation, transfer and supervisory intervention options intended for conversation handling. They distinguish seeking assistance from transferring ownership or ending an interaction. The outcome is a consistent resolution design without assuming that every request follows an identical sequence.

#### Configure consult and transfer options in Dynamics 365 Contact Center (20.20.040.050.010)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/enable-transfer-consult
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/voice-channel-transfer-consult

Service administrators maintain the consultation and transfer options intended for representatives. The design distinguishes seeking assistance from handing responsibility to another recipient. Review considers the destinations and context needed for each handoff. The outcome supports collaboration without assuming all transfers preserve the same session details. Service operations owners maintain reusable settings separately from their use on an individual request. Configuration choices support the information and handoffs that service teams need during resolution.

Questions to ask include when consultation or transfer is appropriate and who remains responsible during each? Listen for indicators such as customers transferred unnecessarily and uncertainty about ownership while an expert is consulted.

Test cases:

- `20.20.040.050.010.010` View the consult settings in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. Administrator access is required.

#### Configure supervisor monitor, assign, force close and transfer in Dynamics 365 Contact Center (20.20.040.050.020)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/enable-transfer-consult

Service administrators review the supervisor intervention options used during active conversations. The design considers monitoring, assignment, closure and transfer as different operational decisions. Review relates those choices to supervisory responsibilities. The outcome documents intended control boundaries without claiming a particular security role grants them. Service operations owners maintain reusable settings separately from their use on an individual request. Configuration choices support the information and handoffs that service teams need during resolution.

Questions to ask include which interventions supervisors need and how exceptional use is reviewed? Listen for indicators such as unnecessary intervention, unclear closure authority and supervisory actions with no accountable owner.

Test cases:

- `20.20.040.050.020.010` View the supervisor intervention settings in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. Administrator access is required.

### Configure knowledge authoring and drafting in Dynamics 365 Contact Center (20.20.040.060)

- Work item type: Scenario
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/admin-km-agent
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/integrate-km-with-pva
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/admin-km-agent-insights
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/admin-km-agent-review
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/set-knowledge-article-authoring-language

In Dynamics 365 Contact Center, knowledge administrators maintain reusable article categories, creation settings and conversation-based drafting arrangements. Generated or imported draft content remains distinct from reviewed and published guidance. The outcome is a consistent resolution design without assuming that every request follows an identical sequence.

#### Configure knowledge article categories (20.20.040.060.010)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Contact Center
- Menu path: Support experience > Knowledge > Categories
- Menu item: &pagetype=entitylist&etn=category&viewid=d9f3c7f5-7e80-4dce-b889-4d46e9ce9931&viewType=1039
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/use/admin-km-agent-review
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/set-knowledge-article-authoring-language

Knowledge administrators maintain the categories used to organize knowledge articles. Categories should help authors and readers distinguish relevant subjects. Review considers consistency with the way support work is described. The outcome is a maintained classification structure rather than the categorization of one article. Service operations owners maintain reusable settings separately from their use on an individual request. Configuration choices support the information and handoffs that service teams need during resolution.

Questions to ask include how categories are proposed and retired and how overlapping subjects are handled? Listen for indicators such as duplicate categories, outdated taxonomies and authors unable to choose a meaningful subject.

#### Configure knowledge creation settings (20.20.040.060.020)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Contact Center
- Menu path: Support experience > Knowledge > Knowledge creation
- Menu item: &pagetype=control&controlName=MscrmControls.ModernAdmin.KnowledgeSettingControl&data=%7B"settingType"%3A"knowledgecreationfromknowledge"%7D
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/use/admin-km-agent-review

Knowledge administrators maintain the settings used when authors create knowledge content. The design considers how authoring supports the organization's review and publication practices. Settings are distinguished from the editorial decisions made for a particular article. The outcome provides reusable authoring policy without asserting unsupported approval automation. Service operations owners maintain reusable settings separately from their use on an individual request. Configuration choices support the information and handoffs that service teams need during resolution.

Questions to ask include which authoring defaults are needed and how content responsibilities are reflected in the setup? Listen for indicators such as inconsistent article creation and settings that do not match the knowledge review process.

#### Configure knowledge drafting from conversations in Dynamics 365 Contact Center (20.20.040.060.030)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/admin-km-agent
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/overview-knowledge-management

Knowledge and service owners configure the use of conversations as input to knowledge drafting. They consider which resolved interactions contain reusable guidance. Draft generation is distinguished from editorial approval and publication. The outcome supports content creation while retaining responsibility for accuracy and appropriate reuse of conversation information. Service operations owners maintain reusable settings separately from their use on an individual request. Configuration choices support the information and handoffs that service teams need during resolution.

Questions to ask include which conversations may inform drafts and who reviews accuracy and sensitive content? Listen for indicators such as unreviewed drafts treated as published guidance and personal details carried into reusable articles.

Test cases:

- `20.20.040.060.030.010` Design real-time knowledge creation rules for conversations in Dynamics 365 Contact Center — Prerequisites: knowledge management configured, pay-as-you-go set up, connection references ready. Design only; do not save.
- `20.20.040.060.030.020` Review knowledge drafting prerequisites in Dynamics 365 Contact Center — The knowledge drafting setup includes Connection References, Power Automate Flows and the Copilot Studio Agent. Design only; do not publish.

### Configure Copilot assistance and conversation wrap-up in Dynamics 365 Contact Center (20.20.040.070)

- Work item type: Scenario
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

In Dynamics 365 Contact Center, service administrators maintain conversation-summary settings that support handover and wrap-up. They identify how representatives should assess important details rather than treating generated summaries as authoritative records. The outcome is a consistent resolution design without assuming that every request follows an identical sequence.

#### Configure conversation summary settings in Dynamics 365 Contact Center (20.20.040.070.010)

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
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/enable-self-service-settings
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/oc-customer-summary
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/oc-view-customer-summary-incoming-conversation-request

Service administrators maintain settings for conversation summaries. The design considers what representatives need at handover or wrap-up. A generated summary is treated as a draft representation of the interaction rather than an authoritative resolution record. The outcome supports consistent context while preserving the need to check important details. Service operations owners maintain reusable settings separately from their use on an individual request. Configuration choices support the information and handoffs that service teams need during resolution.

Questions to ask include who uses summaries and how missing, inaccurate or sensitive details are handled? Listen for indicators such as summaries contradicting the conversation and important commitments omitted from wrap-up.

Test cases:

- `20.20.040.070.010.010` View the conversation summary settings in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. Administrator access to the summary settings is required.
- `20.20.040.070.010.020` View the conversation summary settings in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. The conversation summary settings must be available to the signed-in administrator.
- `20.20.040.070.010.030` Update when conversation summaries are generated in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. Updating requires separate execution approval and a non-production environment.

### Configure post-support survey workflows in Dynamics 365 Contact Center (20.20.040.080)

- Work item type: Scenario
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/configure-surveys
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/migrate-survey-agents
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-post-conversation-survey
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-pre-chat-survey
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-survey
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/cs-share-feedback
https://learn.microsoft.com/en-us/dynamics365/sales/teams-integration/share-feedback-d365-app

In Dynamics 365 Contact Center, feedback owners maintain the topics and flow of post-support surveys. The configuration reflects the service questions the organization wants to investigate, not a predetermined customer response. The outcome is a consistent resolution design without assuming that every request follows an identical sequence.

#### Configure the post-support survey agent topics in Dynamics 365 Contact Center (20.20.040.080.010)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Menu path: Customer support > Customer experience > Customer feedback (Preview)
- Menu item: &pagetype=control&controlName=MscrmControls.ModernAdmin.MCSSurveyControl&data=%7B"settingType"%3A"mcscustomerfeedback"%7D
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-post-conversation-survey
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-survey

Service feedback owners maintain the topics used by a post-support survey agent. Topics should reflect the aspects of service the organization wants to understand. Review distinguishes collecting feedback from deciding what operational change to make. The outcome is a maintained survey design linked to a clear feedback purpose. Service operations owners maintain reusable settings separately from their use on an individual request. Configuration choices support the information and handoffs that service teams need during resolution.

Questions to ask include which service experiences the survey should explore and who owns changes to its topics? Listen for indicators such as leading questions, duplicated topics and feedback collected without a responsible reviewing team.

Test cases:

- `20.20.040.080.010.010` View the customer feedback survey settings in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. The Customer feedback (Preview) settings page must be available to the signed-in administrator.
- `20.20.040.080.010.020` Update the post-support survey trigger in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. Updating requires separate execution approval and a non-production environment; turning on the record-resolved survey flow contacts customers.

### Define the business process flow for cases in Dynamics 365 Customer Service (20.20.040.100)

- Work item type: Scenario
- Type: Setup
- Status: 30 - Updated
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/case-to-resolution-overview

In Dynamics 365 Customer Service, service designers define the business stages that guide case handling. They relate stages to the responsibilities and information needed for progress without assuming every case follows the same exceptional path. The outcome is a consistent resolution design without assuming that every request follows an identical sequence.

### Use case processes in Dynamics 365 Supply Chain Management (20.20.040.200)

- Work item type: Scenario
- Type: Setup
- Status: 30 - Updated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Setup > Cases > Case processes
- Menu item: CaseProcessDefinition
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/plan-case-management
https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/capa-set-up-case-components

In Dynamics 365 Supply Chain Management, case administrators maintain process templates and assigned responsibilities for Supply Chain Management case work. They review the reusable definition separately from progress on an individual case. The outcome is a consistent resolution design without assuming that every request follows an identical sequence.

#### Define the case process (Use case processes in Dynamics 365 Supply Chain Management) (20.20.040.200.100)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Setup > Cases > Case processes
- Menu item: CaseProcessDefinition
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/plan-case-management
https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/capa-set-up-case-components

Case administrators define a reusable process for Supply Chain Management cases. The process describes the sequence of business responsibilities used to investigate and resolve work. Review considers how the template fits the case categories it is intended to support. The outcome is a process definition separate from running that process on an individual case. Service operations owners maintain reusable settings separately from their use on an individual request. Configuration choices support the information and handoffs that service teams need during resolution.

Questions to ask include which stages and responsibilities vary by case type and how template changes are controlled? Listen for indicators such as templates copied without review and case work that repeatedly bypasses the intended process.

Test cases:

- `20.20.040.200.100.100` Create a Case process record — The Case processes page must be available in the target environment.
- `20.20.040.200.100.200` View a Case process record — An existing record on the Case processes page is required.
- `20.20.040.200.100.300` Update a Case process record — An existing record on the Case processes page is required.
- `20.20.040.200.100.400` Delete a Case process record — An existing record on the Case processes page is required.

#### Review process templates and assigned responsibilities in Dynamics 365 Supply Chain Management (20.20.040.200.200)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Organization administration
- Products: Supply Chain Management
- Menu path: Organization administration > Setup > Activities > Process templates
- Menu item: &mi=Display:HierarchyTemplate
- Functional area: Functional areas > Customer experience > Contact center > Customer service

A case administrator reviews process templates and their assigned responsibilities. The review compares the configured arrangement with the teams that carry out the work. Changes in ownership can reveal a template that is no longer suitable. The outcome identifies maintenance needs before the template is relied upon for further cases. Service operations owners maintain reusable settings separately from their use on an individual request. Configuration choices support the information and handoffs that service teams need during resolution.

Questions to ask include who owns each process stage and how responsibility changes are reflected in templates? Listen for indicators such as unassigned stages, departed owners and templates that describe a different organization.

Test cases:

- `20.20.040.200.200.100` View a process template and its responsibilities — An existing process template with responsibility columns is required for review. The template must remain unchanged.

### Use case workflow in Dynamics 365 Supply Chain Management (20.20.040.300)

- Work item type: Scenario
- Type: Setup
- Status: 60 - Deprecated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Setup > Cases > Case processes
- Menu item: CaseProcessDefinition
- Alt. sequence: 20.20.040.200
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/capa-set-up-case-components

Use case workflow in Dynamics 365 Supply Chain Management provides the automation engine for case processes. Workflows define the sequence of steps, decision points, and approvals required to resolve a case. They can trigger notifications, assign tasks, enforce SLAs, and escalate issues based on configurable rules. Workflows ensure that cases are handled consistently and efficiently, reducing manual intervention and supporting compliance.

#### Define the case process (Use case workflow in Dynamics 365 Supply Chain Management) (20.20.040.300.100)

- Work item type: System process
- Type: Setup
- Status: 60 - Deprecated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Setup > Cases > Case processes
- Menu item: CaseProcessDefinition
- Alt. sequence: 20.20.040.200.100
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/capa-set-up-case-components

On the Case process page, perform the work that backs "Use case workflow in Dynamics 365 Supply Chain Management".

Test cases:

- `20.20.040.300.100.100` Create a Case process record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `20.20.040.300.100.200` View a Case process record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `20.20.040.300.100.300` Update a Case process record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `20.20.040.300.100.400` Delete a Case process record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

## Define service performance measures (20.20.050.000)

- Work item type: Process
- Type: Setup
- Status: 30 - Updated
- Products: Customer Service
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Functional area: Business process catalog > Contact to resolution
- References: https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/case-to-resolution-introduction

Service reporting owners define the measures used to understand demand, handling and outcomes. They agree what each measure means, which population it describes and how it supports an operational or management decision. Live oversight is distinguished from historical performance analysis. The outcome is a common measurement approach rather than a conclusion about current service performance.

### Configure contact-center performance measures and reports in Dynamics 365 Contact Center (20.20.050.010)

- Work item type: Scenario
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/use/workforce-management-use-performance-report

In Dynamics 365 Contact Center, reporting administrators maintain the live measures, filters and historical report pages used by service teams. The design distinguishes operational queue oversight from longer-term performance analysis. The outcome is a common measurement approach rather than a conclusion about current service performance.

#### Review and tune the live queue analytics KPIs and filters in Dynamics 365 Contact Center (20.20.050.010.010)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Menu path: Operations > Insights > Report settings > Omnichannel Real-time analytics
- Menu item: &pagetype=control&controlName=MscrmControls.ModernAdmin.InsightsReportSettingsControl&data=%7B"settingType"%3A"realTimeAnalytics"%7D
- Functional area: Functional areas > Customer experience > Contact center

Service reporting owners review live queue measures and filters. The review relates each measure to a decision supervisors need to make during operations. Filtering choices should make the population being observed understandable. The outcome supports interpretation of current queue conditions without redefining historical performance. Reporting owners agree the meaning of measures before using them to compare outcomes. Historical analysis and live queue oversight address different management decisions.

Questions to ask include which live decisions the measures support and how filter choices affect interpretation? Listen for indicators such as queue comparisons using different populations and staff reacting to measures they interpret differently.

Test cases:

- `20.20.050.010.010.010` View the KPI and filter definitions of the real-time analytics view in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. Custom KPI and filter definitions are required to see rows.
- `20.20.050.010.010.020` Update the enabled state of a real-time analytics KPI in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. Updating requires separate execution approval and a disposable KPI definition; a live supervisor view must not be changed in a test.

#### Choose which historical analytics report pages are shown in Dynamics 365 Contact Center (20.20.050.010.020)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Menu path: Operations > Insights > Report settings > Omnichannel historical analytics
- Menu item: &pagetype=control&controlName=MscrmControls.ModernAdmin.InsightsReportSettingsControl&data=%7B"settingType"%3A"OCHistoricalAnalytics"%7D
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/modern-contact-center-analytics-journey
https://learn.microsoft.com/en-us/dynamics365/contact-center/use/copilot-analytics-report

Reporting administrators select the historical analytics pages intended for service users. The selection reflects the questions those users need to investigate over time. Review distinguishes report availability from agreement on the measures shown. The outcome supports a purposeful analytics experience rather than exposing every report by default. Reporting owners agree the meaning of measures before using them to compare outcomes. Historical analysis and live queue oversight address different management decisions.

Questions to ask include which audiences need each report page and how obsolete or redundant pages are handled? Listen for indicators such as report sprawl, missing management views and historical pages used without a shared interpretation.

Test cases:

- `20.20.050.010.020.010` View the historical analytics report pages and their visibility in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. The historical analytics page settings must be available to the signed-in administrator.
- `20.20.050.010.020.020` Update the visibility of a historical analytics report page in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. Updating requires separate execution approval; the change affects what support leaders see, so use a non-production environment.

### Define KPIs for call center performance in Dynamics 365 Customer Service (20.20.050.100)

- Work item type: Scenario
- Type: Setup
- Status: 30 - Updated
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service

In Dynamics 365 Customer Service, service reporting owners define the measures used to evaluate call-center handling. They agree the meaning and intended use of each measure before drawing comparisons about performance. The outcome is a common measurement approach rather than a conclusion about current service performance.

## Define service availability (20.20.060.000)

- Work item type: Process
- Type: Setup
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Functional area: Business process catalog > Contact to resolution
- References: https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/case-to-resolution-introduction

Service planners define when assistance is offered and how normal hours, holidays and exceptional closures affect availability. The design relates service schedules to the expectations communicated to requesters and the coverage planned for staff. Support calendars are distinct from booking an individual technician or reserving resources for delivery work. The outcome is maintained availability information that can inform service handling and commitments.

### Create operating hours in Dynamics 365 Customer Service (20.20.060.100)

- Work item type: Scenario
- Type: Setup
- Status: 30 - Updated
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/create-operating-hours

In Dynamics 365 Customer Service, service planners maintain calendars and working periods that describe support availability. They consider recurring hours and exceptional non-working periods separately from individual resource bookings. The outcome is maintained availability information that can inform service handling and commitments.

#### Configure customer support holiday calendars (20.20.060.100.020)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Products: Contact Center
- Menu path: Operations > Calendar > Holiday calendar
- Menu item: &pagetype=entitylist&etn=calendar&viewid=06453a1d-9288-4f0e-9351-819d619ecb5f&viewType=1039
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/workforce-management-configure-representative-calendar
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/use-agent-calendar

Service planners maintain holiday calendars that affect support availability. The calendar reflects closures or variations relevant to the support operation. Review considers how holiday arrangements relate to ordinary working hours. The outcome supplies maintained calendar information without promising a particular SLA calculation. Service operations planners maintain calendars as an input to support availability. Calendar policy is distinct from reserving a technician or committing a field-service appointment.

Questions to ask include which holidays affect support and how regional differences or exceptional openings are managed? Listen for indicators such as outdated holiday dates, regional coverage gaps and holidays confused with normal weekly closures.

### Create calendars in Dynamics 365 Supply Chain Management (20.20.060.200)

- Work item type: Scenario
- Type: Setup
- Status: 30 - Updated
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Contact center > Customer service

In Dynamics 365 Supply Chain Management, service planners maintain calendars and working periods that describe support availability. They consider recurring hours and exceptional non-working periods separately from individual resource bookings. The outcome is maintained availability information that can inform service handling and commitments.

### Configure operating hours and closures in Dynamics 365 Contact Center (20.20.060.300)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Menu path: Operations > Calendar > Operating hours
- Menu item: &pagetype=entitylist&etn=msdyn_operatinghour&viewid=af29931d-6ab8-4ddb-96ad-7cf623b30d26&viewType=1039
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/create-operating-hours

In Dynamics 365 Contact Center, service administrators maintain queue operating hours, holiday closures and related customer messages. They consider how normal schedules and emergency arrangements interact without treating a setting as a complete continuity plan. The outcome is maintained availability information that can inform service handling and commitments.

#### Define weekly operating hours for a queue in Dynamics 365 Contact Center (20.20.060.300.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-automated-message
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/create-operating-hours

Service administrators define the weekly operating hours intended for a queue. The schedule describes the recurring periods in which ordinary service is offered. Review considers coverage across the relevant working week and time context. The outcome supports availability planning separately from representative-specific scheduling. Service operations planners maintain calendars as an input to support availability. Calendar policy is distinct from reserving a technician or committing a field-service appointment.

Questions to ask include which weekly periods the queue serves and who approves changes to published hours? Listen for indicators such as gaps between advertised and configured service hours and inconsistent schedules across related queues.

Test cases:

- `20.20.060.300.010.010` Create an operating hours record in Dynamics 365 Contact Center — The Operating Hours section must be available, with a name, start and end times, repeat pattern and time zone prepared for the record. Design only; do not save.
- `20.20.060.300.010.020` Assign operating hours to a queue in Dynamics 365 Contact Center — Prerequisite: an operating hours record. Design only; do not save.

#### Set the closure message outside operating hours in Dynamics 365 Contact Center (20.20.060.300.020)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-automated-message
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/create-operating-hours

Service content owners maintain the message callers receive outside operating hours. The message should explain the service situation and the available next step. Review considers whether the wording matches the actual availability policy. The outcome is a clear closure communication rather than a promise of unattended resolution. Service operations planners maintain calendars as an input to support availability. Calendar policy is distinct from reserving a technician or committing a field-service appointment.

Questions to ask include what customers should be told during closure and who keeps the message aligned with availability? Listen for indicators such as incorrect reopening information and messages directing customers to an unavailable alternative.

Test cases:

- `20.20.060.300.020.010` Edit the out of operating hours message in Dynamics 365 Contact Center — The Out of operating hour message to customer automated message must be available. Design only; do not save.
- `20.20.060.300.020.020` Show the chat widget only during operating hours in Dynamics 365 Contact Center — An existing chat widget on a workstream and an operating hours record are required. Design only; do not save.

#### Add holiday closures in Dynamics 365 Contact Center (20.20.060.300.030)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-automated-message
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/create-operating-hours

Service administrators maintain holiday closures relevant to the contact center. These exceptions are considered alongside the ordinary operating schedule. Review identifies which queues and customer groups are affected by each closure. The outcome supports consistent handling of planned non-working periods. Service operations planners maintain calendars as an input to support availability. Calendar policy is distinct from reserving a technician or committing a field-service appointment.

Questions to ask include who supplies closure dates and how temporary exceptions are checked across queues? Listen for indicators such as missed holidays, duplicate closure entries and inconsistent treatment of the same holiday.

Test cases:

- `20.20.060.300.030.010` Define a holiday on an operating hours record in Dynamics 365 Contact Center — Prerequisite: the record already has weekly hours. Design only; do not save.
- `20.20.060.300.030.020` Review the holiday message for customers in Dynamics 365 Contact Center — The Holiday message to customer automated message must be available for review. Design only; do not save.

#### Check queue and operating hours settings used in emergency mode in Dynamics 365 Contact Center (20.20.060.300.040)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/create-operating-hours

Operations staff review the queue and operating-hour context used during emergency handling. They distinguish routine closure from a temporary disruption requiring special arrangements. Review considers the relationship between the emergency decision and the service's normal schedule. The outcome supports a controlled response without assuming an emergency setting restores service by itself. Service operations planners maintain calendars as an input to support availability. Calendar policy is distinct from reserving a technician or committing a field-service appointment.

Questions to ask include who declares an emergency and how normal handling is restored afterward? Listen for indicators such as emergency arrangements left in place and conflicting closure and disruption messages.

Test cases:

- `20.20.060.300.040.010` View the operating hours on a queue in Dynamics 365 Contact Center — Design only; do not save, send or place a call. An existing omnichannel queue is required.

#### Check the operating hours that define support hours in Dynamics 365 Contact Center (20.20.060.300.050)

- Work item type: System process
- Type: Analytical
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/create-operating-hours

Service planners inspect the operating-hour information used to describe support coverage. The review compares recorded hours with the service promise understood by customers and staff. It identifies differences that need an accountable resolution. The outcome is a clear understanding of coverage rather than an assumption that every queue shares the same schedule. Service operations planners maintain calendars as an input to support availability. Calendar policy is distinct from reserving a technician or committing a field-service appointment.

Questions to ask include which schedule represents the service commitment and how conflicting records are reconciled? Listen for indicators such as multiple versions of support hours and confusion between customer coverage and individual working patterns.

Test cases:

- `20.20.060.300.050.010` View an operating hours record in Dynamics 365 Contact Center — Design only; do not save, send or place a call. An existing operating hours record is required.

## Define service request policies (20.20.070.000)

- Work item type: Process
- Type: Setup
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Functional area: Business process catalog > Contact to resolution
- References: https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/case-to-resolution-introduction

Service policy owners establish the reusable rules that govern request classification, handling and permitted engagement. Policies address the distinctions needed between case types and outcomes as well as appropriate contact and identity boundaries. The design makes ownership and exception decisions understandable to the teams applying the policy. Defining these rules is separate from making a decision about a particular request.

### Verify permission and calling restrictions in Dynamics 365 Contact Center (20.20.070.010)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/proactive-engagement-manage-consent

In Dynamics 365 Contact Center, service staff review contact permission, telephone context and previous attempts before further calling. Contact details and a technically available calling option are not treated as sufficient authorization. Defining these rules is separate from making a decision about a particular request.

#### Check customer permission and phone numbers before a call attempt in Dynamics 365 Contact Center (20.20.070.010.010)

- Work item type: System process
- Type: Governance
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A representative checks the permission and telephone context relevant to a proposed call. The review considers whether the intended number and contact purpose are appropriate. Available contact details are not treated as consent to use them for every purpose. The outcome informs whether the call may proceed under the organization's policy. Contact policy owners define the boundaries within which staff and automated agents may engage customers. A calling option does not by itself establish permission to contact a person or disclose protected information.

Questions to ask include how permission is established for a call and how conflicting or outdated phone details are handled? Listen for indicators such as calls attempted using stale numbers and consent assumed from the existence of a contact record.

Test cases:

- `20.20.070.010.010.010` View a contact's phone permission before a call attempt in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing contact is required.

#### Review earlier phone call attempts for a customer in Dynamics 365 Contact Center (20.20.070.010.020)

- Work item type: System process
- Type: Governance
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A representative reviews earlier telephone attempts before making further contact. The review considers what was attempted and how it relates to the current purpose. Prior activity can inform a decision to continue, defer or seek another permitted approach. The outcome supports coordinated contact without inventing a fixed retry limit. Contact policy owners define the boundaries within which staff and automated agents may engage customers. A calling option does not by itself establish permission to contact a person or disclose protected information.

Questions to ask include which previous attempts matter and how teams coordinate repeated contact? Listen for indicators such as duplicate calls from different teams and customers receiving unexplained repeated attempts.

Test cases:

- `20.20.070.010.020.010` View the My Completed Phone Calls list in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. Completed phone call activities may not exist; the view then shows no rows.

#### Configure calling restrictions and contact frequency limits in Dynamics 365 Contact Center (20.20.070.010.030)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Menu path: Support experience > Productivity > Proactive engagements
- Menu item: &pagetype=control&controlName=MscrmControls.ModernAdmin.ProactiveEngagementControl
- Functional area: Functional areas > Customer experience > Contact center

Policy administrators maintain the intended calling restrictions and contact-frequency boundaries. The design considers the contact purpose and the risk of excessive or inappropriate outreach. Review distinguishes organizational policy from any individual dialing action. The outcome defines a maintainable contact policy without assuming all restrictions are automatically enforced. Contact policy owners define the boundaries within which staff and automated agents may engage customers. A calling option does not by itself establish permission to contact a person or disclose protected information.

Questions to ask include how restrictions are determined and how exceptions or competing contact needs are approved? Listen for indicators such as unowned exceptions, inconsistent retry practices and contact limits understood differently by teams.

Test cases:

- `20.20.070.010.030.010` View a cancellation policy's region and period restrictions in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. A cancellation policy is required.

### Configure governed outbound calling and engagement policies in Dynamics 365 Contact Center (20.20.070.020)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/configure-proactive-engagement
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/configure-proactive-engagement-messaging
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/configure-proactive-engagement-voice
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/overview-proactive-engagement
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/proactive-engagement-best-practices
https://learn.microsoft.com/en-us/dynamics365/contact-center/use/how-proactive-engagement-works
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/proactive-chat

In Dynamics 365 Contact Center, service policy owners define the purpose, channel, caller identity and eligibility boundaries of proactive engagement. They consider sensitivity and service capacity when choosing how people or AI agents may initiate contact. Defining these rules is separate from making a decision about a particular request.

#### Configure the channel type of a proactive engagement in Dynamics 365 Contact Center (20.20.070.020.010)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Menu path: Support experience > Productivity > Proactive engagements
- Menu item: &pagetype=control&controlName=MscrmControls.ModernAdmin.ProactiveEngagementControl
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/configure-proactive-engagement
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/configure-proactive-engagement-messaging
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/configure-proactive-engagement-voice
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/overview-proactive-engagement
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/proactive-engagement-best-practices
https://learn.microsoft.com/en-us/dynamics365/contact-center/use/how-proactive-engagement-works
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/proactive-chat

Engagement designers select the channel type intended for a proactive interaction. The choice reflects the customer context, contact purpose and permitted communication approach. Review distinguishes channel availability from permission to use that channel. The outcome identifies a suitable engagement design before contact is initiated. Contact policy owners define the boundaries within which staff and automated agents may engage customers. A calling option does not by itself establish permission to contact a person or disclose protected information.

Questions to ask include how channel choices reflect customer preferences and how unavailable or unpermitted channels are handled? Listen for indicators such as outreach on unsuitable channels and technical availability mistaken for customer permission.

Test cases:

- `20.20.070.020.010.010` View the channel type of a proactive engagement in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing proactive engagement is required.

#### Create an outbound profile that governs caller identity in Dynamics 365 Contact Center (20.20.070.020.020)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-outbound-inbound-profiles

Service administrators maintain an outbound profile that describes the caller identity to be used. The identity should make the contact understandable to the recipient. Review considers the relationship between the profile and the team making the call. The outcome is a reusable calling configuration rather than proof that a particular contact is authorized. Contact policy owners define the boundaries within which staff and automated agents may engage customers. A calling option does not by itself establish permission to contact a person or disclose protected information.

Questions to ask include which identity customers should recognize and who approves its use across teams? Listen for indicators such as unrecognized caller identities, inconsistent branding and profiles used for unrelated outreach.

Test cases:

- `20.20.070.020.020.010` Design an outbound profile with a caller ID number in Dynamics 365 Contact Center — Prerequisites: a number enabled for outbound calling with Make calls selected, a voice queue and a capacity profile. Design only; do not save.

#### Control outbound call eligibility in Dynamics 365 Contact Center (20.20.070.020.030)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-outbound-inbound-profiles

Policy owners define the circumstances in which outbound calls are eligible to proceed. Eligibility relates the proposed purpose to applicable permission and service constraints. Review considers how ambiguous or exceptional situations are escalated. The outcome supports a governed decision without assuming that an enabled dialer establishes eligibility. Contact policy owners define the boundaries within which staff and automated agents may engage customers. A calling option does not by itself establish permission to contact a person or disclose protected information.

Questions to ask include who decides eligibility and how uncertain permission or conflicting restrictions are resolved? Listen for indicators such as staff relying on dialer availability as authorization and exceptions with no accountable decision.

Test cases:

- `20.20.070.020.030.010` Review outbound behaviors on a profile in Dynamics 365 Contact Center — Prerequisite: an outbound profile exists. Design only; do not save.

#### Configure an AI-led engagement for low-risk outbound conversations in Dynamics 365 Contact Center (20.20.070.020.040)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Menu path: Support experience > Productivity > Proactive engagements
- Menu item: &pagetype=control&controlName=MscrmControls.ModernAdmin.ProactiveEngagementControl
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/configure-agents-for-ai-led-proactive-engagement

Automation owners design AI-led engagement for the low-risk purposes accepted by the service. The design identifies the boundary between routine contact and situations needing a person. Review considers customer context and the limits on what the agent may communicate or do. The outcome is a bounded engagement approach rather than unrestricted automated outreach. Contact policy owners define the boundaries within which staff and automated agents may engage customers. A calling option does not by itself establish permission to contact a person or disclose protected information.

Questions to ask include which purposes qualify as low risk and when the agent must stop or hand over? Listen for indicators such as sensitive requests entering routine automation and uncertain responsibility for exceptional outcomes.

Test cases:

- `20.20.070.020.040.010` View the engagement type and bot failure treatment of an engagement in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing AI-led proactive engagement is required.

#### Select dialing mode by sensitivity and inbound conditions in Dynamics 365 Contact Center (20.20.070.020.050)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Menu path: Support experience > Productivity > Proactive engagements
- Menu item: &pagetype=control&controlName=MscrmControls.ModernAdmin.ProactiveEngagementControl
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/proactive-engagement-dial-modes

Service planners choose a dialing approach in relation to the sensitivity of the contact and current inbound conditions. The decision considers both customer needs and the service's ability to handle resulting work. Review distinguishes an operational preference from permission to place a call. The outcome aligns outreach design with service capacity and contact risk. Contact policy owners define the boundaries within which staff and automated agents may engage customers. A calling option does not by itself establish permission to contact a person or disclose protected information.

Questions to ask include how sensitivity and inbound demand influence dialing decisions and who may override them? Listen for indicators such as outbound activity overwhelming support capacity and one dialing approach used regardless of contact risk.

Test cases:

- `20.20.070.020.050.010` View the dial mode and dialing limits of a proactive engagement in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing proactive engagement is required.
- `20.20.070.020.050.020` Update the dial mode of a proactive engagement in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. Updating requires separate execution approval and a disposable engagement; a live engagement's dial mode must never be changed in a test.

### Configure caller authentication and fallback policies in Dynamics 365 Contact Center (20.20.070.030)

- Work item type: Scenario
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

In Dynamics 365 Contact Center, service and security owners review caller-authentication arrangements and permitted fallback handling. The design preserves a distinction between recognized contact context and adequate verification for the proposed assistance. Defining these rules is separate from making a decision about a particular request.

#### Review the voice authentication settings and secure fallback limits in Dynamics 365 Contact Center (20.20.070.030.010)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/create-chat-auth-settings

Service and security owners review the voice-authentication arrangements and their fallback boundaries. The review considers when recognition is sufficient for the intended assistance and when another check is needed. A fallback is not assumed to permit disclosure that the original check would have restricted. The outcome defines authentication expectations without asserting a particular biometric or security control. Contact policy owners define the boundaries within which staff and automated agents may engage customers. A calling option does not by itself establish permission to contact a person or disclose protected information.

Questions to ask include how unsuccessful verification is handled and which assistance remains appropriate during fallback? Listen for indicators such as identity checks bypassed during service pressure and unclear limits on fallback assistance.

Test cases:

- `20.20.070.030.010.010` View the authentication type, attempt limit and fallback options in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing authentication setting is required.

### Define case types and policies in Dynamics 365 Customer Service (20.20.070.100)

- Work item type: Scenario
- Type: Setup
- Status: 30 - Updated
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service

In Dynamics 365 Customer Service, case administrators maintain reusable categories and handling policies for service requests. The definitions clarify meaningful differences in work without making a decision about a particular case. Defining these rules is separate from making a decision about a particular request.

### Define case types and policies in Dynamics 365 Supply Chain Management (20.20.070.200)

- Work item type: Scenario
- Type: Setup
- Status: 30 - Updated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Setup > Cases > Case categories
- Menu item: CaseCategorySetup
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/plan-case-management

In Dynamics 365 Supply Chain Management, case administrators maintain reusable categories and handling policies for service requests. The definitions clarify meaningful differences in work without making a decision about a particular case. Defining these rules is separate from making a decision about a particular request.

#### Set up case categories and policies (Define case types and policies in Dynamics 365 Supply Chain Management) (20.20.070.200.100)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Setup > Cases > Case categories
- Menu item: CaseCategorySetup
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/plan-case-management

Case administrators maintain categories and related policies for Supply Chain Management case work. Categories express distinctions that matter to ownership and handling. Review considers whether policies still fit the types of issues the organization receives. The outcome is reusable case setup rather than the classification of an individual request. Case administrators align reusable categories and outcome definitions with the needs of case-handling teams. Defining a category or resolution code is separate from applying it to an individual case.

Questions to ask include which categories need different handling and who approves category or policy changes? Listen for indicators such as duplicate categories, unclear handling differences and policies that no longer reflect service work.

Test cases:

- `20.20.070.200.100.100` Create a hierarchy-root General case category — Create only the explicitly approved new hierarchy-root General category using its supplied identifier and Description. Require General/0 as the requested branch, not a copied default. Save once and Refresh in the same selection, comparing exact identifier, Description, type and selected matching tree leaf. Keep existing-node selection, nested categories, other types and reference assignments separate; do not create cases or change security.
- `20.20.070.200.100.200` View a Case categories record — An existing record on the Case categories page is required.
- `20.20.070.200.100.300` Update a Case categories record — An existing record on the Case categories page is required.

#### Maintain case category type security in Dynamics 365 Supply Chain Management (20.20.070.200.910)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Organization administration
- Products: Supply Chain Management
- Menu path: Organization administration > Setup > Cases > Case category type security
- Menu item: CaseCategoryTypeSecurity
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/plan-case-management

Case and security administrators review access associated with case category types. The design considers which staff need to work with the relevant categories. Review distinguishes access governance from the business classification itself. The outcome documents intended category access without inventing a named role or permission rule. Case administrators align reusable categories and outcome definitions with the needs of case-handling teams. Defining a category or resolution code is separate from applying it to an individual case.

Questions to ask include who needs access to each category type and how access changes are reviewed? Listen for indicators such as overbroad category access, inaccessible work and category definitions used as an undocumented security policy.

Test cases:

- `20.20.070.200.910.100` Update case category type security — An existing record on the Case category type security page is required.
- `20.20.070.200.910.200` Add — The Case category type security page must be available in the target environment.
- `20.20.070.200.910.300` Remove — An existing record on the Case category type security page is required.

### Define CAPA case types and policies in Dynamics 365 Supply Chain Management (20.20.070.300)

- Work item type: Scenario
- Type: Setup
- Status: 30 - Updated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Setup > Cases > CAPA > Classification codes
- Menu item: QMSCAPAClassificationCode
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/capa-set-up-case-components

In Dynamics 365 Supply Chain Management, quality administrators maintain the classifications and resolution vocabulary used by CAPA cases. Setup is distinguished from investigation, application of a code or closure of an individual quality case. Defining these rules is separate from making a decision about a particular request.

#### Set up CAPA resolutions (Capture resolution descriptions and codes for CAPA cases in Dynamics 365 Supply Chain Management) (20.20.070.300.010)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Setup > Cases > CAPA > Resolutions
- Menu item: QMSCAPAResolution
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/capa-set-up-case-components

Quality administrators maintain the resolution descriptions and codes used for CAPA cases. The definitions help teams describe why corrective or preventive work has concluded. Review considers whether outcomes are meaningful for quality analysis. The result is a reusable resolution vocabulary separate from closing an individual CAPA case. Case administrators align reusable categories and outcome definitions with the needs of case-handling teams. Defining a category or resolution code is separate from applying it to an individual case.

Questions to ask include which outcomes must be distinguished and who owns changes to resolution terminology? Listen for indicators such as ambiguous outcome codes, duplicate meanings and case closure recorded without a useful quality explanation.

Test cases:

- `20.20.070.300.010.010` View a CAPA resolution types record — An existing record on the Resolutions page is required.

#### Set up CAPA classification codes (Define CAPA case types and policies in Dynamics 365 Supply Chain Management) (20.20.070.300.100)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Setup > Cases > CAPA > Classification codes
- Menu item: QMSCAPAClassificationCode
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/capa-set-up-case-components

Quality administrators maintain classification codes used to distinguish CAPA case types. The codes reflect differences relevant to quality investigation and responsibility. Review considers consistency with the organization's corrective and preventive action practices. The outcome supports meaningful classification without assuming every category requires a different workflow. Case administrators align reusable categories and outcome definitions with the needs of case-handling teams. Defining a category or resolution code is separate from applying it to an individual case.

Questions to ask include which CAPA distinctions influence handling and how new codes are approved? Listen for indicators such as overlapping codes, inconsistent quality reporting and classifications that do not guide investigation.

Test cases:

- `20.20.070.300.100.100` Create a Major/Minor classification codes record — The Classification codes page must be available in the target environment.
- `20.20.070.300.100.200` View a Major/Minor classification codes record — An existing record on the Classification codes page is required.
- `20.20.070.300.100.300` Update a Major/Minor classification codes record — An existing record on the Classification codes page is required.
- `20.20.070.300.100.400` Delete a Major/Minor classification codes record — An existing record on the Classification codes page is required.

#### Create and configure cAPA category in Dynamics 365 Finance (20.20.070.300.810)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > CAPA management > CAPA categories
- Menu item: QMSCAPACategory
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/capa-set-up-case-components

Quality administrators maintain the CAPA category definition exposed in the supplied Finance scenario. Review relates the category to the quality issues it is intended to classify. Category wording and ownership need to be understandable to the workers handling those issues. The result is maintained category setup rather than creation of a CAPA transaction. Case administrators align reusable categories and outcome definitions with the needs of case-handling teams. Defining a category or resolution code is separate from applying it to an individual case.

Questions to ask include which issues the category represents and who coordinates its use with the wider quality process? Listen for indicators such as similar CAPA categories maintained inconsistently and uncertainty about ownership across application contexts.

Test cases:

- `20.20.070.300.810.100` View cAPA category — An existing record on the CAPA categories page is required.
- `20.20.070.300.810.200` Open in Microsoft Office — The CAPA categories page must be available in the target environment.

## Define service commitments (20.20.080.000)

- Work item type: Process
- Type: Setup
- Status: 10 - New
- Products: Business Central; Field Service; Finance; Supply Chain Management; Customer Service
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Functional area: Business process catalog > Contact to resolution
- References: https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/case-to-resolution-introduction

Service owners define the coverage and commitments that apply to requests for assistance. They distinguish who is entitled to support from the response and resolution expectations associated with that support. Ambiguous coverage and exceptions require an accountable business decision. The outcome is an understood service commitment rather than an assumption that all requests receive the same treatment.

### Create and track service level agreements (SLA) in Dynamics 365 Customer Service (20.20.080.010)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/define-service-level-agreements
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/enable-custom-entities-sla
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/enable-entities-service-level-agreements
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/enable-sla-recalculation
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/overview-service-level-agreements

In Dynamics 365 Customer Service, service owners define the response and resolution expectations represented by support agreements. Tracking those expectations is distinguished from assuming that an observed timer or status proves the service obligation was met. The outcome is an understood service commitment rather than an assumption that all requests receive the same treatment.

### Create entitlements in Dynamics 365 Customer Service (20.20.080.030)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/create-entitlement-define-support-terms-customer
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/set-up-entitlements-templates

In Dynamics 365 Customer Service, service owners maintain the entitlement context that determines the support coverage relevant to a requester. Coverage is distinguished from the handling outcome and from the priority of one conversation. The outcome is an understood service commitment rather than an assumption that all requests receive the same treatment.
