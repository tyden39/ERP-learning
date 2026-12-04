# Analyze service operations (20.60.000.000)

End-to-end process: **Contact to resolution** (20.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Copilot Cowork; Customer Service
- APQC: 6.2 Plan and manage customer service contacts
- Functional area: Business process catalog > Contact to resolution
- References: https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/case-to-resolution-introduction

Service analysis examines demand, knowledge use, handling performance and customer feedback to identify improvements. Analysts distinguish patterns in historical evidence from the management of an individual active conversation. Findings inform knowledge maintenance, operating policies, staffing and service design. Recommendations remain subject to responsible review rather than automatically changing the live service.


## Analyze service demand (20.60.010.000)

- Work item type: Process
- Type: Analytical
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Copilot Cowork
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Functional area: Business process catalog > Contact to resolution
- References: https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/case-to-resolution-introduction

Service analysts examine the volume, type and recurrence of requests. They relate patterns to the business context and consider whether apparent trends reflect a real change or inconsistent classification. Findings help identify recurring issues and emerging coverage needs. The outcome informs improvement priorities without establishing the cause of an issue solely from its frequency.

### Analyze case patterns in Dynamics 365 Customer Service (20.60.010.100)

- Work item type: Scenario
- Type: Analytical
- Status: 30 - Updated
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-case-sentiment-analysis

In Dynamics 365 Customer Service, service analysts examine patterns in recorded cases to identify recurring demand and possible improvement needs. They consider classification quality before treating a pattern as evidence of its underlying cause. The outcome informs improvement priorities without establishing the cause of an issue solely from its frequency.

### Analyze CAPA case patterns and trending in Dynamics 365 Supply Chain Management (20.60.010.200)

- Work item type: Scenario
- Type: Analytical
- Status: 30 - Updated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents
https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/capa-manage-cases

In Dynamics 365 Supply Chain Management, quality analysts examine CAPA case patterns and trends. Frequency and classification provide investigation context but do not by themselves establish root cause or corrective effectiveness. The outcome informs improvement priorities without establishing the cause of an issue solely from its frequency.

#### Print CAPA case reports in Dynamics 365 Supply Chain Management (20.60.010.200.010)

- Work item type: System process
- Type: Analytical
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents
https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/capa-manage-cases

A quality analyst prepares a case report when corrective and preventive action information needs to be reviewed outside the working case. In Dynamics 365 Supply Chain Management, the case is reviewed in Common, Cases, All cases. The analyst first establishes which cases and reporting period the audience needs to understand. The report should support the intended review rather than simply reproduce an unexplained list of case records. Case context and the meaning of the reported outcomes need to remain clear to recipients. Sensitive investigation material needs appropriate consideration before a report is distributed or printed. Incomplete case information should be referred to its owner instead of being presented as a settled quality result. The handoff is a usable reporting output for management or quality review with a clear explanation of its scope. Questions to ask include what decisions the report supports, which case details reviewers need as evidence, and who authorizes distribution of sensitive findings. Listen for indicators such as printed reports that disagree with current case work, unclear reporting periods, and recipients unable to distinguish open concerns from completed outcomes.

Test cases:

- `20.60.010.200.010.010` View a Cases record — An existing record on the All cases page is required.

#### Work with CAPA cases (Analyze CAPA case patterns and trending in Dynamics 365 Supply Chain Management) (20.60.010.200.100)

- Work item type: System process
- Type: Analytical
- Status: 30 - Updated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases
https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents
https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/capa-manage-cases

A quality analyst reviews corrective and preventive action cases when recurring concerns or changes over time need explanation. In Dynamics 365 Supply Chain Management, the case is reviewed in Common, Cases, All cases. The analyst compares like concerns and considers how differences in case handling affect interpretation. Repeated issues need to be distinguished from duplicate recording of one concern. Completed action work should be considered alongside recurrence when judging the business result. Inconsistent case descriptions or missing outcomes need attention before conclusions are passed to management. The analysis should not treat an apparent pattern as proof of a common cause without further investigation. The outcome is a focused quality review that identifies where case owners need to investigate further or explain changing demand. Questions to ask include how recurrence is defined, which differences make cases unsuitable for comparison, and who decides what action a deteriorating pattern requires. Listen for indicators such as the same concern returning after closure, trend figures distorted by duplicates, and reports that count actions without showing the quality outcome.

Test cases:

- `20.60.010.200.100.200` View a Cases record — An existing record on the All cases page is required.

### Print CAPA case reports in Dynamics 365 Supply Chain Management (20.60.010.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

#### Work with CAPA cases (Print CAPA case reports in Dynamics 365 Supply Chain Management) (20.60.010.300.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

On the Cases page, perform the work that backs "Print CAPA case reports in Dynamics 365 Supply Chain Management".

Test cases:

- `20.60.010.300.100.200` View a Cases record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Synthesize voice-of-customer themes with Copilot Cowork (20.60.010.400)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/

Service and product leaders use Copilot Cowork to analyze tickets, survey responses, conversation transcripts, and service metrics together and identify recurring themes and their drivers. The result is a prioritized list of improvement opportunities that leaders review and share with product and service teams.

## Analyze knowledge base usage (20.60.020.000)

- Work item type: Process
- Type: Analytical
- Status: 30 - Updated
- Products: Customer Service
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Functional area: Business process catalog > Contact to resolution
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/use/dashboards-ka

Knowledge owners analyze how articles and other guidance are used during assistance and self-service. They consider whether available content is discoverable, relevant and useful for resolving the questions being asked. Usage signals are interpreted alongside service outcomes rather than treated as proof of correctness. The outcome guides content improvement and the identification of knowledge gaps.

### Analyze knowledge base usage in Dynamics 365 Customer Service (20.60.020.100)

- Work item type: Scenario
- Type: Analytical
- Status: 30 - Updated
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/use/dashboards-ka

In Dynamics 365 Customer Service, knowledge owners examine how available guidance is used during assistance and self-service. They compare usage with the questions and outcomes involved before proposing changes to the content. The outcome guides content improvement and the identification of knowledge gaps.

## Analyze service performance (20.60.030.000)

- Work item type: Process
- Type: Analytical
- Status: 30 - Updated
- Products: Customer Service; Copilot Cowork
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Functional area: Business process catalog > Contact to resolution
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/use/workforce-management-use-performance-report

Service analysts evaluate handling efficiency, service commitments and the outcomes experienced by requesters. They distinguish live operational indicators from historical comparisons and consider the population behind each measure. Analysis can identify gaps in knowledge, routing, staffing or configuration that warrant further review. The outcome is a supported improvement recommendation rather than an automatic change to operational settings.

### Monitor live queue demand in Dynamics 365 Contact Center (20.60.030.010)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/use/agent-realtime-dashboard
https://learn.microsoft.com/en-us/dynamics365/contact-center/use/realtime-agent-group-report
https://learn.microsoft.com/en-us/dynamics365/contact-center/use/realtime-streaming
https://learn.microsoft.com/en-us/dynamics365/contact-center/use/realtime-streaming-queues
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/enable-realtime-analytics-dashboard-administrator
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/model-customize-reports
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/datamapping-realtime
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/intro-realtime-analytics-dashboard
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/realtime-agents-analytics
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/realtime-backlog-conv
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/realtime-ongoing
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/realtime-summary-dashboard
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/realtime-voice-dashboard
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/rr-overview

In Dynamics 365 Contact Center, supervisors observe current queue demand and workload indicators. The view informs operational attention rather than replacing investigation of an individual request or a historical trend. The outcome is a supported improvement recommendation rather than an automatic change to operational settings.

#### Review waiting demand and abandonment by queue segment in Dynamics 365 Contact Center (20.60.030.010.020)

- Work item type: System process
- Type: Analytical
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/extend/calculate-segment-metrics
https://learn.microsoft.com/en-us/dynamics365/contact-center/use/queue-segment-metrics

A service supervisor reviews queue waiting and abandonment information when deciding where demand may require attention. In Dynamics 365 Contact Center, the queue-segment information includes Queue, wait start, First wait time in seconds, and Abandoned. Handle time, talk time, and hold time provide additional interaction context. The supervisor relates the waiting information to the relevant queue rather than treating every segment as an independent customer journey. An abandoned segment and an answered interaction have different operational meanings. Historical records can inform understanding of demand but should not be mistaken for a live waiting count. Unclear timing or abandonment definitions need clarification before a staffing recommendation is made. The findings support follow-up with queue owners about service pressure and possible intervention. Questions to ask include which waiting patterns require action during a shift, how abandonment is counted when an interaction crosses segments, and who responds when a queue deteriorates. Listen for indicators such as abandonment reviewed only after the shift, waiting figures without queue context, and staffing decisions based on averages that conceal long waits.

Test cases:

- `20.60.030.010.020.010` View the wait time and abandonment of a queue segment in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. Queue segment records are created by the support; an existing record for the queue is required.

#### Review the channel mix and status of conversations in Dynamics 365 Contact Center (20.60.030.010.030)

- Work item type: System process
- Type: Analytical
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A service supervisor reviews conversation channels and handling status when assessing where customer demand is arriving. In Dynamics 365 Contact Center, the conversation information includes Channel, Workstream, Queue, Status, Abandoned, and First wait time. These details help distinguish the source of demand from the team responsible for handling it. The reviewer considers channel mix alongside status so completed interactions are not confused with current work. A set of closed conversations can explain historical activity but does not establish the present live workload. Concentration in one channel may warrant discussion about capacity and customer access rather than an immediate routing change. Missing workstream or queue context needs clarification before the figures inform intervention. The outcome supports a conversation with operational owners about demand distribution and where further investigation is needed. Questions to ask include how channel demand is monitored through the day, which statuses represent work still needing attention, and who responds when one channel exceeds the team's available capacity. Listen for indicators such as a single channel carrying nearly all demand, open work with no clear intervention owner, and historical closed records presented as a live backlog.

Test cases:

- `20.60.030.010.030.010` View the channel, workstream and status of a conversation in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing conversation is required; conversation records are created by customer contact, not by this test.

### Discover candidate intents from unresolved conversations in Dynamics 365 Contact Center (20.60.030.020)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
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

In Dynamics 365 Contact Center, service analysts examine unresolved conversation evidence for candidate customer intents. Candidate categories are reviewed before they are accepted as changes to the service model. The outcome is a supported improvement recommendation rather than an automatic change to operational settings.

#### Promote discovered intents in Dynamics 365 Contact Center (20.60.030.020.020)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/manage-customer-intent-agent
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/set-up-voice-agents-to-use-intents

A service intent owner reviews discovered intents after an intent discovery job has completed and candidate demand needs a business decision. In Dynamics 365 Contact Center, the Manage intent discovery setup experience presents discovery jobs and candidate intent groups. The reviewer considers which candidate requests represent meaningful service needs rather than temporary wording differences. Selected candidates can be considered for movement into the intent library. New intent counts and grouping context help the owner understand the scope of the proposed change. Marking a discovery job as reviewed is distinct from deciding that every candidate belongs in the library. Ambiguous, overlapping, or poorly understood candidates should remain subject to business review. The handoff is a considered intent-library proposal for the team that owns future service coverage. Questions to ask include what makes a recurring request a distinct business intent, who resolves overlap with existing intents, and how demand evidence justifies adding another library entry. Listen for indicators such as several candidates describing the same need, short-lived demand driving permanent additions, and review completion being mistaken for approval of every suggestion.

Test cases:

- `20.60.030.020.020.010` Design promotion of discovered intents in Dynamics 365 Contact Center — Prerequisite: a discovery job has completed. Design only; do not promote.

### Propose knowledge updates from conversation evidence in Dynamics 365 Contact Center (20.60.030.030)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

In Dynamics 365 Contact Center, knowledge owners use conversation evidence to identify content that may need creation or revision. Proposed improvements remain subject to editorial and service review rather than automatic publication. The outcome is a supported improvement recommendation rather than an automatic change to operational settings.

#### Keep human review before knowledge is published in Dynamics 365 Contact Center (20.60.030.030.020)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/admin-km-agent

A knowledge owner reviews draft-generation settings before AI-assisted knowledge updates are allowed to affect published guidance. For Dynamics 365 Contact Center, the Customer Knowledge Management Agent experience includes a Compliance section. The review considers Auto publishing, Automatic article updates, and the requirements for reviewing drafts. The business purpose is to keep proposed content available for human judgment without changing live guidance prematurely. A proposed correction and an approved published article need to remain distinguishable. The owner considers who can assess factual accuracy and whether the draft addresses the customer issue that prompted it. Missing review responsibility or uncertain publication policy should be resolved before automation is relied on. The handoff is a draft-review arrangement that preserves human accountability for customer-facing knowledge. Questions to ask include who accepts or rejects a proposed knowledge change, what evidence reviewers need before publication, and how urgent corrections are handled without bypassing control. Listen for indicators such as drafts becoming live without an accountable reviewer, automatic updates obscuring editorial decisions, and approval queues with no owner for time-sensitive content.

Test cases:

- `20.60.030.030.020.010` Design compliance and review settings in Dynamics 365 Contact Center — Prerequisite: Customer Knowledge Management Agent page is open. Design only; do not save.

### Recommend configuration improvements in Dynamics 365 Contact Center (20.60.030.040)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

In Dynamics 365 Contact Center, service analysts use observed handling outcomes to recommend configuration improvements. A recommendation is distinguished from authorization or execution of a live settings change. The outcome is a supported improvement recommendation rather than an automatic change to operational settings.

#### Review intent library improvement signals in Dynamics 365 Contact Center (20.60.030.040.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/manage-customer-intent-agent
https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-themes

An intent owner reviews proposed changes to existing intents when discovery results suggest that the current library needs improvement. In Dynamics 365 Contact Center, the Customer Intent Agent experience leads to Manage intent discovery setup and job details. The updates-to-existing-intents view includes Change Reason and Change Summary. The reviewer relates the proposed change to the service need already represented by the intent. The purpose is to understand why the current definition may be insufficient rather than accepting a change because a job produced it. A change to an existing intent should be distinguished from adding a genuinely new request category. Unclear rationale or overlap with another intent needs further business review. The findings support a controlled improvement proposal for the library owner rather than an immediate live configuration change. Questions to ask include what evidence shows the existing meaning is inadequate, who judges the impact on current service reporting, and how conflicting recommendations are resolved. Listen for indicators such as repeated edits with no clear reason, intent definitions drifting away from customer language, and changes that disrupt comparisons over time.

Test cases:

- `20.60.030.040.010.010` Review proposed updates to existing intents in Dynamics 365 Contact Center — Prerequisite: a discovery job has run. Design only; do not promote.

#### Review theme analytics for automated answers in Dynamics 365 Contact Center (20.60.030.040.020)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/manage-customer-intent-agent
https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-themes

An AI service owner reviews theme analytics when trying to understand which groups of customer questions receive useful automated answers. For a Dynamics 365 Contact Center agent, the analytics experience is in Microsoft Copilot Studio. The Monitor tab presents themes with Total questions and Answered questions. Selecting a theme provides theme-level and question-level detail, including unanswered-question information. The reviewer relates those measures to the underlying questions rather than assuming a high answered count proves a good customer outcome. A weak theme may point toward missing guidance, unclear request wording, or a need for more detailed investigation. Incomplete conversation history limits what the analysis can explain. The handoff is a focused improvement proposal for the knowledge or agent owner rather than an immediate change to live behavior. Questions to ask include which unanswered questions cause the greatest service burden, how teams judge answer usefulness beyond response counts, and who owns investigation of a deteriorating theme. Listen for indicators such as heavily used themes with many unanswered questions, apparently successful answers followed by escalation, and analytics reviewed without a responsible improvement owner.

Test cases:

- `20.60.030.040.020.010` Review theme metrics in Copilot Studio in Dynamics 365 Contact Center — Prerequisites: Bot Transcript Viewer role and transcripts stored in Dataverse. Design only; do not create evaluations.

### Analyze demand and outcomes over time in Dynamics 365 Contact Center (20.60.030.050)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/enable-agent-insights
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/enable-contact-center-analytics
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/proactive-engagement-outcomes
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/workforce-management-enable-adherence-historical-analytics
https://learn.microsoft.com/en-us/dynamics365/contact-center/extend/proactive-engagement-tables
https://learn.microsoft.com/en-us/dynamics365/contact-center/use/agent-insights
https://learn.microsoft.com/en-us/dynamics365/contact-center/use/capacity-metrics-dashboard
https://learn.microsoft.com/en-us/dynamics365/contact-center/use/data-intelligence-analytics-overview
https://learn.microsoft.com/en-us/dynamics365/contact-center/use/proactive-engagement-dashboard
https://learn.microsoft.com/en-us/dynamics365/contact-center/use/proactive-outbound-dashboard
https://learn.microsoft.com/en-us/dynamics365/contact-center/use/session-metrics-dashboard
https://learn.microsoft.com/en-us/dynamics365/contact-center/use/voice-insight-metrics
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/cs-voice-historical-analytics
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/oc-historical-analytics-reports
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/oob-data-models
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/voice-channel-reports-analytics
https://learn.microsoft.com/en-us/previous-versions/dynamics365/customer-service/use/cs-historical-analytics-unified-routing
https://learn.microsoft.com/en-us/previous-versions/dynamics365/customer-service/use/oc-historical-analytics-unified-routing

In Dynamics 365 Contact Center, service analysts compare demand and outcomes across time periods. They consider population and classification differences before attributing changes to an operational cause. The outcome is a supported improvement recommendation rather than an automatic change to operational settings.

#### Review conversation outcomes by channel, queue and language in Dynamics 365 Contact Center (20.60.030.050.020)

- Work item type: System process
- Type: Analytical
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/proactive-engagement-outcomes

A service leader reviews conversation outcomes over a defined period to understand how demand is being handled across operational segments. In Dynamics 365 Contact Center, the conversation information includes Channel, Queue, Status reason, Customer locale, and Abandoned. Handle, talk, hold, and wrap-up times provide additional effort context. Transfer count and Copilot engaged offer further dimensions for review. The leader distinguishes completed and abandoned interactions before comparing outcomes. Queue and locale can help frame comparisons, but uneven coverage needs attention before interpreting differences. Topic definitions and time-period aggregation need separate agreement rather than being assumed from individual conversation records. Findings should be handed to the operational owner who can investigate the service pattern without treating analysis as resolution of the underlying issue. Questions to ask include which segments are comparable over time, how abandoned demand is followed up, and who defines topic and language measures for management reporting. Listen for indicators such as single-language samples presented as multilingual performance, outcomes reported without queue context, and changing definitions that make month-to-month comparisons misleading.

Test cases:

- `20.60.030.050.020.010` View the outcome attributes of a conversation in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing closed conversation is required; none is created by this test.

### Analyze call center performance by case type in Dynamics 365 Customer Service (20.60.030.100)

- Work item type: Scenario
- Type: Analytical
- Status: 30 - Updated
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/use/case-analytics-overview

In Dynamics 365 Customer Service, service managers compare handling measures across case types. The analysis considers differences in demand and complexity rather than assuming all categories should have identical performance. The outcome is a supported improvement recommendation rather than an automatic change to operational settings.

### Analyze individual performance for cases in Dynamics 365 Customer Service (20.60.030.200)

- Work item type: Scenario
- Type: Analytical
- Status: 30 - Updated
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/use/case-analytics-overview

In Dynamics 365 Customer Service, service managers consider individual handling performance in its workload and service context. Measures inform review without equating a raw activity count with the quality of assistance. The outcome is a supported improvement recommendation rather than an automatic change to operational settings.

### Analyze SLA violations in Dynamics 365 Customer Service (20.60.030.300)

- Work item type: Scenario
- Type: Analytical
- Status: 30 - Updated
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service

In Dynamics 365 Customer Service, service analysts examine requests that did not meet the relevant service-level expectation. The analysis distinguishes the recorded exception from an established cause and identifies where further review is needed. The outcome is a supported improvement recommendation rather than an automatic change to operational settings.

### Prepare a recurring service operations review with Copilot Cowork (20.60.030.400)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/

Service leaders use Copilot Cowork to prepare a recurring service operations review that summarizes queue health, service-level performance, customer satisfaction, quality results, and escalations. The leader reviews the narrative of trends and recommended actions before sharing it with the leadership team.

### Measure the impact of Copilot on service operations in Dynamics 365 Customer Service (20.60.030.500)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/dynamics365/contact-center/use/copilot-analytics-report

Service managers use the Copilot analytics report in Dynamics 365 Customer Service to see how representatives use Copilot and how it affects handling time and case resolution. The insights show where Copilot adds value and where representatives need more adoption support or training.

## Review case loads and rebalance case loads (20.60.040.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Customer Service
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Functional area: Business process catalog > Contact to resolution

As a Customer Service Manager,

I want to analyze and redistribute case loads across my team, So that no agent is overwhelmed and cases are resolved efficiently.

STEPS TO REVIEW AND REBALANCE CASE LOADS IN D365 CUSTOMER SERVICE

Effectively reviewing and rebalancing case loads ensures that agents are not overwhelmed and that cases are resolved efficiently. This guide outlines how to analyze case distribution and redistribute cases using Microsoft Dynamics 365 Customer Service Historical Analytics.

--------------------------------------------------------------------------------

- 1. REVIEWING CASE LOADS IN D365 CUSTOMER SERVICE

STEP 1: ACCESS CUSTOMER SERVICE HISTORICAL ANALYTICS

- 1. Navigate to Customer Service Workspace or Customer Service Hub.
- 2. Click on Customer Service Historical Analytics from the left-hand navigation panel.
- 3. Open the Agent Insights Dashboard or Case Insights Dashboard.

STEP 2: REVIEW CURRENT CASE LOAD DISTRIBUTION

Key Metrics to Analyze:

- Total Cases Assigned Per Agent: Identify overloaded agents.
- Active vs. Resolved Cases: Determine backlog levels.
- Case Aging Report: Find cases that have been open too long.
- Escalation Rate Per Agent: Identify performance gaps.
- SLA Status by Agent: Check if any agents are at risk of breaching SLAs.

STEP 3: IDENTIFY IMBALANCES IN CASE LOADS

- Compare case volumes across different agents and teams.
- Look for agents with a significantly higher number of open cases.
- Identify unassigned or overdue cases that require reassignment.

--------------------------------------------------------------------------------

- 2. REBALANCING CASE LOADS IN D365 CUSTOMER SERVICE

STEP 1: REASSIGN CASES MANUALLY

- 1. Navigate to Customer Service Workspace and open Cases.
- 2. Use filters to identify:
- Overloaded agents.
- Cases that need reassignment based on priority.
- Unassigned cases that need a responsible owner.
- 3. Select cases that need reassignment.
- 4. Click Assign, then select the appropriate agent or team.
- 5. Click Save to confirm the reassignment.

Best Practice: Leave an internal Case Note explaining why the case was reassigned.

--------------------------------------------------------------------------------

STEP 2: AUTOMATE CASE BALANCING WITH QUEUES & ROUTING RULES

- 1. Go to Service Management > Queues.
- 2. Review the existing queues and ensure cases are evenly distributed.
- 3. Navigate to Service Management > Routing Rules.
- 4. Set up Auto-Assignment Rules based on:
- Agent workload.
- Case priority.
- Case type and required expertise.

Best Practice: Use Omnichannel for Customer Service with Workstreams for automatic case distribution.

--------------------------------------------------------------------------------

STEP 3: SET UP REAL-TIME ALERTS FOR CASE LOAD MONITORING

- Use Power Automate to notify managers when:
- An agent has more than a predefined number of active cases.
- A case has been unassigned for too long.
- An agent is consistently missing SLAs.

- 3. BEST PRACTICES FOR CASE LOAD BALANCING

- Regularly review workload distribution to avoid agent burnout.
- Use AI-based routing in Omnichannel for Customer Service for smarter case assignments.
- Enable workload-based case reassignment in Power Automate.
- Monitor SLA trends to prevent bottlenecks in case resolution.

### Review case loads and rebalance case loads in Dynamics 365 Customer Service (20.60.040.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service

As a Customer Service Manager, I want to analyze and redistribute case loads across my team, So that no agent is overwhelmed and cases are resolved efficiently. STEPS TO REVIEW AND REBALANCE CASE LOADS IN DYNAMICS 365 CUSTOMER SERVICE Effectively reviewing and rebalancing case loads ensures that agents are not overwhelmed and that cases are resolved efficiently. This guide outlines how to analyze case distribution and redistribute cases using Microsoft Dynamics 365 Customer Service Historical Analytics. --------------------------------------------------------------------------------
- 1. REVIEWING CASE LOADS IN DYNAMICS 365 CUSTOMER SERVICE STEP 1: ACCESS CUSTOMER SERVICE HISTORICAL ANALYTICS 1. Navigate to Customer Service Workspace or Customer Service Hub. 2. Click on Customer Service Historical Analytics from the left-hand navigation panel. 3. Open the Agent Insights Dashboard or Case Insights Dashboard. STEP 2: REVIEW CURRENT CASE LOAD DISTRIBUTION Key Metrics to Analyze: * Total Cases Assigned Per Agent: Identify overloaded agents. * Active vs. Resolved Cases: Determine backlog levels. * Case Aging Report: Find cases that have been open too long. * Escalation Rate Per Agent: Identify performance gaps. * SLA Status by Agent: Check if any agents are at risk of breaching SLAs. STEP 3: IDENTIFY IMBALANCES IN CASE LOADS * Compare case volumes across different agents and teams. * Look for agents with a significantly higher number of open cases. * Identify unassigned or overdue cases that require reassignment. --------------------------------------------------------------------------------
- 2. REBALANCING CASE LOADS IN DYNAMICS 365 CUSTOMER SERVICE STEP 1: REASSIGN CASES MANUALLY 1. Navigate to Customer Service Workspace and open Cases. 2. Use filters to identify: * Overloaded agents. * Cases that need reassignment based on priority. * Unassigned cases that need a responsible owner. 3. Select cases that need reassignment. 4. Click Assign, then select the appropriate agent or team. 5. Click Save to confirm the reassignment. Best Practice: Leave an internal Case Note explaining why the case was reassigned. -------------------------------------------------------------------------------- STEP 2: AUTOMATE CASE BALANCING WITH QUEUES & ROUTING RULES 1. Go to Service Management > Queues. 2. Review the existing queues and ensure cases are evenly distributed. 3. Navigate to Service Management > Routing Rules. 4. Set up Auto-Assignment Rules based on: * Agent workload. * Case priority. * Case type and required expertise. Best Practice: Use Omnichannel for Customer Service with Workstreams for automatic case distribution. -------------------------------------------------------------------------------- STEP 3: SET UP REAL-TIME ALERTS FOR CASE LOAD MONITORING * Use Power Automate to notify managers when: * An agent has more than a predefined number of active cases. * A case has been unassigned for too long. * An agent is consistently missing SLAs. 3. BEST PRACTICES FOR CASE LOAD BALANCING * Regularly review workload distribution to avoid agent burnout. * Use AI-based routing in Omnichannel for Customer Service for smarter case assignments. * Enable workload-based case reassignment in Power Automate. * Monitor SLA trends to prevent bottlenecks in case resolution.

## Evaluate service feedback (20.60.050.000)

- Work item type: Process
- Type: Setup
- Status: 10 - New
- Products: Contact Center
- Functional area: Business process catalog > Contact to resolution
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/configure-surveys
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/migrate-survey-agents
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-post-conversation-survey
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-pre-chat-survey
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-survey
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/cs-share-feedback
https://learn.microsoft.com/en-us/dynamics365/sales/teams-integration/share-feedback-d365-app

Service feedback owners evaluate what requesters report about their assistance experience. They consider the context, language and representativeness of the feedback when identifying recurring concerns. Feedback is distinguished from operational measurements and from a representative's coding of an individual conversation. The outcome informs service improvement and accountable follow-up on issues raised by requesters.

### Collect multilingual customer feedback after the conversation in Dynamics 365 Contact Center (20.60.050.010)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

In Dynamics 365 Contact Center, feedback owners collect the customer's view of a completed interaction in a suitable language. Responses inform service evaluation without being treated as an objective measurement of every operational outcome. The outcome informs service improvement and accountable follow-up on issues raised by requesters.

#### Review survey responses by originating queue, topic and channel in Dynamics 365 Contact Center (20.60.050.010.020)

- Work item type: System process
- Type: Analytical
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A service leader reviews survey responses when assessing customer feedback in relation to the service experience that prompted it. In Dynamics 365 Contact Center, the context includes survey response information and Dynamics 365 Customer Voice survey and response information. The conversation carries queue, channel, and workstream context that is relevant to interpreting feedback. The reviewer needs a reliable relationship between the answer and its originating interaction before comparing operational segments. Topic and language also need meaningful definitions for the intended comparison. A low score should be understood in the context of what the customer experienced rather than treated as a complete explanation on its own. Responses without a clear origin should be investigated before being used to judge a queue or team. The outcome supports follow-up with service owners and more defensible customer-experience reporting. Questions to ask include how feedback is connected to its originating interaction, who investigates low scores, and how unanswered surveys or language differences affect interpretation. Listen for indicators such as responses with no traceable conversation, scores that cannot be separated by queue, and comparisons that ignore which customers responded.

Test cases:

- `20.60.050.010.020.010` View a survey response and its originating conversation in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. A survey response created by a customer is required.

#### Check a customer's language and contact permission before a survey in Dynamics 365 Contact Center (20.60.050.010.030)

- Work item type: System process
- Type: Master data
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A service representative or administrator reviews language and contact permissions before a post-service survey is arranged. In Dynamics 365 Contact Center, the conversation includes Customer locale and the Contact record includes Preferred method of contact, Do not email, and Do not phone. The reviewer considers the language used in the interaction alongside the customer's permitted contact routes. Locale is useful context but should not be assumed to settle every customer's survey-language preference. A preferred method and a permission restriction need to be interpreted together. Conflicting language or contact information should be clarified rather than overridden for survey convenience. This review informs the survey owner but does not itself send a survey. The intended handoff is an appropriate language and contact decision with unresolved permission questions made clear. Questions to ask include how customers' language choices are captured, who resolves conflicting permission information, and what happens when no permitted route is suitable for feedback. Listen for indicators such as surveys sent in an unfamiliar language, invitations issued after contact was declined, and staff treating a preferred route as permission to use it.

Test cases:

- `20.60.050.010.030.010` View a customer's locale and contact permission in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing contact with a recent conversation is required.

## Evaluate service quality and coach representatives (20.60.060.000)

- Work item type: Process
- Type: Analytical
- Status: 10 - New
- Products: Copilot Cowork; Customer Service
- Functional area: Business process catalog > Contact to resolution
- References: https://learn.microsoft.com/dynamics365/contact-center/administer/manage-quality-evaluation-agent
https://learn.microsoft.com/dynamics365/guidance/business-processes/case-to-resolution-areas

Evaluate service quality and coach representatives covers assessing cases and conversations against defined quality criteria and turning recurring gaps into coaching and training. Scenarios include defining evaluation criteria and plans, running evaluations with the Quality Evaluation Agent in Dynamics 365 Customer Service, and creating coaching and training materials from case themes with Copilot Cowork.

### Create coaching and training from case themes with Copilot Cowork (20.60.060.100)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/

Service managers and trainers use Copilot Cowork to turn recurring quality and knowledge gaps found in case themes into targeted coaching plans and reusable training materials. Managers review the materials before sharing them, so representatives can close skill gaps faster.

### Evaluate cases and conversations using Quality Evaluation Agent in Dynamics 365 Customer Service (20.60.060.200)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/dynamics365/contact-center/administer/manage-quality-evaluation-agent

Quality managers use the Quality Evaluation Agent in Dynamics 365 Customer Service to assess cases, conversations, and email against defined quality criteria. The agent produces scores, insights, and coaching recommendations that help supervisors improve representative performance and service consistency.

### Define quality evaluation criteria and plans in Dynamics 365 Customer Service (20.60.060.300)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/dynamics365/contact-center/use/evaluation-criteria
https://learn.microsoft.com/dynamics365/contact-center/use/evaluation-plan

Administrators and quality managers define the evaluation criteria and evaluation plans in Dynamics 365 Customer Service that the Quality Evaluation Agent uses to assess service interactions. Criteria set the questions and scoring, and plans determine which cases or conversations are evaluated and when, on a trigger, a recurring schedule, once, or in bulk.
