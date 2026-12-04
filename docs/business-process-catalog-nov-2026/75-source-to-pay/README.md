# Source to pay (75.00.000.000)

End-to-end process from the Microsoft Dynamics 365 Business Process Catalog (Nov 2026).

- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Microsoft 365; Project Operations; Supply Chain Management; Copilot Cowork; Microsoft 365 Copilot; Microsoft Copilot Studio
- Functional area: Business process catalog > Source to pay
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/procure-to-pay-introduction; https://bdo4.sharepoint.com/:p:/r/sites/bdodigital-erp/Shared%20Documents/Compliance/FastTrack/Business%20Process%20Catalog/Microsoft%20BPC%20-%202024.05/Business%20Process%20Flows/procure-to-pay-graphics.pptx?d=w8174b29e8ac94b70a3e8ff337bab1009&csf=1&web=1&e=MiXcGA

The source (previously procure to pay process, also known as purchase to pay) is a term used to describe the entire process of purchasing goods or services from a supplier and paying for them. The process includes all the steps from the initial procurement request to the final payment to the supplier.

The procure to pay process typically includes the following steps:

- 1. Identify the need for goods or services: This process covers both indirect procurement, where the goods or services are not related to the good or service being sold, and direct procurement, where demand for the goods or services exists within the production or sales processes. Dynamics 365 Supply Chain Management supports flexible procurement processes based on business needs. These processes include request for quotations (RFQs), purchase requisitions, contracts (purchase agreements or blanket orders), and purchase orders which can be planned or unplanned. Planned purchase orders can be generated automatically from supply or demand forecasts present. Learn more at Forecast to plan introduction.
- 2. Supplier selection: The procurement team evaluates potential suppliers and selects the one that meets the requirements. Dynamics 365 also includes functionality to help automate the supplier selection and portal capabilities to allow suppliers to apply online or even respond to requests for quotations.
- 3. Purchase order creation: A purchase order is created and sent to the supplier. It specifies the goods or services required, the price, delivery date, and other terms and conditions. With Dynamics 365, the process may include a purchase requisition, purchase agreement (also known as a contract or blanket order), or a request for quotation.
- 4. Invoice receipt and verification: The supplier sends an invoice for the goods or services, and the invoice is checked for accuracy and completeness. Dynamics 365 includes full AP automation capabilities with OCR through Azure Form Recognizer to assist with this process.
- 5. Invoice approval: The invoice is approved for payment, and the accounts payable team processes the payment.
- 6. Payment: The supplier is paid for the goods or services, usually by electronic funds transfer.
- 7. Record keeping: All relevant documents, including the purchase order, invoice, and payment details, are recorded and stored for future reference.
- 8. Reporting: Financial and operational report analysis help keep track of performance of the procure to pay process. You can include supply risk analysis, purchase order backorders, vendor performance, and spend analysis.

The procure to pay process is a crucial aspect of business operations, and efficient execution can result in cost savings, increased transparency, and better supplier relationships.

Important: The process defined here does not include the goods receipt process. Learn more at Inventory to deliver.

Every organization has variations to procure to pay. Here, we define the basic outline for any organization looking to implement a technology solution to support the procure to pay process.

## Process areas

| Sequence | Process area | Processes | Scenarios | System processes | Test cases | File |
|---|---|---|---|---|---|---|
| 75.10.000.000 | Develop procurement and sourcing strategy | 7 | 57 | 191 | 563 | [75-10-develop-procurement-and-sourcing-strategy.md](75-10-develop-procurement-and-sourcing-strategy.md) |
| 75.30.000.000 | Manage supplier relationships | 8 | 77 | 143 | 319 | [75-30-manage-supplier-relationships.md](75-30-manage-supplier-relationships.md) |
| 75.35.000.000 | Source and contract goods and services | 7 | 29 | 43 | 70 | [75-35-source-and-contract-goods-and-services.md](75-35-source-and-contract-goods-and-services.md) |
| 75.40.000.000 | Procure goods and services | 7 | 58 | 40 | 145 | [75-40-procure-goods-and-services.md](75-40-procure-goods-and-services.md) |
| 75.50.000.000 | Manage accounts payable | 8 | 62 | 66 | 107 | [75-50-manage-accounts-payable.md](75-50-manage-accounts-payable.md) |
| 75.80.000.000 | Analyze procurement and sourcing | 6 | 45 | 30 | 47 | [75-80-analyze-procurement-and-sourcing.md](75-80-analyze-procurement-and-sourcing.md) |
