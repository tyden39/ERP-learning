# Forecast to plan (50.00.000.000)

End-to-end process from the Microsoft Dynamics 365 Business Process Catalog (Nov 2026).

- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Microsoft 365; Project Operations; Supply Chain Management; Copilot Cowork; Microsoft 365 Copilot
- Functional area: Business process catalog > Forecast to plan
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/forecast-to-plan-introduction; https://bdo4.sharepoint.com/:p:/r/sites/bdodigital-erp/Shared%20Documents/Compliance/FastTrack/Business%20Process%20Catalog/Microsoft%20BPC%20-%202024.05/Business%20Process%20Flows/forecast-to-plan-graphics.pptx?d=w09a61b02599d4e2bb707b79b945111d8&csf=1&web=1&e=sjMyID

The term forecast to plan typically describes a collection of business processes that an organization implements to estimate demand and determine how much supply is required to meet those demands. The term forecast means a prediction of future events, typically sales. The plan is the organization's articulation and refinement of the forecast to determine exactly what to buy and produce.

Note: For the purposes of this end-to-end process and related  business process, we are primarily focused on forecasting and planning of products and services, as opposed to general ledger budgeting and financial planning.

The forecast to plan business process is typically part of an organization's larger efforts to buy and sell products or services. It's deeply related to all of the other end-to-end business processes that inform the forecasting and planning strategies. And then the execution of the plan supports the completion of the other operational processes. The upstream or downstream relationship of the forecast to plan business process to the other business processes is highly dependent on the operational strategies of the business. Learn more at Solution architecture design: Vision and strategies.

For example, in a make to order environment, the forecast to plan process is a downstream process from forecast to plan. While in a make to stock environment, it's an upstream process. Organizations may also use multiple operational strategies, which is fully supported in Microsoft business apps.

The high-level strategy for forecast to plan processes should be planned at the early phases of a larger ERP implementation. The design and decisions made about this process have an impact on downstream processes including integrations, data that must be migrated, and so on. If your organization doesn't have a forecasting or planning process, or the forecast to plan approach is out of scope for early phases of your project, add forecast to plan business processes into your design later.

Important: The process defined here does not include the details for forecasting and planning financials including cash flow forecast. Learn more at Record to report introduction.

The process defined here also does not include the details for forecasting and planning human resources. Learn more at Hire to retire introduction.

Every organization has variations to the forecast to plan processes. In this article, we define the basic benefits and outcomes for any organization looking to implement a technology solution to support the forecast to plan process.

## Process areas

| Sequence | Process area | Processes | Scenarios | System processes | Test cases | File |
|---|---|---|---|---|---|---|
| 50.15.000.000 | Develop business strategy | 10 | 33 | 21 | 81 | [50-15-develop-business-strategy.md](50-15-develop-business-strategy.md) |
| 50.20.000.000 | Conduct financial planning | 8 | 17 | 5 | 13 | [50-20-conduct-financial-planning.md](50-20-conduct-financial-planning.md) |
| 50.25.000.000 | Conduct sales and operations planning | 10 | 33 | 29 | 57 | [50-25-conduct-sales-and-operations-planning.md](50-25-conduct-sales-and-operations-planning.md) |
| 50.35.000.000 | Execute sales and operations | 7 | 28 | 10 | 40 | [50-35-execute-sales-and-operations.md](50-35-execute-sales-and-operations.md) |
| 50.65.000.000 | Analyze business performance | 11 | 18 | 0 | 0 | [50-65-analyze-business-performance.md](50-65-analyze-business-performance.md) |
