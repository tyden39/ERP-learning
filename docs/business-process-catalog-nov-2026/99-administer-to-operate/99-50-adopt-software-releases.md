# Adopt software releases (99.50.000.000)

End-to-end process: **Administer to operate** (99.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Project Operations; Sales; Microsoft 365 Copilot
- Functional area: Business process catalog > Administer to operate
- References: https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/administer-to-operate-introduction

Release owners introduce software changes through a controlled adoption process. They consider the affected applications, business processes and dependencies when planning validation and rollout. Adoption includes communication, support preparation and a clear decision about remaining risks. The outcome is an accountable transition to a new release rather than installation alone.


## Assess software releases (99.50.010.000)

- Work item type: Process
- Type: Analytical
- Status: 30 - Updated
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Project Operations; Sales; Microsoft 365 Copilot
- Functional area: Business process catalog > Administer to operate

### Review the release planner (99.50.010.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > System administration

### Review release notes (99.50.010.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > System administration

### Assess releases using feature management in finance and operations apps (99.50.010.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > System administration

### Enroll users in the Frontier program for Microsoft 365 Copilot in the Microsoft 365 admin center (99.50.010.400)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/admin/manage/get-started-frontier

Administrators use the Copilot Frontier setting in the Microsoft 365 admin center to give no users, all users, or specific users and groups early access to Frontier preview features and agents. They also confirm that agents built by Microsoft are allowed so that enrolled users can evaluate Frontier agents before general availability.

### Assess Copilot feature releases for Microsoft 365 Copilot in the Microsoft 365 admin center (99.50.010.500)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/admin/manage/message-center

Administrators review Message center posts in the Microsoft 365 admin center to track upcoming Copilot releases, major updates, and required actions. Relevance recommendations and filters help prioritize changes for the organization, and posts can be synced to Microsoft Planner to assign and track readiness tasks.

## Plan software releases (99.50.020.000)

- Work item type: Process
- Type: Governance
- Status: 40 - Published
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Project Operations; Sales
- Functional area: Business process catalog > Administer to operate

### Plan the release schedule (99.50.020.100)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > System administration

### Plan releases in the Lifecycle Services release planner (99.50.020.200)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > System administration

### Pause an update (99.50.020.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > System administration

## Test software releases (99.50.030.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Project Operations; Sales
- Functional area: Business process catalog > Administer to operate
- References: https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/administer-to-operate-introduction

Test owners assess a proposed software release against the business and technical behaviors it needs to preserve. They select relevant scenarios, dependencies and expected outcomes before reviewing the results. Unresolved failures and coverage gaps remain visible for the release decision. The outcome is evidence for adoption without implying that unexecuted tests have passed.

### Test automatic quality updates (99.50.030.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > System administration

### Test preview releases in customer engagement apps (99.50.030.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > System administration

### Test private preview releases in Lifecycle Services (99.50.030.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > System administration

### Test public preview releases in finance and operations apps (99.50.030.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > System administration

### Test major releases in customer engagement apps (99.50.030.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > System administration

### Test major releases in finance and operations apps (99.50.030.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > System administration

### Regression-test contact center and CRM updates together in Dynamics 365 Contact Center (99.50.030.700)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

In Dynamics 365 Contact Center, release testers assess contact-center and CRM changes together where their behavior depends on one another. Results and coverage gaps support the adoption decision without treating planned tests as executed evidence. The outcome is evidence for adoption without implying that unexecuted tests have passed.

#### Regression-test system requirements before a release in Dynamics 365 Contact Center (99.50.030.700.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/set-up-embedded-experience-servicenow
https://learn.microsoft.com/en-us/dynamics365/contact-center/implement/system-requirements-contact-center

A release tester repeats representative-device checks before a coordinated contact center and CRM update is accepted for rollout. For Dynamics 365 Contact Center, the regression scope covers supported browsers, cookies, network destinations, hardware, and bandwidth. The tester uses representative desktop conditions rather than assuming one successful device covers the whole estate. Opening the workspace and checking presence provide part of the browser experience. Website access needs comparison with the relevant allow list, especially where corporate filtering is used. A failure should be related to its device, browser, or connection context so the correct support owner can investigate. This is a design-only review; no setup objects are changed. These checks do not replace functional testing of customer interactions or justify changing setup during the regression review. The handoff is a clear account of client compatibility findings for the release owner. Questions to ask include which representative environments differ materially, who resolves browser-policy regressions, and how a failing client check affects the rollout decision. Listen for indicators such as testing only on administrators' devices, regional URL blocks discovered after release, and unsupported browser changes introduced without regression coverage.

Test cases:

- `99.50.030.700.010.010` Verify supported browsers and cookies in Dynamics 365 Contact Center — Prerequisite: a representative desktop. Design only.
- `99.50.030.700.010.020` Verify URL access and device requirements in Dynamics 365 Contact Center — Prerequisite: the allow list from the system requirements article. Design only.

#### Regression-test the embedded CRM experience in Dynamics 365 Contact Center (99.50.030.700.020)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/set-up-embedded-experience-servicenow
https://learn.microsoft.com/en-us/dynamics365/contact-center/implement/system-requirements-contact-center

A release tester reviews the embedded contact center experience when an update may affect a non-Microsoft CRM used by representatives. In Dynamics 365 Contact Center, the review covers the conversation widget and the default contact center configuration. The tester relates the widget arrangement to the embedding configuration in the CRM. Contact center and CRM responsibilities need to be understood together because the representative works across both surfaces. A configured widget should not be treated as proof that the full customer interaction works after the update. Missing access, loading problems, or inconsistent embedding settings need referral to the responsible platform owner. This task checks the integration context rather than changing the CRM configuration during regression review. The outcome supports a coordinated release decision and a clear handoff of integration defects. Questions to ask include which representative activities depend on the embedded experience, who owns failures that cross the CRM and contact center boundary, and what rollback decision applies when the widget no longer loads as expected. Listen for indicators such as each platform team blaming the other, changes released independently, and testing that stops at configuration visibility without reviewing the representative experience.

Test cases:

- `99.50.030.700.020.010` Verify the embedded conversation widget in the CRM in Dynamics 365 Contact Center — Prerequisite: the embedded experience is set up, with the System Administrator role in the CRM; the CRM requirements must be met. Design only.

## Deploy software releases (99.50.040.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Project Operations; Sales
- Functional area: Business process catalog > Administer to operate

### Deploy releases in customer engagement apps (99.50.040.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > System administration

### Deploy releases in finance and operations apps (99.50.040.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Functional areas > Information technology > Applications > System administration

## Retire and decommission software (99.50.050.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Project Operations; Sales
- Functional area: Business process catalog > Administer to operate

### Retire and decommission finance and operations apps (99.50.050.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > System administration

## Migrate to new versions of software (99.50.060.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Project Operations; Sales
- Functional area: Business process catalog > Administer to operate

### Migrate to new versions of finance and operations apps (99.50.060.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > System administration

## Implement new features (99.50.070.000)

- Work item type: Process
- Type: Setup
- Status: 30 - Updated
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Project Operations; Sales; Microsoft 365 Copilot
- Functional area: Business process catalog > Administer to operate

### Implement new features in finance and operations apps (99.50.070.100)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > System administration

### Run a pilot rollout of Microsoft 365 Copilot with early adopters (99.50.070.200)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/copilot/copilot-setup-assign-licenses

IT and adoption teams assign Microsoft 365 Copilot licenses to a small group of early adopters, validate configurations in a test environment, and gather feedback on how users get value. The pilot builds a community of champions and informs the communication plan and license deployment for the rest of the organization.

### Enable Copilot features for Dynamics 365 Finance in Feature management (99.50.070.300)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/copilot/enable-copilot
https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/copilot/enable-copilot-generative-help

Administrators turn on Copilot capabilities in Dynamics 365 Finance, such as generative help and guidance and Copilot summaries, by confirming the Power Platform integration prerequisites and enabling the related features, including those in the Feature management workspace. In supported versions, they can also turn off the conversational Copilot sidecar in Feature management.
