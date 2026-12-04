# Analyze HR programs (55.90.000.000)

End-to-end process: **Hire to retire** (55.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 7.7 Manage employee information and analytics
- Functional area: Business process catalog > Hire to retire


## Track employee learning (55.90.010.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 7.7.8 Implement workforce analytics
- Functional area: Business process catalog > Hire to retire

Tracking employee learning in Dynamics 365 Finance & Operations enables organizations to record training activities, certifications, and development plans. The system supports integration with learning management systems, allowing HR to monitor course completion, compliance training, and skill development across the workforce.

### Use the Learning workspace in Dynamics 365 Human Resources to track employee learning (55.90.010.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Training > Courses
- Menu item: HRMCourseListPage
- Functional area: Functional areas > Human resources > Human resources > Training

The Learning workspace in Dynamics 365 Human Resources enables organizations to centrally manage and track employee learning activities, certifications, and development plans. Administrators can assign courses, monitor completion rates, and generate reports on workforce skill development. Employees can view assigned learning paths, enroll in courses, and update their progress. The workspace integrates with other HR modules, supporting compliance tracking, succession planning, and performance management. This scenario typically supports regulatory requirements, internal career growth, and organizational readiness by ensuring employees have access to required and optional training resources.

#### Manage courses (Use the Learning workspace in Dynamics 365 Human Resources to track employee learning) (55.90.010.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Training > Courses
- Menu item: HRMCourseListPage
- Functional area: Functional areas > Human resources > Human resources > Training

On the Courses page, perform the work that backs "Use the Learning workspace in Dynamics 365 Human Resources to track employee learning".

Test cases:

- `55.90.010.100.100.100` Create a Courses record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.90.010.100.100.200` View a Courses record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.90.010.100.100.300` Update a Courses record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.90.010.100.100.400` Delete a Courses record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use Viva Learn and Viva Insights to track employee learning (55.90.010.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Human resources > Human resources > Training

Viva Learn and Viva Insights are Microsoft 365 tools designed to enhance employee learning and well-being. Viva Learn aggregates learning content from various sources, including LinkedIn Learning, Microsoft Learn, and third-party providers, allowing employees to discover, track, and complete courses relevant to their roles. Viva Insights provides analytics on employee engagement, productivity, and learning outcomes. When integrated with Dynamics 365 Human Resources, these tools can offer a holistic view of workforce development, linking learning achievements to HR records and performance metrics.

### Use third-party tools integrated with Dynamics 365 Human Resources to track employee learning (55.90.010.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Training > Courses
- Menu item: HRMCourseListPage
- Functional area: Functional areas > Human resources > Human resources > Training

Organizations may choose to integrate third-party learning management systems (LMS) with Dynamics 365 Human Resources to track employee training, certifications, and compliance. These integrations typically synchronize learning records, course completions, and skill profiles between the LMS and Dynamics 365 HR, enabling unified reporting and analytics. Such integrations support regulatory compliance, talent development, and workforce planning by ensuring learning data is accessible within core HR systems.

#### Manage courses (Use third-party tools integrated with Dynamics 365 Human Resources to track employee learning) (55.90.010.300.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Training > Courses
- Menu item: HRMCourseListPage
- Functional area: Functional areas > Human resources > Human resources > Training

On the Courses page, perform the work that backs "Use third-party tools integrated with Dynamics 365 Human Resources to track employee learning".

Test cases:

- `55.90.010.300.100.100` Create a Courses record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.90.010.300.100.200` View a Courses record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.90.010.300.100.300` Update a Courses record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.90.010.300.100.400` Delete a Courses record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

## Monitor employee satisfaction (55.90.020.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 7.7.8 Implement workforce analytics
- Functional area: Business process catalog > Hire to retire

Monitoring employee satisfaction in Dynamics 365 finance and operations apps involves collecting feedback through surveys, analyzing engagement metrics, and generating reports for HR leadership. The system can automate survey distribution, aggregate responses, and support action planning for workforce improvement.

### Use Microsoft Forms to monitor employee satisfaction (55.90.020.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Menu path: Organization administration > Questionnaires > Design > Questions
- Menu item: KMQuestion
- Functional area: Functional areas > Human resources > Human resources > Employee engagement

Microsoft Forms enables organizations to create custom surveys and questionnaires to gather feedback from employees on various aspects of their work experience, engagement, and satisfaction. Integrated with Dynamics 365 Finance & Operations, Forms can be distributed to targeted employee groups, and responses can be analyzed within Dynamics 365 or exported for further review. This scenario supports continuous improvement by providing actionable insights into workforce sentiment, helping HR teams to identify trends, address concerns, and enhance organizational culture.

#### Design questionnaire questions (Use Microsoft Forms to monitor employee satisfaction) (55.90.020.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Menu path: Organization administration > Questionnaires > Design > Questions
- Menu item: KMQuestion
- Functional area: Functional areas > Human resources > Human resources > Employee engagement

On the Questions page, perform the work that backs "Use Microsoft Forms to monitor employee satisfaction".

Test cases:

- `55.90.020.100.100.100` Create a Questions record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.90.020.100.100.200` View a Questions record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.90.020.100.100.300` Update a Questions record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.90.020.100.100.400` Delete a Questions record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use Viva Glint to monitor employee satisfaction (55.90.020.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Human resources > Human resources > Employee engagement

Viva Glint is a specialized employee engagement platform that integrates with Microsoft 365 and Dynamics 365 to deliver advanced analytics on employee sentiment, engagement drivers, and organizational health. Through regular pulse surveys and AI-driven insights, HR leaders can monitor satisfaction, identify areas for improvement, and drive strategic initiatives. In Dynamics 365 finance and operations apps, Glint data can be surfaced in dashboards and reports, supporting data-driven decision-making for HR programs.

### Use Viva Insights to monitor employee satisfaction (55.90.020.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Human resources > Human resources > Employee engagement

Viva Insights provides organizations with data-driven recommendations to improve employee productivity, well-being, and engagement. Integrated with Dynamics 365, Insights aggregates data from Microsoft 365 and other sources to deliver personalized and organizational-level analytics. HR teams can leverage these insights to monitor satisfaction, identify burnout risks, and optimize work patterns, supporting a healthier and more productive workforce.

### Use Questionnaire's in Dynamics 365 Human Resources to monitor employee satisfaction (55.90.020.400)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Human Resources
- Menu path: Organization administration > Questionnaires > Design > Questions
- Menu item: KMQuestion
- Functional area: Functional areas > Human resources > Human resources > Employee engagement
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-learning-create-closed-ended-question; https://learn.microsoft.com/dynamics365/human-resources/hr-learning-create-open-ended-question

Dynamics 365 Human Resources offers built-in questionnaire functionality, allowing HR teams to design and distribute surveys to employees. These questionnaires can be used to assess satisfaction, gather feedback on HR programs, and support compliance or training initiatives. Results are stored within Dynamics 365, enabling analysis and reporting to inform HR strategy and improve employee experience.

#### Design questionnaire questions (Use Questionnaire's in Dynamics 365 Human Resources to monitor employee satisfaction) (55.90.020.400.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Organization administration > Questionnaires > Design > Questions
- Menu item: KMQuestion
- Functional area: Functional areas > Human resources > Human resources > Employee engagement
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-learning-create-closed-ended-question; https://learn.microsoft.com/dynamics365/human-resources/hr-learning-create-open-ended-question

On the Questions page, perform the work that backs "Use Questionnaire's in Dynamics 365 Human Resources to monitor employee satisfaction".

Test cases:

- `55.90.020.400.100.100` Create a Questions record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.90.020.400.100.200` View a Questions record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.90.020.400.100.300` Update a Questions record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.90.020.400.100.400` Delete a Questions record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

## Analyze worker performance (55.90.030.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 7.7.8 Implement workforce analytics
- Functional area: Business process catalog > Hire to retire

Analyzing worker performance in Dynamics 365 finance and operations apps allows organizations to track goals, appraisals, and productivity metrics. The system supports performance review workflows, integrates with compensation modules, and provides dashboards for management insight.

### Use the performance management workspace in Dynamics 365 Human Resources (55.90.030.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Performance > Performance journals
- Menu item: HcmPerfJournal_HR
- Functional area: Functional areas > Human resources > Human resources > Performance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-develop-add-performance-journal

The Performance Management Workspace in Dynamics 365 Human Resources enables organizations to systematically track, review, and manage employee performance. It provides tools for setting goals, conducting performance reviews, capturing feedback, and monitoring progress against objectives. Managers and HR professionals can leverage dashboards to analyze trends, identify high performers, and address development needs. The workspace integrates with core HR data, ensuring that performance insights are actionable and aligned with organizational strategy. This scenario supports continuous improvement by facilitating regular check-ins, formal reviews, and documentation of achievements and areas for growth.

#### Manage performance journals (Use the performance management workspace in Dynamics 365 Human Resources) (55.90.030.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Performance > Performance journals
- Menu item: HcmPerfJournal_HR
- Functional area: Functional areas > Human resources > Human resources > Performance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-develop-add-performance-journal

On the Performance journal page, perform the work that backs "Use the performance management workspace in Dynamics 365 Human Resources".

Test cases:

- `55.90.030.100.100.100` Create a Performance journal record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.90.030.100.100.200` View a Performance journal record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.90.030.100.100.300` Update a Performance journal record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.90.030.100.100.400` Delete a Performance journal record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use Viva Goals to analyze worker performance (55.90.030.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Human resources > Human resources > Performance

Viva Goals is a Microsoft platform designed to help organizations set, track, and achieve strategic objectives using the Objectives and Key Results (OKR) methodology. When integrated with Dynamics 365 finance and operations apps, Viva Goals enables alignment of individual, team, and organizational goals with business outcomes. Users can visualize progress, collaborate on goal achievement, and ensure transparency across departments. The platform supports real-time updates, automated reminders, and analytics to drive accountability and performance. Integration with Dynamics 365 finance and operations apps allows for seamless data flow, ensuring that operational metrics inform goal tracking and performance analysis.

### Use Viva Insights to analyze worker performance (55.90.030.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Human resources > Human resources > Performance

Viva Insights provides data-driven recommendations to improve employee productivity, well-being, and engagement. When connected to Dynamics 365 finance and operations apps, it aggregates data from communications, meetings, and workflows to deliver actionable insights on collaboration patterns, focus time, and work-life balance. Managers and HR can use these analytics to identify trends, address burnout risks, and foster a healthy work environment. The platform supports privacy controls and integrates with organizational data to ensure insights are relevant and secure.

### Create custom dashboards with Power BI to analyze worker performance (55.90.030.400)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Functional area: Functional areas > Human resources > Human resources > Performance

Custom dashboards built with Power BI allow organizations to visualize and analyze worker performance data from Dynamics 365 finance and operations apps. These dashboards can aggregate information on productivity, attendance, compensation, and other HR metrics, providing interactive reports for managers and executives. Power BI’s integration with Dynamics 365 finance and operations apps enables real-time data refresh, advanced analytics, and customizable views tailored to business needs. Organizations can leverage these dashboards to identify trends, monitor KPIs, and support data-driven decision-making in workforce management.

## Analyze safety achievement (55.90.040.000)

- Work item type: Process
- Type: Governance
- Status: 40 - Published
- Products: Human Resources
- APQC: 7.7.8 Implement workforce analytics
- Functional area: Business process catalog > Hire to retire

Analyzing safety achievement in Dynamics 365 finance and operations apps involves tracking safety incidents, compliance training, and achievement of safety goals. The system can generate reports, support regulatory submissions, and integrate with incident management modules.

### Communicate with insurance agencies about injury illness incidents with Dynamics 365 Human Resources (55.90.040.100)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Injury and illness > Injury or illness incidents
- Menu item: HRMInjuryIncident
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-maintain-employee-injury-illness-information

This scenario typically involves leveraging Dynamics 365 Human Resources to record workplace injury or illness incidents, generate required documentation, and facilitate communication with insurance agencies. The system can automate notifications, track incident status, and ensure compliance with regulatory reporting requirements. Integration with case management and document storage allows for secure transmission of incident details and supporting evidence to insurance carriers, streamlining claims processing and follow-up actions.

#### Record and manage injury or illness incidents (Communicate with insurance agencies about injury illness incidents with Dynamics 365 Human Resources) (55.90.040.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Injury and illness > Injury or illness incidents
- Menu item: HRMInjuryIncident
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-maintain-employee-injury-illness-information

On the Injury or illness incidents page, perform the work that backs "Communicate with insurance agencies about injury illness incidents with Dynamics 365 Human Resources".

Test cases:

- `55.90.040.100.100.100` Create a Injury or illness incidents record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.90.040.100.100.200` View a Injury or illness incidents record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.90.040.100.100.300` Update a Injury or illness incidents record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.90.040.100.100.400` Delete a Injury or illness incidents record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Communicate with treatment providers about injury illness incidents with Dynamics 365 Human Resources (55.90.040.200)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Injury and illness > Injury or illness incidents
- Menu item: HRMInjuryIncident
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-maintain-employee-injury-illness-information

In a standard Dynamics 365 HR deployment, this scenario enables organizations to track employee injury/illness cases, manage communications with medical providers, and maintain records of treatment and recovery. Automated workflows can send notifications to providers, schedule follow-ups, and ensure all required documentation is securely stored and accessible for compliance audits.

#### Record and manage injury or illness incidents (Communicate with treatment providers about injury illness incidents with Dynamics 365 Human Resources) (55.90.040.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Injury and illness > Injury or illness incidents
- Menu item: HRMInjuryIncident
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-maintain-employee-injury-illness-information

On the Injury or illness incidents page, perform the work that backs "Communicate with treatment providers about injury illness incidents with Dynamics 365 Human Resources".

Test cases:

- `55.90.040.200.100.100` Create a Injury or illness incidents record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.90.040.200.100.200` View a Injury or illness incidents record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.90.040.200.100.300` Update a Injury or illness incidents record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.90.040.200.100.400` Delete a Injury or illness incidents record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Let managers know about absences, light duty, policy changes, etc.using Power Automate with Dynamics 365 Human Resources (55.90.040.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance

Typically, Dynamics 365 HR can be integrated with Power Automate to notify managers about employee absences, light duty assignments, and policy changes. Automated alerts and workflow triggers ensure managers receive timely updates, can approve or respond to changes, and maintain compliance with labor regulations.

### Print the OSHA 300 report in Dynamics 365 Human Resources (55.90.040.400)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Injury and illness > Injury or illness incidents
- Menu item: HRMInjuryIncident
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-maintain-employee-injury-illness-information

Dynamics 365 HR can generate OSHA 300 reports by aggregating workplace incident data, ensuring regulatory compliance, and providing printable/exportable reports for submission to authorities. The system supports automated data collection, validation, and reporting workflows.

#### Record and manage injury or illness incidents (Print the OSHA 300 report in Dynamics 365 Human Resources) (55.90.040.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Injury and illness > Injury or illness incidents
- Menu item: HRMInjuryIncident
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-maintain-employee-injury-illness-information

On the Injury or illness incidents page, perform the work that backs "Print the OSHA 300 report in Dynamics 365 Human Resources".

Test cases:

- `55.90.040.400.100.100` Create a Injury or illness incidents record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.90.040.400.100.200` View a Injury or illness incidents record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.90.040.400.100.300` Update a Injury or illness incidents record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.90.040.400.100.400` Delete a Injury or illness incidents record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use Electronic Reporting to send data to other establishments with Dynamics 365 Human Resources (55.90.040.500)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Human Resources
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance

Electronic Reporting in Dynamics 365 HR enables organizations to export HR, payroll, or compliance data in standardized formats for submission to external agencies or other company establishments. Configurable templates and automated workflows support secure, compliant data transmission.

## Monitor human capital expenses (55.90.050.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Human Resources
- APQC: 7.7.8 Implement workforce analytics
- Functional area: Business process catalog > Hire to retire

Monitoring human capital expenses in Dynamics 365 finance and operations apps enables organizations to track payroll, benefits, and other employee-related costs. The system provides financial reporting, budget analysis, and integration with HR and accounting modules for comprehensive expense management.

### Report and analyze on expense reports in Dynamics 365 Human Resources (55.90.050.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Human Resources
- Functional area: Functional areas > Finance > Accounts payable > Expense management

This scenario enables organizations to capture, report, and analyze employee expense submissions within Dynamics 365 Human Resources and Finance. Employees submit expense reports for business-related costs, which are routed through configurable approval workflows. Finance and HR teams can monitor expense trends, compliance, and reimbursement cycles, leveraging built-in analytics and reporting tools. Integration with payroll and financial modules ensures accurate posting to general ledger accounts, supports audit requirements, and provides visibility into human capital expenditures across departments and projects. The solution supports policy enforcement, exception handling, and real-time insights for cost control and strategic decision-making.

### Use Business Performance Analytics with Dynamics 365 Human Resources to analyze human capital expenses (55.90.050.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Performance > Performance journals
- Menu item: HcmPerfJournal_HR
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-develop-add-performance-journal

This scenario leverages Business Performance Analytics within Dynamics 365 Human Resources and Finance to provide advanced insights into human capital expenses. Organizations can aggregate payroll, benefits, and expense data, visualize trends, and benchmark costs across business units. The analytics suite supports customizable dashboards, KPI tracking, and drill-down capabilities, enabling HR and finance leaders to identify cost drivers, optimize workforce allocation, and inform strategic planning. Integration with other Dynamics 365 modules ensures data consistency and supports compliance, budgeting, and forecasting activities.

#### Manage performance journals (Use Business Performance Analytics with Dynamics 365 Human Resources to analyze human capital expenses) (55.90.050.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Performance > Performance journals
- Menu item: HcmPerfJournal_HR
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-develop-add-performance-journal

On the Performance journal page, perform the work that backs "Use Business Performance Analytics with Dynamics 365 Human Resources to analyze human capital expenses".

Test cases:

- `55.90.050.200.100.100` Create a Performance journal record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.90.050.200.100.200` View a Performance journal record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.90.050.200.100.300` Update a Performance journal record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.90.050.200.100.400` Delete a Performance journal record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Build customer Power BI reports to analyze human capital expenses (55.90.050.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance

This scenario empowers organizations to create custom Power BI reports using data from Dynamics 365 Human Resources and Finance. Users can design interactive dashboards to visualize human capital expenses, track payroll trends, and monitor workforce costs. Power BI integration allows for real-time data refresh, advanced filtering, and sharing of insights across teams. Reports can be tailored to specific business needs, supporting compliance, budgeting, and strategic workforce planning.

## Analyze and reconcile compensation and benefits (55.90.060.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Human Resources
- APQC: 7.7.8 Implement workforce analytics
- Functional area: Business process catalog > Hire to retire

Analyzing and reconciling compensation and benefits in Dynamics 365 finance and operations apps involves reviewing payroll, benefits costs, and compensation changes. The system supports financial reconciliation, audit trails, and integration with HR and accounting modules for accurate reporting.

### Analyze employee compensation in Dynamics 365 Human Resources (55.90.060.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

In Dynamics 365 Finance & Operations, the "Analyze employee compensation" scenario typically involves leveraging integrated HR and financial modules to review, compare, and report on employee pay structures. This includes accessing compensation plans, salary grades, pay ranges, and historical compensation data. The system supports analysis of base pay, variable pay, and incentive programs, enabling organizations to ensure internal equity, compliance with regulatory requirements, and alignment with market benchmarks. Users can generate compensation statements, perform trend analysis, and model future compensation scenarios to support budgeting and strategic workforce planning.

#### Set up fixed compensation plans (Analyze employee compensation in Dynamics 365 Human Resources) (55.90.060.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

On the Fixed compensation plans page, perform the work that backs "Analyze employee compensation in Dynamics 365 Human Resources".

Test cases:

- `55.90.060.100.100.200` View a Fixed compensation plans record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Perform compensation market research in Dynamics 365 Human Resources (55.90.060.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

In Dynamics 365 finance and operations apps, "Perform compensation market research" typically refers to the process of gathering, storing, and analyzing external market compensation data to benchmark employee pay. The system can be configured to import market survey data, compare internal compensation structures against external benchmarks, and generate reports to support pay equity and competitiveness. This functionality helps organizations align their compensation strategies with industry standards and regulatory requirements, supporting informed decision-making for salary adjustments and budgeting.

#### Set up fixed compensation plans (Perform compensation market research in Dynamics 365 Human Resources) (55.90.060.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

On the Fixed compensation plans page, perform the work that backs "Perform compensation market research in Dynamics 365 Human Resources".

Test cases:

- `55.90.060.200.100.200` View a Fixed compensation plans record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Review and analyze employee benefits in Dynamics 365 Human Resources (55.90.060.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Benefits > Benefits
- Menu item: HcmBenefitList
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-benefit-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-administrative-fees; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-enrollment-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-payroll-data-updates; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-worker-position-payroll-tasks; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-create; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-define-eligibility-rules; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-deliver-employee-benefits-program; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-eligibility-process; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-expiration-dates

In Dynamics 365 finance and operations apps, "Review and analyze employee benefits" involves managing and reporting on employee benefit programs such as health insurance, retirement plans, and other perks. The system allows HR teams to track benefit enrollments, eligibility, costs, and utilization. Users can generate benefit statements, analyze participation trends, and ensure compliance with regulatory requirements. Integration with payroll and financial modules supports accurate accounting and budgeting for benefit expenses.

#### Manage benefits (Review and analyze employee benefits in Dynamics 365 Human Resources) (55.90.060.300.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Benefits > Benefits
- Menu item: HcmBenefitList
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-benefit-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-administrative-fees; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-enrollment-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-payroll-data-updates; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-worker-position-payroll-tasks; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-create; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-define-eligibility-rules; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-deliver-employee-benefits-program; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-eligibility-process; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-expiration-dates

On the Benefits page, perform the work that backs "Review and analyze employee benefits in Dynamics 365 Human Resources".

Test cases:

- `55.90.060.300.100.200` View a Benefits record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
