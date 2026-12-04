# Manage workplace compliance (55.30.000.000)

End-to-end process: **Hire to retire** (55.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Microsoft 365 Copilot
- APQC: 7.1 Develop and manage human resources planning, policies, and strategies
- Functional area: Business process catalog > Hire to retire
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/hire-to-retire-manage-occupational-health-safety

In today's dynamic business landscape, the implementation of occupational health and safety processes is essential for maintaining a safe and productive work environment. With Dynamics 365, organizations can streamline and enhance their safety management processes. The defined processes can cover areas such as the following list:

- Hazard identification
- Safety protocol documentation
- Safety condition analysis
- Safety audits
- Staff training
- Injury or illness reporting
- Treatment seeking
- Cost-of-care determination
- Safety communication

These processes collectively contribute to a safer and healthier workplace. When you use Dynamics 365 with Microsoft 365 products, such as Viva Learning or Viva Engage, you can streamline business processes and improve your overall health and safety metrics.

These processes serve a twofold purpose in any organization. First, they ensure the well-being of employees, reducing the risk of workplace accidents and health-related issues. Second, they help organizations meet legal and regulatory requirements, avoid potential liabilities, and enhance their reputation as responsible corporate citizens. Dynamics 365 implementations facilitate the systematic execution of these processes, providing an efficient and centralized platform for managing safety-related data, incidents, and compliance.

One notable advantage of implementing occupational health and safety processes within Dynamics 365 and Microsoft 365 is their flexibility. None of these processes are mandatory prerequisites for the system's operation, allowing organizations to tailor their safety management to their specific needs and timelines. These processes can be easily integrated into the system at any stage of its operation or even incrementally added as the organization evolves. This adaptability ensures that companies can respond to changing safety requirements, growth, and new regulations without major disruptions to their operations. This way, Dynamics 365 becomes a valuable tool for long-term safety and compliance management.


## Identify workplace hazards (55.30.010.000)

- Work item type: Process
- Type: Governance
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Microsoft 365 Copilot
- APQC: 7.1.2 Develop and implement workforce strategy and policies
- Functional area: Business process catalog > Hire to retire

### Use Copilot to help identify workplace hazards (55.30.010.010)

- Work item type: Scenario
- Type: Governance
- Status: 30 - Updated
- Products: Other; Microsoft 365 Copilot
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/microsoft-365/copilot/copilot-overview

Leveraging Copilot within Dynamics 365 Finance and Operations enables organizations to proactively identify workplace hazards by utilizing AI-driven insights and natural language processing. Copilot can analyze historical incident data, compliance records, and real-time inputs from employees to surface potential risks and recommend mitigation strategies. The system supports conversational queries, allowing users to ask about specific hazard types, locations, or compliance requirements, and receive actionable guidance. This scenario streamlines hazard identification, supports regulatory compliance, and enhances overall workplace safety by embedding intelligent assistance directly into operational workflows.

### Use Microsoft Word to manually document workplace hazards (55.30.010.020)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Other
- Menu path: Human resources > Workers > Injury and illness > Injury or illness incidents
- Menu item: HRMInjuryIncident
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance

This scenario involves manually documenting workplace hazards using Microsoft Word, with the potential to store, manage, and reference these documents within Dynamics 365 Finance and Operations. Users can create hazard reports, incident logs, and compliance checklists in Word, then upload or link these documents to relevant worker or location records in Dynamics 365. This approach supports basic documentation and audit trails, ensuring that hazard information is accessible for compliance reviews and operational decision-making. The scenario is straightforward, relying on standard document management capabilities within Dynamics 365.

#### Record and manage injury or illness incidents (Use Microsoft Word to manually document workplace hazards) (55.30.010.020.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Injury and illness > Injury or illness incidents
- Menu item: HRMInjuryIncident
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance

On the Injury or illness incidents page, perform the work that backs "Use Microsoft Word to manually document workplace hazards".

Test cases:

- `55.30.010.020.100.100` Create a Injury or illness incidents record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.010.020.100.200` View a Injury or illness incidents record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.010.020.100.300` Update a Injury or illness incidents record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.010.020.100.400` Delete a Injury or illness incidents record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use Dynamics 365 Human Resources to document workplace hazards (55.30.010.030)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Injury and illness > Injury or illness incidents
- Menu item: HRMInjuryIncident
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-maintain-employee-injury-illness-information

Dynamics 365 Human Resources provides structured tools for documenting workplace hazards, including configurable forms, incident tracking, and compliance reporting. Organizations can record hazard details, assign corrective actions, and monitor resolution status within the HR module. Integration with broader compliance and safety processes ensures that hazard documentation supports regulatory requirements and internal policies. This scenario enables centralized management of hazard data, linking incidents to worker records and facilitating reporting and analytics for safety improvement.

#### Record and manage injury or illness incidents (Use Dynamics 365 Human Resources to document workplace hazards) (55.30.010.030.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Injury and illness > Injury or illness incidents
- Menu item: HRMInjuryIncident
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-maintain-employee-injury-illness-information

On the Injury or illness incidents page, perform the work that backs "Use Dynamics 365 Human Resources to document workplace hazards".

Test cases:

- `55.30.010.030.100.100` Create a Injury or illness incidents record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.010.030.100.200` View a Injury or illness incidents record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.010.030.100.300` Update a Injury or illness incidents record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.010.030.100.400` Delete a Injury or illness incidents record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

## Document safety protocols (55.30.020.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 7.1.2 Develop and implement workforce strategy and policies
- Functional area: Business process catalog > Hire to retire

Documenting safety protocols in Dynamics 365 finance and operations apps allows organizations to maintain a repository of safety policies, procedures, and compliance requirements. The system can link protocols to training records, incident management, and audit processes, ensuring that employees have access to up-to-date safety information.

### Define safety protocols in Dynamics 365 Human Resources (55.30.020.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Injury and illness > Injury or illness incidents
- Menu item: HRMInjuryIncident
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-maintain-employee-injury-illness-information

Defining safety protocols in Dynamics 365 Human Resources enables organizations to establish, document, and maintain workplace safety standards directly within the HR module. This scenario supports the creation of safety policies, procedures, and compliance requirements, ensuring that all employees are aware of and adhere to regulatory and organizational safety guidelines. The system allows for version control, audit trails, and integration with employee records, facilitating training assignments and acknowledgment tracking. This process is essential for maintaining a safe work environment and meeting legal obligations for occupational health and safety.

#### Record and manage injury or illness incidents (Define safety protocols in Dynamics 365 Human Resources) (55.30.020.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Injury and illness > Injury or illness incidents
- Menu item: HRMInjuryIncident
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-maintain-employee-injury-illness-information

On the Injury or illness incidents page, perform the work that backs "Define safety protocols in Dynamics 365 Human Resources".

Test cases:

- `55.30.020.200.100.100` Create a Injury or illness incidents record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.020.200.100.200` View a Injury or illness incidents record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.020.200.100.300` Update a Injury or illness incidents record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.020.200.100.400` Delete a Injury or illness incidents record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure injury and illness classifications (55.30.020.200.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Human resources
- Products: Human Resources
- Menu path: Human resources > Workers > Injury and illness > Injury and illness setup
- Menu item: &mi=Display:HRMInjurySetup
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/en-us/dynamics365/human-resources/hr-personnel-set-up-injury-illness-information

Maintain reusable injury and illness types, body parts, treatment types, cost types and outcome types. Keep employee incidents and medical case details out of setup.

Test cases:

- `55.30.020.200.110.100` Create injury and illness types — For each explicitly supplied @injuryTypes row, use its code and Description. Compare an existing exact code without duplicating it; a different meaning is a conflict, not permission to overwrite. Only an absent code follows New through Save; an existing identical row skips directly to the independent comparison steps. No employee or incident data. Stop on validation or uncertain commit responses without replay. Reopen and compare every supplied code and description.
- `55.30.020.200.110.200` Create body parts — For each explicitly supplied @bodyParts row, use its code and Description. Compare an existing exact code without duplicating it; a different meaning is a conflict, not permission to overwrite. Only an absent code follows New through Save; an existing identical row skips directly to the independent comparison steps. No employee or incident data. Stop on validation or uncertain commit responses without replay. Reopen and compare every supplied code and description.
- `55.30.020.200.110.300` Create treatment types — For each explicitly supplied @treatmentTypes row, use its code and Description. Compare an existing exact code without duplicating it; a different meaning is a conflict, not permission to overwrite. Only an absent code follows New through Save; an existing identical row skips directly to the independent comparison steps. No employee or incident data. Stop on validation or uncertain commit responses without replay. Reopen and compare every supplied code and description.
- `55.30.020.200.110.400` Create cost types — For each explicitly supplied @costTypes row, use its code and Description. Compare an existing exact code without duplicating it; a different meaning is a conflict, not permission to overwrite. Only an absent code follows New through Save; an existing identical row skips directly to the independent comparison steps. No employee or incident data. Stop on validation or uncertain commit responses without replay. Reopen and compare every supplied code and description.
- `55.30.020.200.110.500` Create outcome types — For each explicitly supplied @outcomeTypes row, use its code and Description. Compare an existing exact code without duplicating it; a different meaning is a conflict, not permission to overwrite. Only an absent code follows New through Save; an existing identical row skips directly to the independent comparison steps. No employee or incident data. Stop on validation or uncertain commit responses without replay. Reopen and compare every supplied code and description.

### Use item restrictions in Dynamics 365 Supply Chain Management (55.30.020.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance

Item restrictions in Dynamics 365 Supply Chain Management allow organizations to control the usage, movement, and handling of materials and products based on safety, regulatory, or operational requirements. This scenario supports the configuration of restrictions for hazardous materials, controlled substances, or items subject to compliance protocols. The system enforces restrictions during procurement, inventory management, and distribution, ensuring that only authorized personnel can access or process restricted items, and that all handling complies with documented safety procedures.

### Use Material safety data sheets (MSDS) in Dynamics 365 Supply Chain Management (55.30.020.400)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Human resources > Workers > Injury and illness > Injury or illness incidents
- Menu item: HRMInjuryIncident
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-maintain-employee-injury-illness-information

The MSDS scenario in Dynamics 365 Supply Chain Management enables organizations to store, manage, and reference Material Safety Data Sheets for products and materials handled within the supply chain. This functionality ensures that employees and stakeholders have immediate access to safety information, handling instructions, and emergency procedures for hazardous materials. The system supports linking MSDS documents to inventory items, automating compliance checks, and facilitating regulatory reporting.

#### Record and manage injury or illness incidents (Use Material safety data sheets (MSDS) in Dynamics 365 Supply Chain Management) (55.30.020.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Human resources > Workers > Injury and illness > Injury or illness incidents
- Menu item: HRMInjuryIncident
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-maintain-employee-injury-illness-information

On the Injury or illness incidents page, perform the work that backs "Use Material safety data sheets (MSDS) in Dynamics 365 Supply Chain Management".

Test cases:

- `55.30.020.400.100.100` Create a Injury or illness incidents record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.020.400.100.200` View a Injury or illness incidents record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.020.400.100.300` Update a Injury or illness incidents record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.020.400.100.400` Delete a Injury or illness incidents record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use jobs to identify jobs for safety in Dynamics 365 Human Resources (55.30.020.500)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Jobs > Jobs
- Menu item: HcmJobList
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/commerce/tasks/create-pos-permission-groups; https://learn.microsoft.com/dynamics365/human-resources/benefit-bulk; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-define-jobs; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-departments-jobs-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-jobs; https://learn.microsoft.com/dynamics365/human-resources/prorate-contributions

This scenario enables organizations to classify and identify jobs with specific safety requirements within Dynamics 365 Human Resources. By tagging jobs with safety attributes, organizations can ensure that appropriate safety protocols, training, and compliance measures are applied to roles with elevated risk. The system supports automated assignment of safety training, monitoring of compliance status, and reporting on job-related safety metrics.

#### Manage jobs (Use jobs to identify jobs for safety in Dynamics 365 Human Resources) (55.30.020.500.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Jobs > Jobs
- Menu item: HcmJobList
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/commerce/tasks/create-pos-permission-groups; https://learn.microsoft.com/dynamics365/human-resources/benefit-bulk; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-define-jobs; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-departments-jobs-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-jobs; https://learn.microsoft.com/dynamics365/human-resources/prorate-contributions

On the Job page, perform the work that backs "Use jobs to identify jobs for safety in Dynamics 365 Human Resources".

Test cases:

- `55.30.020.500.100.100` Create a Job record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.020.500.100.200` View a Job record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.020.500.100.300` Update a Job record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.020.500.100.400` Delete a Job record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use skills to track safety information in Dynamics 365 Human Resources (55.30.020.600)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Setup > Competencies > Skills
- Menu item: HcmSkill
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-develop-enter-skills; https://learn.microsoft.com/dynamics365/human-resources/hr-develop-map-skills; https://learn.microsoft.com/dynamics365/human-resources/hr-develop-skills

Tracking safety-related skills in Dynamics 365 Human Resources allows organizations to record employee certifications, training completions, and competencies related to workplace safety. The system supports automated reminders for recertification, reporting on skill gaps, and integration with compliance audits. This ensures that only qualified personnel are assigned to roles requiring specific safety skills.

#### Set up skills (Use skills to track safety information in Dynamics 365 Human Resources) (55.30.020.600.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Setup > Competencies > Skills
- Menu item: HcmSkill
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-develop-enter-skills; https://learn.microsoft.com/dynamics365/human-resources/hr-develop-map-skills; https://learn.microsoft.com/dynamics365/human-resources/hr-develop-skills

On the Skills page, perform the work that backs "Use skills to track safety information in Dynamics 365 Human Resources".

Test cases:

- `55.30.020.600.100.200` View a Skills record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Manually document saftey protocols using Microsoft Word (55.30.020.700)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance

Manually documenting safety protocols using Microsoft Word involves creating, updating, and distributing safety documentation outside of the Dynamics 365 platform. These documents can be stored in SharePoint or other document management systems and referenced as needed for compliance, training, or audit purposes. While not integrated with Dynamics 365, manual documentation remains a common practice for organizations with unique or evolving safety requirements.

## Audit workplace for safety (55.30.030.000)

- Work item type: Process
- Type: Governance
- Status: 40 - Published
- Products: Human Resources
- APQC: 7.1.2 Develop and implement workforce strategy and policies
- Functional area: Business process catalog > Hire to retire

Auditing workplace safety in Dynamics 365 finance and operations apps involves scheduling and tracking safety inspections, recording findings, and managing corrective actions. The system can automate audit workflows, generate compliance reports, and support regulatory submissions.

### Analyze workplace conditions in Dynamics 365 Human Resources (55.30.030.100)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Injury and illness > Injury or illness incidents
- Menu item: HRMInjuryIncident
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-maintain-employee-injury-illness-information

This scenario involves systematically assessing workplace environments to identify potential hazards, ensure compliance with safety regulations, and promote a culture of safety. Using Dynamics 365 finance and operations apps, organizations can document findings, assign corrective actions, and monitor resolution progress. The process typically includes scheduling inspections, recording observations, and generating reports for management review. Integration with Human Resources modules allows for tracking incidents and linking them to specific locations, departments, or worker records.

#### Record and manage injury or illness incidents (Analyze workplace conditions in Dynamics 365 Human Resources) (55.30.030.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Injury and illness > Injury or illness incidents
- Menu item: HRMInjuryIncident
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-maintain-employee-injury-illness-information

On the Injury or illness incidents page, perform the work that backs "Analyze workplace conditions in Dynamics 365 Human Resources".

Test cases:

- `55.30.030.100.100.100` Create a Injury or illness incidents record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.030.100.100.200` View a Injury or illness incidents record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.030.100.100.300` Update a Injury or illness incidents record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.030.100.100.400` Delete a Injury or illness incidents record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Interview witnesses for an incident and track results on an Injury or illness case in Dynamics 365 Human Resources (55.30.030.200)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Injury and illness > Injury or illness incidents
- Menu item: HRMInjuryIncident
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-maintain-employee-injury-illness-information

This scenario enables organizations to record details of workplace incidents, interview witnesses, and track the progress of injury or illness cases. Dynamics 365 Human Resources provides case management tools to log incident details, attach supporting documentation, and monitor follow-up actions. The system can generate compliance reports and facilitate communication between HR, safety officers, and external agencies.

#### Record and manage injury or illness incidents (Interview witnesses for an incident and track results on an Injury or illness case in Dynamics 365 Human Resources) (55.30.030.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Injury and illness > Injury or illness incidents
- Menu item: HRMInjuryIncident
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-maintain-employee-injury-illness-information

On the Injury or illness incidents page, perform the work that backs "Interview witnesses for an incident and track results on an Injury or illness case in Dynamics 365 Human Resources".

Test cases:

- `55.30.030.200.100.100` Create a Injury or illness incidents record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.030.200.100.200` View a Injury or illness incidents record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.030.200.100.300` Update a Injury or illness incidents record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.030.200.100.400` Delete a Injury or illness incidents record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Prepare for an external audit by (OSHA) with Dynamics 365 Human Resources (55.30.030.300)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Injury and illness > Injury or illness incidents
- Menu item: HRMInjuryIncident
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-maintain-employee-injury-illness-information

Organizations use Dynamics 365 Human Resources to prepare for external audits by regulatory bodies such as OSHA. The system can store compliance documentation, track audit findings, and manage remediation activities. Automated workflows help ensure timely completion of audit-related tasks and facilitate communication with auditors.

#### Record and manage injury or illness incidents (Prepare for an external audit by (OSHA) with Dynamics 365 Human Resources) (55.30.030.300.100)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Injury and illness > Injury or illness incidents
- Menu item: HRMInjuryIncident
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-maintain-employee-injury-illness-information

On the Injury or illness incidents page, perform the work that backs "Prepare for an external audit by (OSHA) with Dynamics 365 Human Resources".

Test cases:

- `55.30.030.300.100.100` Create a Injury or illness incidents record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.030.300.100.200` View a Injury or illness incidents record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.030.300.100.300` Update a Injury or illness incidents record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.030.300.100.400` Delete a Injury or illness incidents record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use the Audit workbench cases to perform an internal safety audit in Dynamics 365 Human Resources (55.30.030.400)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Injury and illness > Injury or illness incidents
- Menu item: HRMInjuryIncident
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-maintain-employee-injury-illness-information

Dynamics 365 Human Resources provides an Audit Workbench for managing internal safety audits. Users can create audit cases, assign responsibilities, track findings, and monitor corrective actions. The system supports documentation of audit results and integration with compliance reporting.

#### Record and manage injury or illness incidents (Use the Audit workbench cases to perform an internal safety audit in Dynamics 365 Human Resources) (55.30.030.400.100)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Injury and illness > Injury or illness incidents
- Menu item: HRMInjuryIncident
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-maintain-employee-injury-illness-information

On the Injury or illness incidents page, perform the work that backs "Use the Audit workbench cases to perform an internal safety audit in Dynamics 365 Human Resources".

Test cases:

- `55.30.030.400.100.100` Create a Injury or illness incidents record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.030.400.100.200` View a Injury or illness incidents record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.030.400.100.300` Update a Injury or illness incidents record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.030.400.100.400` Delete a Injury or illness incidents record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Perform a routine screening (drug test) with Dynamics 365 Human Resources (55.30.030.500)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Injury and illness > Injury or illness incidents
- Menu item: HRMInjuryIncident
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-maintain-employee-injury-illness-information

Routine screenings, such as drug tests, can be managed in Dynamics 365 Human Resources by scheduling tests, recording results, and linking outcomes to worker records. The system can automate notifications, track compliance, and generate reports for regulatory purposes.

#### Record and manage injury or illness incidents (Perform a routine screening (drug test) with Dynamics 365 Human Resources) (55.30.030.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Injury and illness > Injury or illness incidents
- Menu item: HRMInjuryIncident
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-maintain-employee-injury-illness-information

On the Injury or illness incidents page, perform the work that backs "Perform a routine screening (drug test) with Dynamics 365 Human Resources".

Test cases:

- `55.30.030.500.100.100` Create a Injury or illness incidents record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.030.500.100.200` View a Injury or illness incidents record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.030.500.100.300` Update a Injury or illness incidents record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.030.500.100.400` Delete a Injury or illness incidents record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

## Report an injury or illness (55.30.100.000)

- Work item type: Process
- Type: Governance
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 7.1.2 Develop and implement workforce strategy and policies
- Functional area: Business process catalog > Hire to retire

Reporting injuries or illnesses in Dynamics 365 finance and operations apps enables organizations to log incidents, track case management, and ensure regulatory compliance. The system supports workflows for notification, investigation, and resolution, integrating with HR and safety modules.

### Create an injury or illness case in Dynamics 365 Human Resources (55.30.100.100)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Injury and illness > Injury or illness incidents
- Menu item: HRMInjuryIncident
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-maintain-employee-injury-illness-information

This scenario typically involves the initiation and management of injury or illness cases directly within Dynamics 365 Human Resources (Dynamics 365 HR). The process begins when an incident is reported, triggering the creation of a case record that captures all relevant details—such as the affected worker, incident date, location, nature of the injury or illness, and any immediate actions taken. Dynamics 365 HR supports workflows for documenting the incident, assigning responsibilities for investigation, tracking compliance with regulatory requirements (such as OSHA reporting), and managing follow-up activities like medical evaluations, return-to-work planning, and corrective actions. The system enables secure storage of sensitive health information, links cases to worker records, and provides dashboards for monitoring case status and compliance metrics. Integration with other modules (e.g., payroll, time & attendance) ensures that any impact on worker status or compensation is reflected across the organization. This scenario is designed to help organizations maintain a safe workplace, comply with legal obligations, and support employee well-being.

#### Record and manage injury or illness incidents (Create an injury or illness case in Dynamics 365 Human Resources) (55.30.100.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Injury and illness > Injury or illness incidents
- Menu item: HRMInjuryIncident
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-maintain-employee-injury-illness-information

On the Injury or illness incidents page, perform the work that backs "Create an injury or illness case in Dynamics 365 Human Resources".

Test cases:

- `55.30.100.100.100.100` Create a Injury or illness incidents record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.100.100.100.200` View a Injury or illness incidents record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.100.100.100.300` Update a Injury or illness incidents record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.100.100.100.400` Delete a Injury or illness incidents record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Create cases to manage injury or illness incidents in Dynamics 365 Customer Service (55.30.100.500)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Customer Service
- Menu path: Human resources > Workers > Injury and illness > Injury or illness incidents
- Menu item: HRMInjuryIncident
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance

This scenario involves leveraging Dynamics 365 Customer Service to manage injury or illness cases as service requests or support tickets. When an incident occurs, a case is created in Dynamics 365 Customer Service, capturing details such as the affected employee, incident type, and required follow-up actions. The system enables assignment of cases to appropriate personnel (e.g., HR, safety officers), tracks progress through resolution workflows, and facilitates communication between stakeholders. Integration with knowledge bases and regulatory compliance modules ensures that best practices are followed and documentation is complete. The platform supports escalation, automated notifications, and analytics to monitor trends and identify areas for improvement. This approach is often used when organizations want to centralize incident management and leverage customer service capabilities for internal support processes.

#### Record and manage injury or illness incidents (Create cases to manage injury or illness incidents in Dynamics 365 Customer Service) (55.30.100.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Customer Service
- Menu path: Human resources > Workers > Injury and illness > Injury or illness incidents
- Menu item: HRMInjuryIncident
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance

On the Injury or illness incidents page, perform the work that backs "Create cases to manage injury or illness incidents in Dynamics 365 Customer Service".

Test cases:

- `55.30.100.500.100.100` Create a Injury or illness incidents record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.100.500.100.200` View a Injury or illness incidents record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.100.500.100.300` Update a Injury or illness incidents record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.100.500.100.400` Delete a Injury or illness incidents record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

## Verify employment (55.30.200.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- APQC: 7.1.2 Develop and implement workforce strategy and policies
- Functional area: Business process catalog > Hire to retire

Verifying employment in Dynamics 365 finance and operations apps involves confirming worker status, employment dates, and job assignments. The system can generate employment verification letters, support compliance checks, and provide audit trails for regulatory purposes.

### Generate employee verification letter in Dynamics 365 Human Resources (55.30.200.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

In Dynamics 365 Finance, the "Generate Employee Verification Letter" scenario enables authorized HR users to produce standardized employment verification letters for current or former employees. These letters typically confirm employment status, job title, dates of employment, and other relevant details. The process leverages worker records maintained in Dynamics 365 Human Resources, ensuring that the information is accurate and up-to-date. The system can automate letter generation based on predefined templates, reducing manual effort and supporting compliance with organizational and regulatory requirements.

#### Manage worker records (Generate employee verification letter in Dynamics 365 Human Resources) (55.30.200.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

On the Workers (Active, All legal entities) page, perform the work that backs "Generate employee verification letter in Dynamics 365 Human Resources".

Test cases:

- `55.30.200.100.100.100` Create a Workers (Active, All legal entities) record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.200.100.100.200` View a Workers (Active, All legal entities) record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.200.100.100.300` Update a Workers (Active, All legal entities) record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.200.100.100.400` Delete a Workers (Active, All legal entities) record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Manually confirm employee verification information with Dynamics 365 Human Resources (55.30.200.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

The "Manually Confirm Employee Verification Information" scenario in Dynamics 365 Finance allows HR personnel or managers to access and validate employment details for a worker. This may involve reviewing records such as job title, employment dates, and status, and confirming the accuracy of information before responding to external verification requests. The process supports compliance and audit requirements by ensuring that only authorized users can access and confirm sensitive employment data.

#### Manage worker records (Manually confirm employee verification information with Dynamics 365 Human Resources) (55.30.200.200.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

On the Workers (Active, All legal entities) page, perform the work that backs "Manually confirm employee verification information with Dynamics 365 Human Resources".

Test cases:

- `55.30.200.200.100.100` Create a Workers (Active, All legal entities) record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.200.200.100.200` View a Workers (Active, All legal entities) record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.200.200.100.300` Update a Workers (Active, All legal entities) record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.200.200.100.400` Delete a Workers (Active, All legal entities) record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use Manager self-service to verify employment information in Dynamics 365 Human Resources (55.30.200.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Human Resources
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance

The "Manager Self-Service to Verify Employment Information" scenario in Dynamics 365 Finance empowers managers to independently access employment details for their direct reports. Through secure self-service portals, managers can view and verify information such as job titles, employment dates, and current status, supporting internal compliance and operational needs. This scenario streamlines HR processes by reducing reliance on centralized HR staff for routine verification tasks.

## Update worker information (55.30.300.000)

- Work item type: Process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- APQC: 7.1.2 Develop and implement workforce strategy and policies
- Functional area: Business process catalog > Hire to retire
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/hire-to-retire-update-employee-records

Updating worker information in Dynamics 365 finance and operations apps allows HR teams to maintain accurate employee records, including personal details, job assignments, and status changes. The system supports integration with payroll, benefits, and compliance modules, ensuring that updates are reflected across all relevant processes.

### Make changes directly to a worker record in Dynamics 365 Human Resources (55.30.300.100)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

In Microsoft Dynamics 365 Finance & Operations, the ability to make changes directly to a worker record is a core HR function. This scenario enables authorized HR personnel or administrators to update key worker information—such as personal details, employment status, job assignments, and compliance attributes—within the Dynamics 365 Human Resources module. These updates ensure that the system maintains accurate, up-to-date records for all employees, supporting downstream processes like workflow approvals, expense reimbursements, and payroll journal entries. The process typically involves navigating to the worker profile, editing relevant fields, and saving changes, which are then reflected across integrated modules and reporting structures. This direct update capability is essential for maintaining compliance, supporting organizational changes, and enabling efficient HR operations.

#### Manage worker records (Make changes directly to a worker record in Dynamics 365 Human Resources) (55.30.300.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

On the Workers (Active, All legal entities) page, perform the work that backs "Make changes directly to a worker record in Dynamics 365 Human Resources".

Test cases:

- `55.30.300.100.100.100` Create a Workers (Active, All legal entities) record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.300.100.100.200` View a Workers (Active, All legal entities) record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.300.100.100.300` Update a Workers (Active, All legal entities) record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.300.100.100.400` Delete a Workers (Active, All legal entities) record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Retail and Commerce > Employees > Workers (55.30.300.100.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Functional area: Functional areas > Human resources > Human resources > Organization chart

Exact source-grounded definition owner; child cases distinguish typed Read from input preparation and do not infer a UI route.

Test cases:

- `55.30.300.100.110.100` Typed Read: Review one exact typed definition — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. Use the exact identity, fields and negative boundaries below; a source capture is not a certification of a future runtime result.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-workers-d6689987c56368v0 version: 2.0-typed-source description: Use for exact RetailStaffs definition-source review and explicitly supplied typed input preparation, retaining separate UI and runtime authority. metadata: kind: deliverable-skill schemaVersion: 2.0-typed-source microsoftId: d6689987c56368v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Supply Chain Management aliases: - d6689987c56368v0 ---  # Retail and Commerce > Employees > Workers  ## Description  Review the exact RetailStaffs definition identity and its explicitly requested typed inputs in the accepted Retail and Commerce > Employees > Workers context. This is a source-review alternative; the accepted catalog Description remains blank in the retained row binding.  ## Execution contract  Menu path: `Retail and Commerce > Employees > Workers` Menu item: `&mi=Display:RetailWorkers`  ## Typed entity source alternative  Exact discovered entity set `RetailStaffs` / AOT `RetailStaffEntity`. Accepted catalog menu `&mi=Display:RetailWorkers` is preserved as context, not a proved entity-to-UI alias or verified accessible route. Existing supported Create/Update/Delete, manuals, selectors, variables and readiness gates are not replaced. This source alternative does not enable an API route or substitute it for existing UI transport. Separate authority/transport review precedes any record access; public write contracts and native permissions are independent of metadata flags. No new BPC owner, process rows or graph edge is assigned.  Preserve requested product, configuration, localization and feature gates:  - Products MS BPC: `Supply Chain Management`  This root is global. Its complete key is `PersonnelNumber`; do not invent `dataAreaId`, use captured currentCompany as an identity segment or assume a company-scoped row. A tool connection/company context is not a new global record key. A similarly named Company field remains a field, not legal-entity key scope.  ### Typed key and requested-field contract  Input names below are SOURCE bindings, not discovered UI control IDs. Preserve omission versus intentionally blank/null/false/zero. Missing required/editable flags remain unknown, not false; IsReadOnly=true with IsEditableOnCreate=true preserves a create-only identity, not an update setter or a public-write grant. MaxLength0 is not a known business limit. A missing enum map is an unresolved domain, not NoYes.  | Exact field/input | Returned type and constraints | Identity | |---|---|---| | `PersonnelNumber` / `@PersonnelNumber` | Type="String"; IsRequired=true; IsReadOnly=true; IsEditableOnCreate=true; MaxLength=25 | complete primary key | | `EmploymentType` / `@EmploymentType` | Type="Enum"; EnumType="RetailCashierSalesPersonOther"; EnumNamespace="Microsoft.Dynamics.DataEntities" | explicit requested assignment/comparison | | `NameOnReceipt` / `@NameOnReceipt` | Type="String"; MaxLength=15 | explicit requested assignment/comparison | | `CultureName` / `@CultureName` | Type="String"; MaxLength=7 | explicit requested assignment/comparison | | `LayoutId` / `@LayoutId` | Type="String"; MaxLength=10 | explicit requested assignment/comparison |  ### Review one exact typed definition  Operation key: `source:d6689987c56368v0:typed-read`  Expected result: A separately authorized source-review plan resolves the full typed identity and compares only the caller-requested configuration projection, reporting missing/ambiguous/inaccessible outcomes without broadening. This operation is not an enabled API dispatcher or proof of values/persistence.  - 1. Obtain explicit approved definition intent, scope and every complete primary-key input: `PersonnelNumber`. Check the exact input types, lengths and returned enum domains; do not synthesize missing keys or choose first enum values. - 2. Reconcile the separately reviewed query transport with exact discovered entity set `RetailStaffs` and its current field contract. Retain the accepted menu independently; do not invent UI control IDs or use this as a route around a restricted form. - 3. Prepare a bounded equality predicate over ALL key inputs and project ONLY `PersonnelNumber`, `EmploymentType`, `NameOnReceipt`, `CultureName`, `LayoutId` with explicit table/column aliases. For an authorized future data_find_entities_sql call, encode caller literals with the actual tool contract rather than unescaped concatenation. No SELECT *, broadening after a miss, secret/opaque-content projection or implicit cross-company access. - 4. Respect global versus company-specific identity above. Only after separate record-read authority, resolve the exact full identity and allowed requested fields; report zero, multiple, inaccessible or mismatching results explicitly, never select the first row or create a missing parameter singleton. - 5. Compare each explicitly requested value without coercing types, substituting names for internal references, assuming omitted flags, or treating labels as keys. Keep source field limits separate from valid business reference/domain rules. - 6. Return the exact identity, bounded requested comparisons and unresolved reference/domain/transport constraints. A definition comparison does not imply activation, synchronization, account provisioning, policy application, operational validity or write permission.  ### Subject-specific source procedure  - 1. Use the discovered RetailStaffs/RetailStaffEntity contract, not the unrelated Retail workers fuzzy store/kit/image suggestions. Read exact global PersonnelNumber required String<=25/read-only-update/editable-create. - 2. Actual HCMWorkerEntity relationship is ExactlyOne via PersonnelNumber; this is retail staff configuration for a matching worker, NOT creation/hiring of a new employee or proof of that worker's existence. - 3. EmploymentType is exactly Cashier0/SalesPerson1/Other2. NameOnReceipt<=15, CultureName<=7 and LayoutId<=10 preserve exact requested strings; RetailTillLayout relationship is ZeroOne via LayoutId. - 4. Exclude ExternalIdentifier, ExternalName/UPN, ExternalSubIdentifier, ExternalIdentityAlias and Image from generic reads/logging. No external identity provisioning, worker query, POS role/permission assignment or staff activation was performed.  ### Prepare explicit typed inputs without dispatch  Operation key: `source:d6689987c56368v0:prepare-typed-inputs`  Expected result: An omission-aware typed key/input worksheet ready for separate route/reference/owner review, with existing supported Create retained and no callable CUD shell, transport activation or record mutation.  - 1. Preserve every complete key and explicit caller assignment. The bounded basic-header field map is `PersonnelNumber`, `EmploymentType`, `NameOnReceipt`, `CultureName`, `LayoutId`; each maps only to the same exact entity field, not a guessed UI control. Include a field only when explicitly supplied or independently proved required; never fill a reference/domain gap with blank/null/zero. - 2. Resolve the subject-specific references, requiredness, allocation and policy constraints below before treating a worksheet as a permitted payload. Keep create-only identity flags intact and do not rekey an existing record. An empty Relationships map does not prove a resolver or absence of dependencies. - 3. Retain only the requested supported enum values and exact typed strings/numbers; do not include activation, secret/opaque content, membership, initialization or business-action fields to make the header appear complete. - 4. A future separately reviewed and authorized write route requires current public field membership/permissions, exact-key collision and before-image checks, no overwrite or blind uncertain retry, then independent full requested-field comparison on the same identity. These are prospective safeguards, not historical persistence evidence or permission granted by this source.  These are concrete payload field/input mappings for a future separately authorized and reviewed basic-header route, not a claim that every business-required field, reference, write permission or persistence contract is complete. Preserve existing supported Create; omit unrequested fields rather than send defaults/nulls. Read-before-write the exact key, do not overwrite collisions or blindly retry uncertain mutations; independently re-read that identity and compare every requested assignment after a future permitted write. This packet did not execute those steps.  ## Typed source continuation constraints  Actual worker and layout resolution, employment/POS context, identity/security policy and public write permission remain unverified; never use this as a worker-onboarding or role-grant contract.  Use the fresh exact identity/key/company/projection contract and field validation in case 55.30.300.100.110.110 before constructing a typed Read. The pinned futureQueryShape is illustrative, not runnable parameter syntax; do not execute it unchanged or infer absent metadata flags.
- `55.30.300.100.110.110` Prepare: Prepare explicit typed inputs without dispatch — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-workers-d6689987c56368v0 version: 2.0-typed-source description: Use for exact RetailStaffs definition-source review and explicitly supplied typed input preparation, retaining separate UI and runtime authority. metadata: kind: deliverable-skill schemaVersion: 2.0-typed-source microsoftId: d6689987c56368v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Supply Chain Management aliases: - d6689987c56368v0 ---  # Retail and Commerce > Employees > Workers  ## Description  Review the exact RetailStaffs definition identity and its explicitly requested typed inputs in the accepted Retail and Commerce > Employees > Workers context. This is a source-review alternative; the accepted catalog Description remains blank in the retained row binding.  ## Execution contract  Menu path: `Retail and Commerce > Employees > Workers` Menu item: `&mi=Display:RetailWorkers`  ## Typed entity source alternative  Exact discovered entity set `RetailStaffs` / AOT `RetailStaffEntity`. Accepted catalog menu `&mi=Display:RetailWorkers` is preserved as context, not a proved entity-to-UI alias or verified accessible route. Existing supported Create/Update/Delete, manuals, selectors, variables and readiness gates are not replaced. This source alternative does not enable an API route or substitute it for existing UI transport. Separate authority/transport review precedes any record access; public write contracts and native permissions are independent of metadata flags. No new BPC owner, process rows or graph edge is assigned.  Preserve requested product, configuration, localization and feature gates:  - Products MS BPC: `Supply Chain Management`  This root is global. Its complete key is `PersonnelNumber`; do not invent `dataAreaId`, use captured currentCompany as an identity segment or assume a company-scoped row. A tool connection/company context is not a new global record key. A similarly named Company field remains a field, not legal-entity key scope.  ### Typed key and requested-field contract  Input names below are SOURCE bindings, not discovered UI control IDs. Preserve omission versus intentionally blank/null/false/zero. Missing required/editable flags remain unknown, not false; IsReadOnly=true with IsEditableOnCreate=true preserves a create-only identity, not an update setter or a public-write grant. MaxLength0 is not a known business limit. A missing enum map is an unresolved domain, not NoYes.  | Exact field/input | Returned type and constraints | Identity | |---|---|---| | `PersonnelNumber` / `@PersonnelNumber` | Type="String"; IsRequired=true; IsReadOnly=true; IsEditableOnCreate=true; MaxLength=25 | complete primary key | | `EmploymentType` / `@EmploymentType` | Type="Enum"; EnumType="RetailCashierSalesPersonOther"; EnumNamespace="Microsoft.Dynamics.DataEntities" | explicit requested assignment/comparison | | `NameOnReceipt` / `@NameOnReceipt` | Type="String"; MaxLength=15 | explicit requested assignment/comparison | | `CultureName` / `@CultureName` | Type="String"; MaxLength=7 | explicit requested assignment/comparison | | `LayoutId` / `@LayoutId` | Type="String"; MaxLength=10 | explicit requested assignment/comparison |  ### Review one exact typed definition  Operation key: `source:d6689987c56368v0:typed-read`  Expected result: A separately authorized source-review plan resolves the full typed identity and compares only the caller-requested configuration projection, reporting missing/ambiguous/inaccessible outcomes without broadening. This operation is not an enabled API dispatcher or proof of values/persistence.  - 1. Obtain explicit approved definition intent, scope and every complete primary-key input: `PersonnelNumber`. Check the exact input types, lengths and returned enum domains; do not synthesize missing keys or choose first enum values. - 2. Reconcile the separately reviewed query transport with exact discovered entity set `RetailStaffs` and its current field contract. Retain the accepted menu independently; do not invent UI control IDs or use this as a route around a restricted form. - 3. Prepare a bounded equality predicate over ALL key inputs and project ONLY `PersonnelNumber`, `EmploymentType`, `NameOnReceipt`, `CultureName`, `LayoutId` with explicit table/column aliases. For an authorized future data_find_entities_sql call, encode caller literals with the actual tool contract rather than unescaped concatenation. No SELECT *, broadening after a miss, secret/opaque-content projection or implicit cross-company access. - 4. Respect global versus company-specific identity above. Only after separate record-read authority, resolve the exact full identity and allowed requested fields; report zero, multiple, inaccessible or mismatching results explicitly, never select the first row or create a missing parameter singleton. - 5. Compare each explicitly requested value without coercing types, substituting names for internal references, assuming omitted flags, or treating labels as keys. Keep source field limits separate from valid business reference/domain rules. - 6. Return the exact identity, bounded requested comparisons and unresolved reference/domain/transport constraints. A definition comparison does not imply activation, synchronization, account provisioning, policy application, operational validity or write permission.  ### Subject-specific source procedure  - 1. Use the discovered RetailStaffs/RetailStaffEntity contract, not the unrelated Retail workers fuzzy store/kit/image suggestions. Read exact global PersonnelNumber required String<=25/read-only-update/editable-create. - 2. Actual HCMWorkerEntity relationship is ExactlyOne via PersonnelNumber; this is retail staff configuration for a matching worker, NOT creation/hiring of a new employee or proof of that worker's existence. - 3. EmploymentType is exactly Cashier0/SalesPerson1/Other2. NameOnReceipt<=15, CultureName<=7 and LayoutId<=10 preserve exact requested strings; RetailTillLayout relationship is ZeroOne via LayoutId. - 4. Exclude ExternalIdentifier, ExternalName/UPN, ExternalSubIdentifier, ExternalIdentityAlias and Image from generic reads/logging. No external identity provisioning, worker query, POS role/permission assignment or staff activation was performed.  ### Prepare explicit typed inputs without dispatch  Operation key: `source:d6689987c56368v0:prepare-typed-inputs`  Expected result: An omission-aware typed key/input worksheet ready for separate route/reference/owner review, with existing supported Create retained and no callable CUD shell, transport activation or record mutation.  - 1. Preserve every complete key and explicit caller assignment. The bounded basic-header field map is `PersonnelNumber`, `EmploymentType`, `NameOnReceipt`, `CultureName`, `LayoutId`; each maps only to the same exact entity field, not a guessed UI control. Include a field only when explicitly supplied or independently proved required; never fill a reference/domain gap with blank/null/zero. - 2. Resolve the subject-specific references, requiredness, allocation and policy constraints below before treating a worksheet as a permitted payload. Keep create-only identity flags intact and do not rekey an existing record. An empty Relationships map does not prove a resolver or absence of dependencies. - 3. Retain only the requested supported enum values and exact typed strings/numbers; do not include activation, secret/opaque content, membership, initialization or business-action fields to make the header appear complete. - 4. A future separately reviewed and authorized write route requires current public field membership/permissions, exact-key collision and before-image checks, no overwrite or blind uncertain retry, then independent full requested-field comparison on the same identity. These are prospective safeguards, not historical persistence evidence or permission granted by this source.  These are concrete payload field/input mappings for a future separately authorized and reviewed basic-header route, not a claim that every business-required field, reference, write permission or persistence contract is complete. Preserve existing supported Create; omit unrequested fields rather than send defaults/nulls. Read-before-write the exact key, do not overwrite collisions or blindly retry uncertain mutations; independently re-read that identity and compare every requested assignment after a future permitted write. This packet did not execute those steps.  ## Typed source continuation constraints  Actual worker and layout resolution, employment/POS context, identity/security policy and public write permission remain unverified; never use this as a worker-onboarding or role-grant contract.  Fresh exact metadata and typed Read shape (supersedes only older field observations, never grants execution authority): { "scope": { "entitySetName": "RetailStaffs", "entityName": "RetailStaff", "aotName": "RetailStaffEntity", "rootTableIsGlobal": true, "rootTableIdIsNotBusinessIdentity": 25012, "observedCompany": "CCUS", "requiredFields": [ "PersonnelNumber" ], "missingEnumDomains": [], "interpretation": "Absent flags are unknown, not false. MaxLength 0/2147483647 are literal observed metadata, not approved payload sizes. No returned domain is invented. RootTableId is never a reference resolver. Public inherited write acceptance was not fetched." }, "readCandidate": { "kind": "read-candidate", "enabled": false, "executed": false, "actualExplicitKeyFields": [ "PersonnelNumber" ], "keyTypes": { "PersonnelNumber": { "Type": "String", "Label": "Operator ID", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 25 } }, "exactIdentityBindings": { "companyIdParameterFromInput": null, "nonCompanyPredicates": [ { "field": "PersonnelNumber", "input": "@PersonnelNumber", "constraintSource": "fieldContract.fields.PersonnelNumber.observed" } ], "everyKeyComponentRequiredForIdentity": true }, "projection": [ "PersonnelNumber", "EmploymentType", "NameOnReceipt", "CultureName", "LayoutId" ], "excludedSecretFields": [], "futureQueryTool": "CXGFOMCP-data_find_entities_sql", "queryInvoked": false, "futureQueryShape": "SELECT TOP 2 e.PersonnelNumber AS [PersonnelNumber], e.EmploymentType AS [EmploymentType], e.NameOnReceipt AS [NameOnReceipt], e.CultureName AS [CultureName], e.LayoutId AS [LayoutId] FROM RetailStaffs e WHERE e.PersonnelNumber = @PersonnelNumber", "futureQueryShapeIsExecutable": false, "placeholderPolicy": "Illustrative typed input markers only, not a parameter API or runnable SQL. Construct literal syntax only after separate authorization and current contract validation. Company-specific dataAreaId is bound through companyId; do not silently omit other keys. For Cross-company only, SELECT dataAreaId and filter its exact value. String/date/guid/enum literals require transport-specific validation.", "companyContext": "Global identity: no synthetic dataAreaId key; captured CCUS is metadata-session context only.", "resultHandling": "No match, denied access, multiple matches or incomplete identity remain explicit; never pick a first row or broaden the scope.", "gates": "Separate read authority, native access and verified source binding required. No business records were read for this research." }, "mutationResearch": { "candidateOnly": true, "enabled": false, "essentialMissingInputs": [ "Explicit existing-worker PersonnelNumber; independent worker existence/reference evidence.", "Approved EmploymentType enum and requested NameOnReceipt/CultureName/LayoutId; independently verified layout.", "External-identity/image handling and authorization if requested; no worker creation or employment mutation inferred.", "Reviewed exact RetailStaffs binding/write transport and native Commerce authority." ], "independentlyVerifiedPublicWriteContract": false, "mandatoryFieldsFromFreshMetadata": [ "PersonnelNumber" ], "fullKeyFieldsRequiredEvenWithoutIsRequiredFlag": [ "PersonnelNumber" ], "note": "Metadata-backed source/input drafting is not approval, dispatch, persistence evidence, readiness, native authority or a supported CRUD implementation." } }

#### Create and configure a ethnic-origin definition in Dynamics 365 Human Resources (55.30.300.100.200)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Human resources
- Products: Human Resources
- Menu path: Human resources > Setup > Ethnic origins
- Menu item: HcmEthnicOrigin
- Functional area: Functional areas > Human resources > Human resources > Organization chart

Maintain the named reference definition and explicitly requested non-key settings, separate from worker records, onboarding execution, personal assignments or employment transactions. The exact definition, with caller-approved description and any explicitly requested EEO mapping, is independently observable; no worker ethnicity has been assigned.

Test cases:

- `55.30.300.100.200.100` Read ethnic-origin definition — The exact definition, with caller-approved description and any explicitly requested EEO mapping, is independently observable; no worker ethnicity has been assigned. Use only the requested supported core definition operation; optional child/localization/recurrence branches require their own evidence.
- `55.30.300.100.200.200` Create ethnic-origin definition — The exact definition, with caller-approved description and any explicitly requested EEO mapping, is independently observable; no worker ethnicity has been assigned. Use only the requested supported core definition operation; optional child/localization/recurrence branches require their own evidence.
- `55.30.300.100.200.300` Update ethnic-origin definition — The exact definition, with caller-approved description and any explicitly requested EEO mapping, is independently observable; no worker ethnicity has been assigned. Use only the requested supported core definition operation; optional child/localization/recurrence branches require their own evidence.

#### Create and configure a HR issuing-agency definition in Dynamics 365 Human Resources (55.30.300.100.300)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Human resources
- Products: Human Resources
- Menu path: Human resources > Setup > Issuing agencies
- Menu item: HcmIssuingAgency
- Functional area: Functional areas > Human resources > Human resources > Organization chart

Maintain the named reference definition and explicitly requested non-key settings, separate from worker records, onboarding execution, personal assignments or employment transactions. The requested agency definition exists with the intended name, without adding personal contacts, identification assignments or unrequested addresses.

Test cases:

- `55.30.300.100.300.100` Read HR issuing-agency definition — The requested agency definition exists with the intended name, without adding personal contacts, identification assignments or unrequested addresses. Use only the requested supported core definition operation; optional child/localization/recurrence branches require their own evidence.
- `55.30.300.100.300.200` Create HR issuing-agency definition — The requested agency definition exists with the intended name, without adding personal contacts, identification assignments or unrequested addresses. Use only the requested supported core definition operation; optional child/localization/recurrence branches require their own evidence.
- `55.30.300.100.300.300` Update HR issuing-agency definition — The requested agency definition exists with the intended name, without adding personal contacts, identification assignments or unrequested addresses. Use only the requested supported core definition operation; optional child/localization/recurrence branches require their own evidence.

#### Create and configure a labor-union definition in Dynamics 365 Human Resources (55.30.300.100.400)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Human resources
- Products: Human Resources
- Menu path: Human Resources > Setup > Unions
- Menu item: HcmUnions
- Functional area: Functional areas > Human resources > Human resources > Organization chart

Maintain the named reference definition and explicitly requested non-key settings, separate from worker records, onboarding execution, personal assignments or employment transactions. The named labor-union definition and requested negotiating flag match; no worker, union membership, bargaining transaction or payroll record was changed.

Test cases:

- `55.30.300.100.400.100` Read labor-union definition — The named labor-union definition and requested negotiating flag match; no worker, union membership, bargaining transaction or payroll record was changed. Use only the requested supported core definition operation; optional child/localization/recurrence branches require their own evidence.
- `55.30.300.100.400.200` Create labor-union definition — The named labor-union definition and requested negotiating flag match; no worker, union membership, bargaining transaction or payroll record was changed. Use only the requested supported core definition operation; optional child/localization/recurrence branches require their own evidence.
- `55.30.300.100.400.300` Update labor-union definition — The named labor-union definition and requested negotiating flag match; no worker, union membership, bargaining transaction or payroll record was changed. Use only the requested supported core definition operation; optional child/localization/recurrence branches require their own evidence.

### Make updates to worker information through Employee Self-Service in Dynamics 365 Human Resources (55.30.300.200)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

Employee Self-Service in Dynamics 365 Human Resources empowers workers to manage and update their own personal information, such as contact details, emergency contacts, and compliance documentation, directly within the system. This scenario streamlines HR operations by reducing administrative overhead and ensuring data accuracy, as employees can promptly update their records when changes occur. The self-service portal is designed with user-friendly interfaces and built-in validation to support compliance and data integrity. Updates made via Employee Self-Service are automatically reflected in the worker’s profile and can trigger relevant workflows, such as notifications to HR or updates to payroll and benefits systems. This capability is a hallmark of modern HR platforms, supporting employee engagement and organizational agility.

#### Manage worker records (Make updates to worker information through Employee Self-Service in Dynamics 365 Human Resources) (55.30.300.200.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

On the Workers (Active, All legal entities) page, perform the work that backs "Make updates to worker information through Employee Self-Service in Dynamics 365 Human Resources".

Test cases:

- `55.30.300.200.100.100` Create a Workers (Active, All legal entities) record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.300.200.100.200` View a Workers (Active, All legal entities) record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.300.200.100.300` Update a Workers (Active, All legal entities) record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.30.300.200.100.400` Delete a Workers (Active, All legal entities) record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

## Manage cases and requests (55.30.400.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Microsoft 365 Copilot
- APQC: 7.1.2 Develop and implement workforce strategy and policies
- Functional area: Business process catalog > Hire to retire

Managing cases and requests in Dynamics 365 finance and operations apps enables organizations to track HR, compliance, and safety cases, assign tasks, and monitor resolution. The system supports workflows for case creation, escalation, and closure, integrating with HR and compliance modules.

### Use cases in Dynamics 365 Human Resources to manage requests (55.30.400.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

In Microsoft Dynamics 365 Finance and Operations, managing cases and requests within Human Resources typically involves leveraging the platform’s case management capabilities to track, resolve, and report on employee-related compliance issues, workplace incidents, and HR service requests. The system enables HR teams to create, assign, and monitor cases, ensuring that each request is routed to the appropriate personnel for resolution. Standard workflows support documentation, escalation, and closure of cases, with integrated reporting for compliance and audit purposes. These processes are designed to ensure regulatory adherence, employee safety, and operational transparency, aligning with best practices for enterprise HR management.

#### Manage HR cases (Use cases in Dynamics 365 Human Resources to manage requests) (55.30.400.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

On the Cases page, perform the work that backs "Use cases in Dynamics 365 Human Resources to manage requests".

Test cases:

- `55.30.400.100.100.200` View a Cases record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use cases in Dynamics 365 Customer Service to manage requests (55.30.400.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Customer Service
- Menu path: Human resources > Workers > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance

#### Manage HR cases (Use cases in Dynamics 365 Customer Service to manage requests) (55.30.400.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Customer Service
- Menu path: Human resources > Workers > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance

On the Cases page, perform the work that backs "Use cases in Dynamics 365 Customer Service to manage requests".

Test cases:

- `55.30.400.200.100.200` View a Cases record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use SharePoint to manage requests (55.30.400.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance

SharePoint integration with Dynamics 365 Finance allows organizations to manage HR-related requests and documentation in a collaborative environment. Typical use cases include storing and sharing compliance documents, onboarding forms, and case files, with automated workflows for approvals and notifications. SharePoint can serve as a repository for HR records, enabling secure access, version control, and audit trails. Integration with Dynamics 365 ensures that relevant HR data is synchronized, supporting seamless collaboration between HR, compliance, and operational teams.

### Use Copilot to manage requests (55.30.400.400)

- Work item type: Scenario
- Type: Transactional
- Status: 30 - Updated
- Products: Other; Microsoft 365 Copilot
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/microsoft-365/copilot/employee-self-service/declarative-agent-overview

Copilot in Dynamics 365 Finance leverages AI to assist HR teams in managing requests, automating responses, and providing insights into compliance and case management. Copilot can help users create, track, and resolve HR cases, suggest actions, and surface relevant documentation. It enhances productivity by automating routine tasks, supporting decision-making, and ensuring compliance through intelligent recommendations and workflow automation.
