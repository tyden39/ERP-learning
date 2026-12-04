# Design to retire (40.00.000.000)

End-to-end process from the Microsoft Dynamics 365 Business Process Catalog (Nov 2026).

- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Microsoft 365; Project Operations; Supply Chain Management; Commerce; Microsoft 365 Copilot; Microsoft Purview
- Functional area: Business process catalog > Design to retire
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/design-to-retire-introduction; https://bdo4.sharepoint.com/:p:/r/sites/bdodigital-erp/Shared%20Documents/Compliance/FastTrack/Business%20Process%20Catalog/Microsoft%20BPC%20-%202024.05/Business%20Process%20Flows/design-to-retire-graphics.pptx?d=we8734c3901124290b161209ebd6ebdd7&csf=1&web=1&e=M2NR73

Design to retire is the process of managing a product from its inception to its eventual end of life. The process typically begins with the development of a product offering idea, which is then refined and tested to ensure that it meets customer needs. After the product is launched, it's important to monitor its performance and make necessary adjustments to keep it competitive in the marketplace. As the product matures, you might want to update or refresh the design to maintain customer interest. Eventually, the product reaches the end of its useful life, and you retire it from the market. Throughout this process, product management requires careful attention to customer needs, market trends, and technological advancements to ensure that the product remains relevant and successful.

For the engineering-type products that are common in the manufacturing industry, the product and lifecycle management process can involve managing complex bills of materials (BOMs) or formulas. A BOM or formula lists all the parts and components that go into a product, and their relationships to each other. Management of a BOM requires careful attention to ensure that all components are available in the correct quantities, and that account lead times, availability, and cost are also considered. Some organizations offer products that are variable or configurable. In such cases, you can use the product configurator in Dynamics 365 to enable customers to select specific features and options for a product. The options that a customer can choose from are dynamically updated and control the BOM.

For retail organizations, the design to retire process often also involves merchandising. Merchandising is the process of selecting and presenting products to customers in a way that maximizes sales. It might include designing product packaging, creating promotional materials, and managing inventory levels to ensure that products are available when customers want them. Dynamics 365 Commerce includes several capabilities that help support the process of enhancing product information with attributes, categorizing products for easy navigation on a website, and relating products to each other. Examples include up-selling and cross-selling of products, and the use of AI to suggest products based on an analysis of products that other customers purchased. Effective product and lifecycle management requires collaboration among multiple teams, including engineering, manufacturing, marketing, and sales, to ensure that the product is successful throughout its lifecycle.

Important: The process that is defined here doesn't include the process for designing production routes. Learn more about that process at Plan to produce introduction.

Every organization has variations of the design to retire process. Here, we define the basic outline for any organization that is looking to implement a technology solution to support the design to retire process.

## Process areas

| Sequence | Process area | Processes | Scenarios | System processes | Test cases | File |
|---|---|---|---|---|---|---|
| 40.10.000.000 | Develop product strategy | 7 | 77 | 95 | 261 | [40-10-develop-product-strategy.md](40-10-develop-product-strategy.md) |
| 40.20.000.000 | Introduce products | 7 | 86 | 158 | 483 | [40-20-introduce-products.md](40-20-introduce-products.md) |
| 40.50.000.000 | Manage active products | 8 | 63 | 89 | 201 | [40-50-manage-active-products.md](40-50-manage-active-products.md) |
| 40.60.000.000 | Retire products | 5 | 24 | 12 | 20 | [40-60-retire-products.md](40-60-retire-products.md) |
| 40.90.000.000 | Analyze product performance | 4 | 19 | 1 | 4 | [40-90-analyze-product-performance.md](40-90-analyze-product-performance.md) |
