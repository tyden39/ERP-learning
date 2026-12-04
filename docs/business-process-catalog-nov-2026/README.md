# Microsoft Dynamics 365 Business Process Catalog — Nov 2026

AI-ready conversion of `Business Process Catalog NOV 2026.xlsx` (sheet `Sheet`, Azure DevOps work-item export).

## Hierarchy

The sequence ID encodes the tree. Four-part IDs `EE.AA.PPP.SSS` cover end-to-end (`EE`), process area (`AA`), process (`PPP`) and scenario (`SSS`); a zero segment means "not at that level". System processes and test cases append one more segment each.

| Level | Work item type | Example sequence ID | Count |
|---|---|---|---|
| 1 | End to end | `10.00.000.000` | 18 |
| 2 | Process area | `10.05.000.000` | 113 |
| 3 | Process | `10.05.010.000` | 796 |
| 4 | Scenario | `10.05.010.100` | 4458 |
| 5 | System process | `10.05.010.100.020` | 3718 |
| 6 | Test case | `10.05.010.100.020.100` | 8912 |

Parent rule: drop the last segment for 5–6 part IDs; for 4-part IDs zero the last non-zero segment (e.g. `10.05.010.100` → `10.05.010.000` → `10.05.000.000` → `10.00.000.000`).

## Files

- `catalog.jsonl` — one JSON object per work item (all 18,015 items). Keys: `sequence_id`, `parent_sequence_id`, `type`, `level`, `title`, `end_to_end`, `path` (title breadcrumb), `description`, plus whichever of these are filled: `microsoft_id`, `alternate_sequence_id`, `catalog_status`, `process_type`, `article_status`, `author`, `process_flow_status`, `application_family`, `products`, `module`, `menu_path`, `menu_item_name`, `apqc_id`, `apqc_description`, `software_company`, `software_solution`, `fit_gap_status`, `update_comments`, `microsoft_references`, `partner_references`, `internal_references`, `area_path`, `priority`, `process_flow_source`, `scope`, `gap_solution_approach`, `automation_status`.
- One folder per end-to-end process, with a `README.md` overview and one Markdown file per process area. In Markdown, a description that repeats its parent's is omitted.

## Link to APQC PCF

561 items carry an `apqc_id` that matches the `code` field in [`../apqc-pcf-cross-industry-v7.4/pcf.jsonl`](../apqc-pcf-cross-industry-v7.4/pcf.jsonl).

## Dropped columns

Every non-empty cell is kept in `catalog.jsonl`. Title 1–8 hold exactly one title per row, stored as `title` (the column it came from is `level`). Two columns with one value in every row are also left out: State (`New`) and Iteration Path (`Your Project Name Here`). The Area Path prefix `Your Project Name Here` is removed. Columns that are empty in every row are not listed: ID, Partner ID, Title 8, Assigned to, Industries, Scope approach, Baseline complexity, Business process owner, Workstream lead, Subject matter expert, Mavim ID, Mavim reference, Reason.

## End-to-end processes

| Seq | End-to-end process | Process areas | Processes | Scenarios | System processes | Test cases | Folder |
|---|---|---|---|---|---|---|---|
| 10 | Acquire to dispose | 6 | 43 | 207 | 231 | 551 | [10-acquire-to-dispose/](10-acquire-to-dispose/README.md) |
| 20 | Contact to resolution | 5 | 43 | 243 | 227 | 277 | [20-contact-to-resolution/](20-contact-to-resolution/README.md) |
| 25 | Collaborate to deliver | 6 | 24 | 98 | 0 | 0 | [25-collaborate-to-deliver/](25-collaborate-to-deliver/README.md) |
| 30 | Concept to market | 6 | 32 | 211 | 39 | 103 | [30-concept-to-market/](30-concept-to-market/README.md) |
| 35 | Contract to compliance | 6 | 37 | 32 | 0 | 0 | [35-contract-to-compliance/](35-contract-to-compliance/README.md) |
| 40 | Design to retire | 5 | 31 | 269 | 355 | 969 | [40-design-to-retire/](40-design-to-retire/README.md) |
| 50 | Forecast to plan | 5 | 46 | 129 | 65 | 191 | [50-forecast-to-plan/](50-forecast-to-plan/README.md) |
| 55 | Hire to retire | 8 | 55 | 255 | 230 | 606 | [55-hire-to-retire/](55-hire-to-retire/README.md) |
| 60 | Inventory to deliver | 7 | 47 | 322 | 393 | 1198 | [60-inventory-to-deliver/](60-inventory-to-deliver/README.md) |
| 65 | Order to cash | 5 | 42 | 367 | 528 | 886 | [65-order-to-cash/](65-order-to-cash/README.md) |
| 70 | Plan to produce | 5 | 30 | 197 | 163 | 413 | [70-plan-to-produce/](70-plan-to-produce/README.md) |
| 75 | Source to pay | 6 | 43 | 328 | 513 | 1251 | [75-source-to-pay/](75-source-to-pay/README.md) |
| 80 | Project to profit | 6 | 37 | 222 | 134 | 414 | [80-project-to-profit/](80-project-to-profit/README.md) |
| 85 | Prospect to quote | 6 | 25 | 138 | 71 | 200 | [85-prospect-to-quote/](85-prospect-to-quote/README.md) |
| 90 | Record to report | 6 | 51 | 452 | 483 | 1158 | [90-record-to-report/](90-record-to-report/README.md) |
| 93 | Rent to return | 6 | 25 | 59 | 0 | 0 | [93-rent-to-return/](93-rent-to-return/README.md) |
| 95 | Service to deliver | 5 | 37 | 186 | 40 | 119 | [95-service-to-deliver/](95-service-to-deliver/README.md) |
| 99 | Administer to operate | 14 | 148 | 743 | 246 | 576 | [99-administer-to-operate/](99-administer-to-operate/README.md) |

## Summaries

### Acquire to dispose

The acquire to dispose process is a critical business process that involves managing the lifecycle of both owned and leased assets from acquisition to disposal. This process includes the acquisition, deployment, maintenance, and eventual disposal of assets such as equipment, vehicles, and property. Dynamics 365 can be used to support this process by providing a centralized platform for managing asset data, tracking asset usage and maintenance history, and streamlining the asset disposal process.

### Contact to resolution

Contact to resolution manages requests for assistance from the first contact through an appropriate answer, handoff or confirmed resolution. It covers maintaining service knowledge, defining the operating model, capturing and assigning requests, assisting the requester and evaluating service outcomes. Requests can concern customers, employees, suppliers or other parties, and a conversation does not always need to become a persistent case. Reusable service policies and representative-workspace settings are defined separately from their use during an interaction. Service-resource bookings and delivery execution are distinguished from support callbacks and adviser follow-up, while shared platform administration remains in Administer to operate. Information learned during service handling feeds back into knowledge, policies and service improvement.

### Collaborate to deliver

Collaborate to deliver covers the cross-functional knowledge work that people in every role perform to move business processes forward. It spans planning and coordinating work, managing communications, running meetings, informing decisions, and producing work products with Microsoft 365 apps, Microsoft 365 Copilot, and Copilot Cowork.

### Concept to market

Concept to market is the process of managing a service offering from its inception to its eventual end of life. The process typically begins with the development of a service offering idea, which is then refined and tested to ensure that it meets customer needs. After the service is launched, it's important to monitor its performance and make necessary adjustments to keep it competitive in the marketplace. As the service offering matures, it might be necessary to update or refresh the design to maintain customer interest. Eventually, the service offering might reach the end of its marketable life and be retired from the market. Throughout the concept to market process, careful attention must be paid to customer needs, market trends, and technological advancements to ensure that the service offering remains relevant and successful.

### Contract to compliance

Contract to compliance covers the legal and compliance work that turns business commitments into enforceable agreements and keeps the organization within the law. It spans legal strategy and policies, the contract lifecycle from request through renewal or termination, legal advice, disputes, investigations, and intellectual property, regulatory compliance, privacy, and ethics, corporate governance, and the operations of the legal function.

### Design to retire

Design to retire is the process of managing a product from its inception to its eventual end of life. The process typically begins with the development of a product offering idea, which is then refined and tested to ensure that it meets customer needs. After the product is launched, it's important to monitor its performance and make necessary adjustments to keep it competitive in the marketplace. As the product matures, you might want to update or refresh the design to maintain customer interest. Eventually, the product reaches the end of its useful life, and you retire it from the market. Throughout this process, product management requires careful attention to customer needs, market trends, and technological advancements to ensure that the product remains relevant and successful.

### Forecast to plan

The term forecast to plan typically describes a collection of business processes that an organization implements to estimate demand and determine how much supply is required to meet those demands. The term forecast means a prediction of future events, typically sales. The plan is the organization's articulation and refinement of the forecast to determine exactly what to buy and produce.

### Hire to retire

The hire to retire process, also known as the employee lifecycle, is a critical business process that involves various activities from recruiting and onboarding employees to their separation from a company. In the context of Dynamics 365, the hire to retire process is facilitated and streamlined using various HR modules and tools available in the system.

### Inventory to deliver

The inventory to deliver business process involves managing the flow of goods from receipt into a warehouse or distribution center through to delivery to the customer. This end-to-end process includes receipt of goods, quality management, inventory management, inventory costing, order fulfillment, and shipping.

### Order to cash

The order to cash business.

### Plan to produce

The term plan to produce is used to describe a collection of business processes that an organization implements to support the planning and execution of the production process. Planning refers to the definition of production strategies, reviewing the long-term production plan, and building a production schedule. The production business process incorporates the activities before, during, and after the execution of the procedures that result from taking raw materials and creating sub-assemblies or finished goods.

### Source to pay

The source (previously procure to pay process, also known as purchase to pay) is a term used to describe the entire process of purchasing goods or services from a supplier and paying for them. The process includes all the steps from the initial procurement request to the final payment to the supplier.

### Project to profit

The project to profit process can be used in any project-oriented business. The process starts when a deal is won and ends when you invoice the customer for the services you have provided. The project to profit business process can be adapted to fit the specific needs and requirements of any organization which carries out some of its work by dividing it into various projects. Industries where this is common include consulting, professional services, engineer-to-order manufacturing, construction, entertainment, and many others.

### Prospect to quote

The prospect to quote business process flow is a sales process that starts with identifying potential customers (prospects). It ends with providing prospects with a quote for the product or service they're interested in purchasing. The following stages fit into this process:

### Record to report

The record to report (R2R) process is sometimes referred to as the financial recording and close process. It's a critical end-to-end business process that the finance and accounting department of an organization typically owns. The R2R process involves the collection, analysis, and reporting of financial data to make sure that the company's financial statements accurately reflect its financial performance.

### Rent to return

Manage the rental lifecycle from demand and agreement initiation through fulfillment, active use, return, readiness restoration, and performance analysis.

### Service to deliver

Service to deliver manages the planning and execution of service work needed to fulfil an agreed service requirement. It connects service strategy and contractual terms with the organization, scheduling and deployment of resources and the delivery of the work itself. Resource bookings concern the people, capacity and timing needed for delivery rather than support callbacks or adviser follow-up. The end-to-end outcome is delivered service with understandable responsibility and completion information, while related commercial and financial processes retain their own ownership.

### Administer to operate

Administer to operate establishes and maintains the platform capabilities that allow business solutions to run reliably and responsibly. It covers implementation, continuity, licensing, system features, access, monitoring, software releases, compliance and the governance of AI agents. Administrative decisions support multiple business processes rather than completing an individual customer request. The outcome is a controlled operating environment with clear technical ownership and accountable change practices.
