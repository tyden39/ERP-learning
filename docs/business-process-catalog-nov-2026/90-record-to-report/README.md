# Record to report (90.00.000.000)

End-to-end process from the Microsoft Dynamics 365 Business Process Catalog (Nov 2026).

- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Microsoft 365; Project Operations; Supply Chain Management; Copilot Cowork; Microsoft 365 Copilot
- Functional area: Business process catalog > Record to report
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/record-to-report-introduction; https://bdo4.sharepoint.com/:p:/r/sites/bdodigital-erp/Shared%20Documents/Compliance/FastTrack/Business%20Process%20Catalog/Microsoft%20BPC%20-%202024.05/Business%20Process%20Flows/record-to-report-graphics.pptx?d=wfdb63eb7fdbc43958af7b162a8ad194a&csf=1&web=1&e=ddBl7j

The record to report (R2R) process is sometimes referred to as the financial recording and close process. It's a critical end-to-end business process that the finance and accounting department of an organization typically owns. The R2R process involves the collection, analysis, and reporting of financial data to make sure that the company's financial statements accurately reflect its financial performance.

The R2R process typically includes several key sub-processes such as:

- Data gathering:

This process involves the collection of financial data from various sources such as accounts payable, accounts receivable, and general ledger. Dynamics 365 Finance is a double-entry, near-real time, accounting system that automatically posts all transactions from other modules such as sales, purchases, and production to a sub-ledger and to the general ledger simultaneously.

- Journal entry:

This process involves the recording of financial transactions in the company's general ledger. In Dynamics 365 Finance, the process uses general journals. Other types of journals are available in other modules such as Accounts payable and Accounts receivable to post invoices and payments, for example. These journals automatically post to the general ledger without other manual user interaction.

- Account reconciliation:

This process involves the comparison of financial data from different sources to ensure that they're consistent and accurate. Dynamics 365 Finance includes various tools and reports to help support the process of account reconciliation such as the financial period close workspace.

- Financial reporting:

This process involves the preparation of financial statements such as the balance sheet, income statement, and cash flow statement. Use Dynamics 365 Finance together with Power BI, Azure Data Lakes, or Financial Reporter to quickly and easily manage and create financial reports and statements for your organization.

- Financial analysis:

This process involves the interpretation of financial data to identify trends, patterns, and anomalies.

Overall, the R2R process is a critical business process that helps organizations make sure of the accuracy and completeness of their financial statements. It's essential for making informed business decisions and meeting regulatory requirements.

Important: The process defined here does not include other business processes such as procure to pay, order to cash, plan to produce, and payroll processing, which are typically performed by other departments such as procurement, sales, manufacturing, and human resources. For more information about these processes, see Order to cash introduction, Procure to pay introduction, Plan to produce introduction, and Hire to retire introduction.

Every organization has variations to the record to report process. Here, we define the basic outline for any organization looking to implement a technology solution to support the record to report.

## Process areas

| Sequence | Process area | Processes | Scenarios | System processes | Test cases | File |
|---|---|---|---|---|---|---|
| 90.10.000.000 | Define accounting policies | 11 | 157 | 288 | 760 | [90-10-define-accounting-policies.md](90-10-define-accounting-policies.md) |
| 90.25.000.000 | Manage cash | 7 | 45 | 47 | 100 | [90-25-manage-cash.md](90-25-manage-cash.md) |
| 90.30.000.000 | Manage budgets | 8 | 42 | 25 | 53 | [90-30-manage-budgets.md](90-30-manage-budgets.md) |
| 90.50.000.000 | Record financial transactions | 10 | 76 | 34 | 84 | [90-50-record-financial-transactions.md](90-50-record-financial-transactions.md) |
| 90.60.000.000 | Close financial periods | 8 | 84 | 60 | 110 | [90-60-close-financial-periods.md](90-60-close-financial-periods.md) |
| 90.70.000.000 | Analyze financial performance | 7 | 48 | 29 | 51 | [90-70-analyze-financial-performance.md](90-70-analyze-financial-performance.md) |
