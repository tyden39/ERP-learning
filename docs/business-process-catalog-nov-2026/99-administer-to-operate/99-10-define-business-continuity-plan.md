# Define business continuity plan (99.10.000.000)

End-to-end process: **Administer to operate** (99.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Other; Project Operations; Sales
- Functional area: Business process catalog > Administer to operate
- References: https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/administer-to-operate-define-business-continuity-plan-overview

Business continuity owners define how critical services should operate during disruption. They identify important dependencies, acceptable interruption and the responsibilities needed to invoke and recover from contingency arrangements. Plans consider both technical recovery and the communication required by affected business teams. The outcome is an agreed continuity approach that can be maintained and exercised.


## Define business continuity objectives (99.10.010.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Other; Project Operations; Sales
- Functional area: Business process catalog > Administer to operate

Business continuity planning stands as a cornerstone in the realm of organizational resilience, ensuring the seamless operation of critical business functions in the face of unforeseen disruptions. At its core, business continuity planning encompasses a comprehensive framework designed to identify potential risks, devise preventive measures, and establish protocols for swift recovery. In the dynamic landscape of today's business environment, where digital transformation is the norm, a robust business continuity plan becomes not just a best practice but a strategic imperative. When it comes to cloud solutions, such as Dynamics 365, the stakes are higher, and the need for a well-defined business continuity plan becomes even more pronounced. Cloud solutions are the backbone of modern businesses and power essential processes and workflows. Any downtime or data loss can have far-reaching consequences, affecting not only operational efficiency but also customer trust. All of that makes it paramount to understand that business continuity means everything during an implementation project, particularly in the implementation of cloud solutions such as Dynamics 365. Business continuity is essential for safeguarding the integrity of critical business operations. In the realm of Dynamics 365, a successful business continuity plan is more than a safety net; it's a strategic investment. Navigating the nuances of this powerful platform requires a tailored approach to risk mitigation and recovery. As Dynamics 365 becomes an integral part of your project, considerations for data backup, system monitoring, and failover mechanisms become pivotal. While Microsoft protects and manages your SaaS components that are managed Microsoft tenant, it's still important to consider other components that connect with or are used alongside your Dynamics 365 components. In this article, we'll explore the types of tools and options that organizations should weigh when crafting a business continuity plan specific to Dynamics 365 implementations. From Azure-based solutions to integration with third-party tools, we delve into the key considerations that elevate your project's resilience and ensure the uninterrupted flow of business processes. The processes we have defined in our business process catalog for business continuity planning encompasses a strategic framework with defined processes to ensure organizational resilience. Initiatives begin with the establishment of clear objectives, followed by a comprehensive Business Impact Analysis to assess potential disruptions and prioritize recovery efforts. The identification of risks, development of a detailed plan, and its subsequent implementation form the core of the strategy. Regular testing and validation refine the plan's effectiveness, while ongoing maintenance ensures its relevance through updates reflecting changes in technology, processes, and risks. Concurrently, critical systems and data are identified and prioritized. A Disaster Risk Assessment informs recovery objectives, leading to the formulation and implementation of a comprehensive Disaster Recovery Plan. Testing, validation, and continuous updates enhance the plan's adaptability to evolving threats and technologies, ultimately ensuring an organization's preparedness and resilience in the face of unforeseen disruptions. Integrating business continuity planning into a Dynamics 365 implementation project is crucial for fostering a resilient operational environment. Ideally, consideration for business continuity planning should commence during the initial stages of project planning. As project objectives are defined and critical business processes identified, it becomes opportune to evaluate potential risks and plan for disruptions. Throughout the implementation lifecycle, continuous assessment and refinement of the business continuity plan should occur alongside the development and deployment of Dynamics 365 solutions. By weaving business continuity planning into the fabric of the implementation process from the outset, organizations can proactively address risks, safeguard critical systems, and ensure a robust framework for continuity, thereby fortifying the success and sustainability of their Dynamics 365 project.

### Understand Dynamics 365 RTO and RPO implications for business continuity objectives (99.10.010.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Infrastructure > Infrastructure

### Define objectives for external components and third-party solutions (99.10.010.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Information technology > Infrastructure > Infrastructure

## Conduct a business impact analysis (99.10.020.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Other; Project Operations; Sales
- Functional area: Business process catalog > Administer to operate

### Conduct a business impact analysis for Dynamics 365 business processes (99.10.020.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Infrastructure > Infrastructure

### Conduct a business impact analysis for external components and third-party solutions (99.10.020.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Information technology > Infrastructure > Infrastructure

## Identify business continuity risks (99.10.030.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Project Operations; Sales
- Functional area: Business process catalog > Administer to operate

### Identify business continuity risks for finance and operations apps (99.10.030.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Infrastructure > Infrastructure

## Develop a business continuity plan (99.10.040.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Project Operations; Sales
- Functional area: Business process catalog > Administer to operate

### Develop a business continuity plan for finance and operations apps (99.10.040.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Infrastructure > Infrastructure

## Implement a business continuity plan (99.10.050.000)

- Work item type: Process
- Type: Setup
- Status: 30 - Updated
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Project Operations; Sales
- Functional area: Business process catalog > Administer to operate
- References: https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/administer-to-operate-define-business-continuity-plan-overview

Continuity coordinators put the agreed contingency arrangements into practice when a disruption or exercise requires them. They coordinate the responsible teams and track the service implications of alternative operation. Restoration to normal handling is treated as an explicit transition. The outcome is controlled continuity activity rather than an assumption that a documented plan has already been executed.

### Implement a business continuity plan for finance and operations apps (99.10.050.100)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Infrastructure > Infrastructure

### Execute tested telephony continuity in Dynamics 365 Contact Center (99.10.050.300)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-emergency-calling
https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/administer-to-operate-define-business-continuity-plan-overview

In Dynamics 365 Contact Center, operations teams invoke the defined telephony continuity arrangements during an exercise or disruption. They track the effect on service and the transition back to normal handling rather than assuming the plan has already proved effective. The outcome is controlled continuity activity rather than an assumption that a documented plan has already been executed.

#### Configure overflow handling for a telephony outage in Dynamics 365 Contact Center (99.10.050.300.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/manage-overflow
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-bring-your-own-number
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-region-availability

A contact center administrator designs overflow handling when a voice service disruption or unavailable representatives may leave callers without an appropriate path. In Dynamics 365 Contact Center, the advanced voice-queue experience associates overflow conditions with actions. The administrator relates each condition to the business situation the queue is intended to handle. An action that ends a conversation has different customer consequences from an alternative routing arrangement. The automated-message context includes the end-conversation-due-to-overflow message and localized wording. Message wording should help callers understand what is happening without promising an unavailable service. External-number plans need coordination with the owner of the intended destination and outbound calling capability. Overflow setup should be handed to the continuity owner for controlled validation rather than treated as proof that a telephony outage is fully covered. Questions to ask include which callers need a protected path during disruption, who authorizes an alternative destination, and how customers are told what to do when a call must end. Listen for indicators such as important fraud calls sharing an unsuitable overflow route, outdated outage wording, and alternative numbers with no accountable receiving team.

Test cases:

- `99.10.050.300.010.010` Design overflow condition and action pairs on a voice queue in Dynamics 365 Contact Center — Prerequisites: unified routing configured and external numbers with outbound calling available. Design only; do not save.
- `99.10.050.300.010.020` Design the overflow end-call message in Dynamics 365 Contact Center — Prerequisite: End call is planned as an overflow action. Design only; do not save.

#### Verify direct routing numbers for continuity in Dynamics 365 Contact Center (99.10.050.300.020)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/manage-overflow
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-bring-your-own-number
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-region-availability

A telephony administrator reviews carrier numbers when direct routing is part of the planned voice service or continuity arrangement. In Dynamics 365 Contact Center, the phone-number setup includes an advanced option for adding an organization's own number. The number information includes Phone number, Carrier, Country or Region, and Number type. The direct-routing arrangement depends on a connected Azure Communication Services resource and a certified session border controller. The administrator considers whether the number and carrier context match the intended service entry point. Registering a number should be distinguished from establishing that calls will reach the correct queue during disruption. Unclear number ownership or an incomplete connection arrangement needs coordination with the telephony provider. The outcome supports a controlled handoff for voice connectivity and continuity validation. Questions to ask include which published numbers must remain reachable during disruption, who owns carrier and border-controller changes, and how the team distinguishes number registration from successful failover. Listen for indicators such as numbers with unclear carrier ownership, continuity plans based only on setup records, and callers reaching an unexpected destination after a routing change.

Test cases:

- `99.10.050.300.020.010` Design adding a direct routing number in Dynamics 365 Contact Center — Prerequisites: Azure Communication Services resource connected, certified SBC connected, number in E.164 format. Design only; do not save.

## Test and validate the business continuity plan (99.10.060.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Other; Project Operations; Sales
- Functional area: Business process catalog > Administer to operate

### Understand Dynamics 365 certifications and testing of Dynamics 365 (99.10.060.100)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Infrastructure > Infrastructure

### Test and validate third party and external components (99.10.060.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Information technology > Infrastructure > Infrastructure

## Maintain and update the business continuity plan (99.10.070.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Project Operations; Sales
- Functional area: Business process catalog > Administer to operate

### Maintain and update the business continuity plan for finance and operations apps (99.10.070.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Infrastructure > Infrastructure

## Identify critical system and data (99.10.080.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Other; Project Operations; Sales
- Functional area: Business process catalog > Administer to operate

### Identify Dynamics 365 critical system data (99.10.080.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Infrastructure > Infrastructure

### Identify external system data (99.10.080.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Information technology > Infrastructure > Infrastructure

### Identify third-party data (99.10.080.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Information technology > Infrastructure > Infrastructure

## Conduct a disaster risk assessment (99.10.090.000)

- Work item type: Process
- Type: Governance
- Status: 40 - Published
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Other; Project Operations; Sales
- Functional area: Business process catalog > Administer to operate

### Identify Dynamics 365 components (99.10.090.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Infrastructure > Infrastructure

### Identify external and third-party components (99.10.090.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Information technology > Infrastructure > Infrastructure

## Define recovery objectives (99.10.100.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Other; Project Operations; Sales
- Functional area: Business process catalog > Administer to operate

### Understand Dynamics 365 RTO and RPO constraints for recovery objectives (99.10.100.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Infrastructure > Infrastructure

### Define recovery objectives for testing and development environments (99.10.100.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Infrastructure > Infrastructure

### Define recovery objectives for third-party components (99.10.100.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Information technology > Infrastructure > Infrastructure

## Develop a disaster recovery plan (99.10.110.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Project Operations; Sales
- Functional area: Business process catalog > Administer to operate

### Develop a disaster recovery plan for finance and operations apps (99.10.110.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Infrastructure > Infrastructure

## Implement the disaster recovery plan (99.10.120.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Project Operations; Sales
- Functional area: Business process catalog > Administer to operate

### Implement the disaster recovery plan for finance and operations apps (99.10.120.100)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Infrastructure > Infrastructure

## Test and validate the disaster recovery plan (99.10.130.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Project Operations; Sales
- Functional area: Business process catalog > Administer to operate

### Test and validate the disaster recovery plan for finance and operations apps (99.10.130.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Infrastructure > Infrastructure

## Mitigate and update the disaster recovery plan (99.10.140.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Project Operations; Sales
- Functional area: Business process catalog > Administer to operate

### Review and improve the disaster recovery plan for Dynamics 365 finance and operations apps (99.10.140.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Infrastructure > Infrastructure
