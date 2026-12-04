# Plan to produce (70.00.000.000)

End-to-end process from the Microsoft Dynamics 365 Business Process Catalog (Nov 2026).

- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Microsoft 365; Project Operations; Supply Chain Management
- Functional area: Business process catalog > Plan to produce
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/plan-to-produce-introduction; https://bdo4.sharepoint.com/:p:/r/sites/bdodigital-erp/Shared%20Documents/Compliance/FastTrack/Business%20Process%20Catalog/Microsoft%20BPC%20-%202024.05/Business%20Process%20Flows/plan-to-produce-graphics.pptx?d=wce6e9c9d408243d093c54c40a52cd109&csf=1&web=1&e=VZan9R

The term plan to produce is used to describe a collection of business processes that an organization implements to support the planning and execution of the production process. Planning refers to the definition of production strategies, reviewing the long-term production plan, and building a production schedule. The production business process incorporates the activities before, during, and after the execution of the procedures that result from taking raw materials and creating sub-assemblies or finished goods.

The plan to produce process covers several different approaches to manufacturing. For example, discrete manufacturing, process or batch manufacturing, lean manufacturing, and job-shop manufacturing. These are all considered different modes of manufacturing, but the core concepts in the business process are largely the same.

The plan to produce process is highly interconnected to the other end to end business processes, such as forecast to plan, procure to pay, inventory to deliver, record to report, order to cash, and acquire to dispose. The upstream or downstream relationship of plan to produce to the other processes is highly dependent on the operational strategies of each organization. For example, plan to produce could be an upstream process of order to cash in a make-to-stock scenario, but would be a downstream process instead in a make to order scenario. Organizations also often use multiple different operational strategies when they offer different types of products. This choice is fully supported by Dynamics 365.

Note: It is important to note that the inventory management processes related to plan to produce are not included in this process definition. They are located in the inventory to deliver process. Learn more at Inventory to deliver - introduction to the end-to-end business process.

Note: It is important to note that the supply and demand planning process is part of the forecast to plan business process, and the planning in the plan to produce process begins with scheduling production. Learn more at Forecast to plan introduction.

The high-level strategy for plan to produce processes should be planned at the early phases of a larger business solution. The design and decisions made about this process have an impact on downstream processes including integrations, data that must be migrated, and so on. The production process is often considered business-critical scope for implementing a technology solution, but may sometimes be slated for later phases when a finance-first implementation strategy is chosen.

Every organization has variations to the plan to produce process. Here, we define the basic outline for any organization looking to implement a Microsoft technology solution to support the plan to produce process.

## Process areas

| Sequence | Process area | Processes | Scenarios | System processes | Test cases | File |
|---|---|---|---|---|---|---|
| 70.10.000.000 | Develop production strategies | 5 | 24 | 38 | 110 | [70-10-develop-production-strategies.md](70-10-develop-production-strategies.md) |
| 70.20.000.000 | Plan production operations | 5 | 45 | 32 | 80 | [70-20-plan-production-operations.md](70-20-plan-production-operations.md) |
| 70.30.000.000 | Run production operations | 7 | 62 | 41 | 102 | [70-30-run-production-operations.md](70-30-run-production-operations.md) |
| 70.60.000.000 | Control production quality | 8 | 50 | 35 | 88 | [70-60-control-production-quality.md](70-60-control-production-quality.md) |
| 70.70.000.000 | Analyze production operations | 5 | 16 | 17 | 33 | [70-70-analyze-production-operations.md](70-70-analyze-production-operations.md) |
