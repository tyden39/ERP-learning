# Introduce products (40.20.000.000)

End-to-end process: **Design to retire** (40.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 2.2 Generate and define new product/service ideas
- Functional area: Business process catalog > Design to retire
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/design-to-retire-introduce-new-products-overview

The ability for an organization to create new products in their offerings plays a pivotal role in the growth and innovation of the organization. The business process area involves strategic development, launch and integration of fresh offerings into the market, ensuring that the organization remains competitive and responsive to the evolving customers' needs.

The process of introducing new offerings into the market can vary drastically from industry to industry and geography to geography, among other factors. However, one thing that is certain among all organizations, is that the process can be costly, time consuming, and has a direct impact on the organization's bottom line. For this reason, having strong technology solutions like Dynamics 365, Microsoft 365, and the Power Platform are essential to ensure that business decision makers have the right information to make the right decisions.

Organizations can diversify their portfolio, tap into new revenue streams, and strengthen market presence by introducing new products. The Dynamics 365 product suite offers a variety of tools and products to help support this process and products across multiple industries.

For example, Dynamics 365 Customer Service offers capabilities to support tangible products that are offered to customers. Dynamics 365 Commerce offers the capabilities to track sales in the point of sale, online, in a call center, or with integrations from Dynamics 365 Sales or other third-party solutions that help you manage your sales cycle. Dynamics 365 Supply Chain Management supports the product lifecycle of manufactured products, distributed products, and much more.

With complex support for various types of products across the portfolio, it's important to select the right technologies to support your business needs. When introducing new products, it's important to consider that careful execution of the market research, ideation, rigorous testing, and seamless coordination across departments is executed well.

Dynamics 365 Marketing offers tools to help with many steps, and when used alongside our productivity tools like Microsoft Teams, Planner, and Outlook, and Dynamics 365 Customer Voice, as a few examples, organization can successfully implement solutions to support the process leading to increased customer satisfaction, increased brand reputation, and sustainable growth.

When organizations are looking to implement technological solutions to support the introduction of new products business process, we recommend that these activities are prioritized and planned early in the process. The product data that is captured as part of the business process is critical to many of the downstream processes and poor implementation can cause data quality issues which can lead to other issues later in the project and in the overall business cycle. Keep in mind that product data is considered master data and should be carefully planned and integrated into all downstream business processes.

If you are planning to use a third-party solution for product master data, you can integrate your solution in the first phases of your product and you can look to replace the third-party solution in a later phase. However, careful considerations for the functionality needed should be taken early in the project to avoid reworking later.


## Research new products (40.20.020.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 2.2.1 Perform discovery research
- Functional area: Business process catalog > Design to retire

### Generate product ideas and concepts in Dynamics 365 Supply Chain Management (40.20.020.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Item management

### Assess feasibility and viability of new products in Dynamics 365 Supply Chain Management (40.20.020.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Item management

## Develop new products (40.20.040.000)

- Work item type: Process
- Type: Master data
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 2.3.1 Design and prototype products and services
- Functional area: Business process catalog > Design to retire

This process covers the design, prototyping, and setup of new products in the system, including defining attributes, categories, and BOMs. Dynamics 365 finance and operations apps supports product creation, attribute assignment, and lifecycle management.

### Clone or copy a product in Dynamics 365 Supply Chain Management (40.20.040.100)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

This scenario allows users to duplicate an existing product record, including its attributes, BOMs, and configurations, to streamline the creation of similar products.

#### Clone or copy a product (40.20.040.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

System process for clone or copy a product, grounded in the EcoResProductListPage form.

Test cases:

- `40.20.040.100.100.100` Create and configure the record — Test case: create and configure the record.
- `40.20.040.100.100.200` Use Release products — Test case: use release products.
- `40.20.040.100.100.300` Use Product attributes — Test case: use product attributes.
- `40.20.040.100.100.400` Delete the record — Test case: delete the record.

### Clone or copy a product in Dynamics 365 Business Central (40.20.040.101)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Item management

In the Items page, select the item and select copy under Home tab. Now in the pop up menu, update the related files to create the item.

### Configure finished good product in Dynamics 365 Supply Chain Management (40.20.040.200)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

A finished good product is an item that will be produced by using a production or batch order in the production control module in Dynamics.  This item will then be stored in the warehouse to then further be transacted to either be sold to a customer or used withing another finished good (semi-finished).

#### Configure finished good product (40.20.040.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

System process for configure finished good product, grounded in the EcoResProductListPage form.

Test cases:

- `40.20.040.200.100.100` Create and configure the record — Test case: create and configure the record.
- `40.20.040.200.100.200` Use Release products — Test case: use release products.
- `40.20.040.200.100.300` Use Product attributes — Test case: use product attributes.
- `40.20.040.200.100.400` Delete the record — Test case: delete the record.

#### Configure and maintain colors in Dynamics 365 Supply Chain Management (40.20.040.200.410)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Dimension and variant groups > Colors
- Menu item: RetailEcoResColor
- Functional area: Functional areas > Operations > Item management > Product information management

Colors define the reusable color dimension values used to identify product variants. They provide the global vocabulary from which color groups and product-specific dimension assignments are built, and they can also carry display, filter, and media properties for supported Commerce experiences.

Before configuration, agree on a stable identifier and naming policy that avoids duplicate values for the same business color. Determine global display order, translations, and any supported refiner, media, or visual representation requirements. Colors are product dimensions rather than descriptive attributes: use them when the value must participate in variant identity and transaction selection, and use attributes for characteristics that do not define a distinct product variant.

Color values are consumed when product variants are generated and selected on order, production, inventory, and other transaction lines. Their translated names can flow into variant names and external documents. Validate each value by associating it through the intended product master or color group, generating a representative variant, and confirming selection and translated display. Review renames or consolidation carefully because existing variants and transactions retain the dimension identity and inconsistent values can fragment search, assortment, reporting, and integration data. Use the captured Colors page to maintain configuration within inspected controls. Captured controls include: New, Delete, Save, Define media template.

Test cases:

- `40.20.040.200.410.100` Create Colors — Prerequisite: open the committed Colors surface in USMF. Verify one objective: create colors and stop at the captured boundary; do not infer uninspected dialogs, confirmation, persistence, validation, or business outcomes.
- `40.20.040.200.410.200` Delete Colors — Prerequisite: open the committed Colors surface in USMF. Verify one objective: delete colors and stop at the captured boundary; do not infer uninspected dialogs, confirmation, persistence, validation, or business outcomes.
- `40.20.040.200.410.300` Update Colors — Prerequisite: open the committed Colors surface in USMF. Verify one objective: update colors and stop at the captured boundary; do not infer uninspected dialogs, confirmation, persistence, validation, or business outcomes.

#### Create and maintain size group in Dynamics 365 Supply Chain Management (40.20.040.200.510)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Dimension and variant groups > Size groups
- Menu item: RetailSizeGroupTable
- Functional area: Functional areas > Operations > Item management > Product information management

Use the captured Size groups surface to maintain size group configuration within Product information management. The profile confirms the menu route, visible command buttons, grid columns, and any captured tabs; steps stop where dialogs or confirmations were not inspected.

Test cases:

- `40.20.040.200.510.100` Create size group — Prerequisite: open the cached Size groups profile evidence and use only the captured controls. Verify one concrete objective: create size group; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.200.510.200` Update size group — Prerequisite: open the cached Size groups profile evidence and use only the captured controls. Verify one concrete objective: update size group; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.200.510.300` View size group — Prerequisite: open the cached Size groups profile evidence and use only the captured controls. Verify one concrete objective: view size group; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.200.510.400` Copy size group — Prerequisite: open the cached Size groups profile evidence and use only the captured controls. Verify one concrete objective: copy size group; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.200.510.500` Delete size group — Prerequisite: open the cached Size groups profile evidence and use only the captured controls. Verify one concrete objective: delete size group; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.200.510.600` Open translations for size group — Prerequisite: open the cached Size groups profile evidence and use only the captured controls. Verify one concrete objective: open translations for size group; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.200.510.700` Open auto number bar code for size group — Prerequisite: open the cached Size groups profile evidence and use only the captured controls. Verify one concrete objective: open auto number bar code for size group; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.200.510.800` Open generate variant descriptions for size group — Prerequisite: open the cached Size groups profile evidence and use only the captured controls. Verify one concrete objective: open generate variant descriptions for size group; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.200.510.900` Open define media template for size group — Prerequisite: open the cached Size groups profile evidence and use only the captured controls. Verify one concrete objective: open define media template for size group; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.

#### Maintain size group lines for size group in Dynamics 365 Supply Chain Management (40.20.040.200.520)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Dimension and variant groups > Size groups
- Menu item: RetailSizeGroupTable
- Functional area: Functional areas > Operations > Item management > Product information management

Use the captured Size group lines tab on the Size groups surface to maintain related size group lines details. The profile confirms the tab label and Add or Remove controls; steps stop at any uninspected continuation.

Test cases:

- `40.20.040.200.520.100` Add size group lines to size group — Prerequisite: open the cached Size groups profile evidence and use only the captured controls. Verify one concrete objective: add size group lines to size group; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.200.520.200` Remove size group lines from size group — Prerequisite: open the cached Size groups profile evidence and use only the captured controls. Verify one concrete objective: remove size group lines from size group; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.

#### Create and maintain size in Dynamics 365 Supply Chain Management (40.20.040.200.530)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Dimension and variant groups > Sizes
- Menu item: RetailEcoResSize
- Functional area: Functional areas > Operations > Item management > Product information management

Use the captured Sizes surface to maintain size configuration within Product information management. The profile confirms the menu route, visible command buttons, grid columns, and any captured tabs; steps stop where dialogs or confirmations were not inspected.

Test cases:

- `40.20.040.200.530.100` Create size — Prerequisite: open the cached Sizes profile evidence and use only the captured controls. Verify one concrete objective: create size; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.200.530.200` Update size — Prerequisite: open the cached Sizes profile evidence and use only the captured controls. Verify one concrete objective: update size; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.200.530.300` View size — Prerequisite: open the cached Sizes profile evidence and use only the captured controls. Verify one concrete objective: view size; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.200.530.400` Delete size — Prerequisite: open the cached Sizes profile evidence and use only the captured controls. Verify one concrete objective: delete size; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.200.530.500` Open define media template for size — Prerequisite: open the cached Sizes profile evidence and use only the captured controls. Verify one concrete objective: open define media template for size; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.

#### Create and maintain style group in Dynamics 365 Supply Chain Management (40.20.040.200.540)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Dimension and variant groups > Style groups
- Menu item: RetailStyleGroupTable
- Functional area: Functional areas > Operations > Item management > Product information management

Use the captured Style groups surface to maintain style group configuration within Product information management. The profile confirms the menu route, visible command buttons, grid columns, and any captured tabs; steps stop where dialogs or confirmations were not inspected.

Test cases:

- `40.20.040.200.540.100` Create style group — Prerequisite: open the cached Style groups profile evidence and use only the captured controls. Verify one concrete objective: create style group; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.200.540.200` Update style group — Prerequisite: open the cached Style groups profile evidence and use only the captured controls. Verify one concrete objective: update style group; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.200.540.300` View style group — Prerequisite: open the cached Style groups profile evidence and use only the captured controls. Verify one concrete objective: view style group; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.200.540.400` Copy style group — Prerequisite: open the cached Style groups profile evidence and use only the captured controls. Verify one concrete objective: copy style group; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.200.540.500` Delete style group — Prerequisite: open the cached Style groups profile evidence and use only the captured controls. Verify one concrete objective: delete style group; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.200.540.600` Open translations for style group — Prerequisite: open the cached Style groups profile evidence and use only the captured controls. Verify one concrete objective: open translations for style group; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.200.540.700` Open auto number bar code for style group — Prerequisite: open the cached Style groups profile evidence and use only the captured controls. Verify one concrete objective: open auto number bar code for style group; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.200.540.800` Open generate variant descriptions for style group — Prerequisite: open the cached Style groups profile evidence and use only the captured controls. Verify one concrete objective: open generate variant descriptions for style group; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.200.540.900` Open define media template for style group — Prerequisite: open the cached Style groups profile evidence and use only the captured controls. Verify one concrete objective: open define media template for style group; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.

#### Maintain style group lines for style group in Dynamics 365 Supply Chain Management (40.20.040.200.550)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Dimension and variant groups > Style groups
- Menu item: RetailStyleGroupTable
- Functional area: Functional areas > Operations > Item management > Product information management

Use the captured Style group lines tab on the Style groups surface to maintain related style group lines details. The profile confirms the tab label and Add or Remove controls; steps stop at any uninspected continuation.

Test cases:

- `40.20.040.200.550.100` Add style group lines to style group — Prerequisite: open the cached Style groups profile evidence and use only the captured controls. Verify one concrete objective: add style group lines to style group; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.200.550.200` Remove style group lines from style group — Prerequisite: open the cached Style groups profile evidence and use only the captured controls. Verify one concrete objective: remove style group lines from style group; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.

#### Create and maintain style in Dynamics 365 Supply Chain Management (40.20.040.200.560)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Dimension and variant groups > Styles
- Menu item: RetailEcoResStyle
- Functional area: Functional areas > Operations > Item management > Product information management

Use the captured Styles surface to maintain style configuration within Product information management. The profile confirms the menu route, visible command buttons, grid columns, and any captured tabs; steps stop where dialogs or confirmations were not inspected.

Test cases:

- `40.20.040.200.560.100` Create style — Prerequisite: open the cached Styles profile evidence and use only the captured controls. Verify one concrete objective: create style; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.200.560.200` Update style — Prerequisite: open the cached Styles profile evidence and use only the captured controls. Verify one concrete objective: update style; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.200.560.300` View style — Prerequisite: open the cached Styles profile evidence and use only the captured controls. Verify one concrete objective: view style; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.200.560.400` Delete style — Prerequisite: open the cached Styles profile evidence and use only the captured controls. Verify one concrete objective: delete style; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.200.560.500` Open define media template for style — Prerequisite: open the cached Styles profile evidence and use only the captured controls. Verify one concrete objective: open define media template for style; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.

### Create and release catch weight items in Dynamics 365 Supply Chain Management (40.20.040.300)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

Catch weight items are products managed by both nominal and catch weight units (e.g., meat, cheese).

#### Create and release catch weight items (40.20.040.300.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

System process for create and release catch weight items, grounded in the EcoResProductListPage form.

Test cases:

- `40.20.040.300.100.100` Create and configure the record — Test case: create and configure the record.
- `40.20.040.300.100.200` Use Release products — Test case: use release products.
- `40.20.040.300.100.300` Use Product attributes — Test case: use product attributes.
- `40.20.040.300.100.400` Delete the record — Test case: delete the record.

### Create and release non-stocked items in Dynamics 365 Supply Chain Management (40.20.040.400)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

Non-stocked items will have a financial transaction but no physical transaction to keep quantities in stock.  These items are setup with a specific Item Model group to allow these types of transactions to take place.

#### Create and release non-stocked items (40.20.040.400.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

System process for create and release non-stocked items, grounded in the EcoResProductListPage form.

Test cases:

- `40.20.040.400.100.100` Create and configure the record — Test case: create and configure the record.
- `40.20.040.400.100.200` Use Release products — Test case: use release products.
- `40.20.040.400.100.300` Use Product attributes — Test case: use product attributes.
- `40.20.040.400.100.400` Delete the record — Test case: delete the record.

### Create and release product master in Dynamics 365 Supply Chain Management (40.20.040.500)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Product masters
- Menu item: EcoResProductMasterListPage
- Functional area: Functional areas > Operations > Item management > Product information management

Product masters are used to further define a specific item with detailed variant combinations for Size, Style, Color, or config.   Once a product master is made, and the variant combinations are set on the product master, it can be released to various legal entities as a released product, to be further used on order documents such as sales orders or purchase.

#### Create and release product master (40.20.040.500.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Product masters
- Menu item: EcoResProductMasterListPage
- Functional area: Functional areas > Operations > Item management > Product information management

System process for create and release product master, grounded in the EcoResProductMasterListPage form.

Test cases:

- `40.20.040.500.100.100` Create and configure the record — Test case: create and configure the record.

### Create and release products with variants in Dynamics 365 Supply Chain Management (40.20.040.600)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

Product masters are used to further define a specific item with detailed variant combinations for Size, Style, Color, or config.   Once a product master is made, and the variant combinations are set on the product master, it can be released to various legal entities as a released product, to be further used on order documents such as sales orders or purchase.

#### Create and release products with variants (40.20.040.600.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

System process for create and release products with variants, grounded in the EcoResProductListPage form.

Test cases:

- `40.20.040.600.100.100` Create and configure the record — Test case: create and configure the record.
- `40.20.040.600.100.200` Use Release products — Test case: use release products.
- `40.20.040.600.100.300` Use Product attributes — Test case: use product attributes.
- `40.20.040.600.100.400` Delete the record — Test case: delete the record.

#### Configure and maintain color groups in Dynamics 365 Supply Chain Management (40.20.040.600.410)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Dimension and variant groups > Color groups
- Menu item: RetailColorGroupTable
- Functional area: Functional areas > Operations > Item management > Product information management

Color groups define curated sets of color dimension values that can be reused by product masters and product categories. They help organizations control which colors are available for a class of products and manage display, translation, replenishment, barcode, filtering, and media-related properties at the group-line level.

Before configuration, establish the global color values and a naming convention for groups that reflects stable assortments rather than individual products. Decide the membership and display order, maintain user-facing names and descriptions, and add translations needed for documents or channels. Where Commerce behavior applies, align barcode numbering, refiners, media templates, and replenishment weights with the merchandising design. Create variant groups before assigning them to products.

Color-group membership is consumed when product variants are generated and when translated dimension values contribute to variant names and external documents. The local deliverable graph also identifies color groups as a prerequisite for a production-estimate scenario whose bill of materials references color. Validate a group by assigning it to a representative product master, generating only intended variants, and checking order entry, translations, and any channel presentation. Govern membership and ordering changes because they can affect variant availability, planning, production estimates, barcodes, and merchandising output. Use the captured Color groups page to maintain configuration within inspected controls. Captured controls include: Back, Save, New, Delete, Copy, Personalize this page, Advanced filter or sort, Record info. Captured tabs include: Color group lines.

Test cases:

- `40.20.040.600.410.100` Create Color groups — Prerequisite: open the committed Color groups surface in USMF. Verify one objective: create color groups and stop at the captured boundary; do not infer uninspected dialogs, confirmation, persistence, validation, or business outcomes.
- `40.20.040.600.410.200` Delete Color groups — Prerequisite: open the committed Color groups surface in USMF. Verify one objective: delete color groups and stop at the captured boundary; do not infer uninspected dialogs, confirmation, persistence, validation, or business outcomes.
- `40.20.040.600.410.300` Update Color groups — Prerequisite: open the committed Color groups surface in USMF. Verify one objective: update color groups and stop at the captured boundary; do not infer uninspected dialogs, confirmation, persistence, validation, or business outcomes.

#### Configure and maintain product relationship types in Dynamics 365 Supply Chain Management (40.20.040.600.420)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Product relationship types
- Menu item: EcoResProductRelationType
- Functional area: Functional areas > Operations > Item management > Product information management

Product relationship types define the business meanings used to connect one product to another, such as an accessory, substitute, or complementary offering. They provide a controlled vocabulary for product relationships so product teams and consuming experiences interpret each connection consistently.

Before configuration, agree which relationship meanings the organization needs, who owns the list, and how names should be understood across languages and channels. Give each type a clear name, friendly name, and description, and avoid overlapping meanings that could make product associations ambiguous. Product definitions and the processes that publish or distribute product information should already be governed.

These values are selected when relationships are created between products and can influence how related offerings are presented in procurement or other product experiences. Validate a type by relating two representative products and confirming that users see the intended friendly label and explanation. Review additions, translations, and retired meanings through product-data governance because changing a widely used type can alter how existing relationships are interpreted across applications and integrations. Use the captured Product relationship types page to maintain configuration within inspected controls. Captured controls include: New, Delete, Save, Translate.

Test cases:

- `40.20.040.600.420.100` Create Product relationship types — Prerequisite: open the committed Product relationship types surface in USMF. Verify one objective: create product relationship types and stop at the captured boundary; do not infer uninspected dialogs, confirmation, persistence, validation, or business outcomes.
- `40.20.040.600.420.200` Delete Product relationship types — Prerequisite: open the committed Product relationship types surface in USMF. Verify one objective: delete product relationship types and stop at the captured boundary; do not infer uninspected dialogs, confirmation, persistence, validation, or business outcomes.
- `40.20.040.600.420.300` Update Product relationship types — Prerequisite: open the committed Product relationship types surface in USMF. Verify one objective: update product relationship types and stop at the captured boundary; do not infer uninspected dialogs, confirmation, persistence, validation, or business outcomes.

#### Configure and maintain warranty groups in Dynamics 365 Supply Chain Management (40.20.040.600.430)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Warranty > Warranty groups
- Menu item: WarrantyGroups
- Functional area: Functional areas > Operations > Item management > Product information management

Warranty groups connect warrantable products with the warranty products that can be offered for them. Commerce and product administrators use the page before extended warranties are sold so point-of-sale users can be prompted with relevant coverage rather than an unrestricted list.

Create a clearly named group, maintain its description and lifecycle status, and associate the applicable warranty products and warrantable products on their dedicated tabs. Coordinate membership with product assortments, warranty terms, pricing, channels, and publishing practices. Validate by testing representative products in the intended sales channel and confirm that the expected warranty offer appears only while the group and products are active. Review groups when assortments or warranty offerings change.

Questions to ask include which products qualify for which coverage, how stores handle overlapping offers, and who approves publication or retirement. Listen for indicators such as associates searching manually for warranties, irrelevant prompts, eligible products receiving no offer, inactive coverage remaining available, or channel teams maintaining separate compatibility lists. Use the captured Warranty groups page to maintain configuration within inspected controls. Captured controls include: New, Delete, Edit. Captured tabs include: General, Warranty products, Warrantable products.

Test cases:

- `40.20.040.600.430.100` Delete Warranty groups — Prerequisite: open the committed Warranty groups surface in USMF. Verify one objective: delete warranty groups and stop at the captured boundary; do not infer uninspected dialogs, confirmation, persistence, validation, or business outcomes.

### Create and release products with variants in Dynamics 365 Business Central (40.20.040.601)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Item management

To create a variant for the product, go to related tab in item card and close Item variants in variants action. Then update the variants of the item and use in transactions.

### Create and release stocked items in Dynamics 365 Supply Chain Management (40.20.040.700)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

Stocked items use a particular model item group that allows both physical and financial transactions to occur, further giving end users in the system the physical quantities available for future transactions such as sales orders. These items are further setup in released products to allow default transactions across many item types and transactions, as a stocked product with inventory.

#### Create and define a product (40.20.040.700.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

System process derived from the EcoResProductListPage form: create and define a product.

Test cases:

- `40.20.040.700.100.100` Create a product — Test case: create a product.
- `40.20.040.700.100.200` Delete a product — Test case: delete a product.

#### Assign categories and attributes (40.20.040.700.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

System process derived from the EcoResProductListPage form: assign categories and attributes.

Test cases:

- `40.20.040.700.200.100` Assign product categories — Test case: assign product categories.
- `40.20.040.700.200.200` Assign product attributes — Test case: assign product attributes.

#### Configure unit conversions (40.20.040.700.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

System process derived from the EcoResProductListPage form: configure unit conversions.

Test cases:

- `40.20.040.700.300.100` Add a unit conversion — Test case: add a unit conversion.

#### Release the product to legal entities (40.20.040.700.400)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

System process derived from the EcoResProductListPage form: release the product to legal entities.

Test cases:

- `40.20.040.700.400.100` Release the product — Test case: release the product.

### Define equipment products and models in Dynamics 365 Supply Chain Management (40.20.040.701)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Rental Management
- Functional area: Functional areas > Operations > Item management > Product information management

### Create product configuration models in Dynamics 365 Supply Chain Management (40.20.040.800)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

Configuration models allow users to define rules and options for customizable products.

#### Create product configuration models (40.20.040.800.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

System process for create product configuration models, grounded in the EcoResProductListPage form.

Test cases:

- `40.20.040.800.100.100` Create and configure the record — Test case: create and configure the record.
- `40.20.040.800.100.200` Use Release products — Test case: use release products.
- `40.20.040.800.100.300` Use Product attributes — Test case: use product attributes.
- `40.20.040.800.100.400` Delete the record — Test case: delete the record.

#### Create and maintain product dimension group in Dynamics 365 Supply Chain Management (40.20.040.800.510)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Dimension and variant groups > Product dimension groups
- Menu item: EcoResProductDimensionGroup
- Functional area: Functional areas > Operations > Item management > Product information management

Use the captured Product dimension groups surface to maintain product dimension group configuration within Product information management. The profile confirms the menu route, visible command buttons, grid columns, and any captured tabs; steps stop where dialogs or confirmations were not inspected.

Test cases:

- `40.20.040.800.510.100` Create product dimension group — Prerequisite: open the cached Product dimension groups profile evidence and use only the captured controls. Verify one concrete objective: create product dimension group; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.800.510.200` Update product dimension group — Prerequisite: open the cached Product dimension groups profile evidence and use only the captured controls. Verify one concrete objective: update product dimension group; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.800.510.300` View product dimension group — Prerequisite: open the cached Product dimension groups profile evidence and use only the captured controls. Verify one concrete objective: view product dimension group; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.800.510.400` Delete product dimension group — Prerequisite: open the cached Product dimension groups profile evidence and use only the captured controls. Verify one concrete objective: delete product dimension group; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.

#### Create and maintain product nomenclature in Dynamics 365 Supply Chain Management (40.20.040.800.520)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Product nomenclature
- Menu item: EcoResNomenclature
- Functional area: Functional areas > Operations > Item management > Product information management

Use the captured Product nomenclature surface to maintain product nomenclature configuration within Product information management. The profile confirms the menu route, visible command buttons, grid columns, and any captured tabs; steps stop where dialogs or confirmations were not inspected.

Test cases:

- `40.20.040.800.520.010` Open product master name for product nomenclature — Prerequisite: open the cached Product nomenclature profile evidence and use only the captured controls. Verify one concrete objective: open product master name for product nomenclature; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.800.520.020` Open product master number for product nomenclature — Prerequisite: open the cached Product nomenclature profile evidence and use only the captured controls. Verify one concrete objective: open product master number for product nomenclature; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.800.520.030` Open size id for product nomenclature — Prerequisite: open the cached Product nomenclature profile evidence and use only the captured controls. Verify one concrete objective: open size id for product nomenclature; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.800.520.040` Open size name for product nomenclature — Prerequisite: open the cached Product nomenclature profile evidence and use only the captured controls. Verify one concrete objective: open size name for product nomenclature; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.800.520.050` Open style id for product nomenclature — Prerequisite: open the cached Product nomenclature profile evidence and use only the captured controls. Verify one concrete objective: open style id for product nomenclature; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.800.520.060` Open style name for product nomenclature — Prerequisite: open the cached Product nomenclature profile evidence and use only the captured controls. Verify one concrete objective: open style name for product nomenclature; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.800.520.070` Open text constant for product nomenclature — Prerequisite: open the cached Product nomenclature profile evidence and use only the captured controls. Verify one concrete objective: open text constant for product nomenclature; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.800.520.100` Create product nomenclature — Prerequisite: open the cached Product nomenclature profile evidence and use only the captured controls. Verify one concrete objective: create product nomenclature; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.800.520.200` Update product nomenclature — Prerequisite: open the cached Product nomenclature profile evidence and use only the captured controls. Verify one concrete objective: update product nomenclature; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.800.520.300` View product nomenclature — Prerequisite: open the cached Product nomenclature profile evidence and use only the captured controls. Verify one concrete objective: view product nomenclature; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.800.520.400` Delete product nomenclature — Prerequisite: open the cached Product nomenclature profile evidence and use only the captured controls. Verify one concrete objective: delete product nomenclature; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.800.520.500` Open color id for product nomenclature — Prerequisite: open the cached Product nomenclature profile evidence and use only the captured controls. Verify one concrete objective: open color id for product nomenclature; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.800.520.600` Open color name for product nomenclature — Prerequisite: open the cached Product nomenclature profile evidence and use only the captured controls. Verify one concrete objective: open color name for product nomenclature; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.800.520.700` Open configuration id for product nomenclature — Prerequisite: open the cached Product nomenclature profile evidence and use only the captured controls. Verify one concrete objective: open configuration id for product nomenclature; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.800.520.800` Open configuration name for product nomenclature — Prerequisite: open the cached Product nomenclature profile evidence and use only the captured controls. Verify one concrete objective: open configuration name for product nomenclature; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.800.520.900` Open number sequence value for product nomenclature — Prerequisite: open the cached Product nomenclature profile evidence and use only the captured controls. Verify one concrete objective: open number sequence value for product nomenclature; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.

#### Maintain segments for product nomenclature in Dynamics 365 Supply Chain Management (40.20.040.800.530)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Product nomenclature
- Menu item: EcoResNomenclature
- Functional area: Functional areas > Operations > Item management > Product information management

Use the captured Segments tab on the Product nomenclature surface to maintain related segments details. The profile confirms the tab label and Add or Remove controls; steps stop at any uninspected continuation.

Test cases:

- `40.20.040.800.530.100` Add segments to product nomenclature — Prerequisite: open the cached Product nomenclature profile evidence and use only the captured controls. Verify one concrete objective: add segments to product nomenclature; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.800.530.200` Remove segments from product nomenclature — Prerequisite: open the cached Product nomenclature profile evidence and use only the captured controls. Verify one concrete objective: remove segments from product nomenclature; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.

#### Review open product releases by version in Dynamics 365 Supply Chain Management (40.20.040.800.610)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Dimension and variant groups > Versions
- Menu item: &mi=Display:EcoResProductReleaseSessions
- Functional area: Functional areas > Operations > Item management > Product information management

Review the captured Open product releases page that backs the catalog Versions setup target. Use the read-only products grid to confirm product number, product name, company, and whether the product has an infolog before any separate product-release execution or analysis action is routed elsewhere.

Test cases:

- `40.20.040.800.610.100` View open product release products — Open the Versions target, review the read-only Products grid, select the captured product example when available, and confirm the displayed product and company fields without invoking Release products, View infolog, or Product details actions.

### Create hazardous products in Dynamics 365 Supply Chain Management (40.20.040.810)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

Hazardous products require special handling, compliance documentation, and tracking in Dynamics 365 finance and operations apps.

#### Create hazardous products (40.20.040.810.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

System process for create hazardous products, grounded in the EcoResProductListPage form.

Test cases:

- `40.20.040.810.100.100` Create and configure the record — Test case: create and configure the record.
- `40.20.040.810.100.200` Use Release products — Test case: use release products.
- `40.20.040.810.100.300` Use Product attributes — Test case: use product attributes.
- `40.20.040.810.100.400` Delete the record — Test case: delete the record.

#### Create and maintain hazardous material classification group in Dynamics 365 Supply Chain Management (40.20.040.810.510)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Hazardous material shipping documentation > Hazardous material classification group
- Menu item: HMIMClassGroupListDisplay
- Functional area: Functional areas > Operations > Item management > Product information management

Use the captured Hazardous material classification group surface to maintain hazardous material classification group configuration within Product information management. The profile confirms the menu route, visible command buttons, grid columns, and any captured tabs; steps stop where dialogs or confirmations were not inspected.

Test cases:

- `40.20.040.810.510.100` Create hazardous material classification group — Prerequisite: open the cached Hazardous material classification group profile evidence and use only the captured controls. Verify one concrete objective: create hazardous material classification group; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.810.510.200` Update hazardous material classification group — Prerequisite: open the cached Hazardous material classification group profile evidence and use only the captured controls. Verify one concrete objective: update hazardous material classification group; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.810.510.300` View hazardous material classification group — Prerequisite: open the cached Hazardous material classification group profile evidence and use only the captured controls. Verify one concrete objective: view hazardous material classification group; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.810.510.400` Delete hazardous material classification group — Prerequisite: open the cached Hazardous material classification group profile evidence and use only the captured controls. Verify one concrete objective: delete hazardous material classification group; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.

#### Create and maintain hazardous material compatibility group in Dynamics 365 Supply Chain Management (40.20.040.810.520)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Hazardous material shipping documentation > Hazardous material compatibility group
- Menu item: HMIMCompatibilityGroupListDisplay
- Functional area: Functional areas > Operations > Item management > Product information management

Use the captured Hazardous material compatibility group surface to maintain hazardous material compatibility group configuration within Product information management. The profile confirms the menu route, visible command buttons, grid columns, and any captured tabs; steps stop where dialogs or confirmations were not inspected.

Test cases:

- `40.20.040.810.520.100` Create hazardous material compatibility group — Create only the requested header on Hazardous material compatibility group. Shared setup is not company-private; confirm the approved shared-data context and affected legal entities. Require an explicit exact string identity and description; no implicit identifier or default. Reject an existing complete identity before New. Set each supplied header field separately and Save once. Reopen independently and compare each field; clicks are not persistence proof. Child membership, transaction/report acceptance and renewal remain separate requirements.
- `40.20.040.810.520.200` Update hazardous material compatibility group — Update only the requested header on Hazardous material compatibility group. Shared setup is not company-private; confirm the approved shared-data context and affected legal entities. Require an explicit exact string identity and description; no implicit identifier or default. Require a fresh full before-image and nonempty changes restricted to description; reject identity/validity changes. Save only if a requested value actually differs. Reopen independently and compare each field; clicks are not persistence proof. Child membership, transaction/report acceptance and renewal remain separate requirements.
- `40.20.040.810.520.300` View hazardous material compatibility group — Prerequisite: open the cached Hazardous material compatibility group profile evidence and use only the captured controls. Verify one concrete objective: view hazardous material compatibility group; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.810.520.400` Delete hazardous material compatibility group — Prerequisite: open the cached Hazardous material compatibility group profile evidence and use only the captured controls. Verify one concrete objective: delete hazardous material compatibility group; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.

#### Create and maintain hazardous material division in Dynamics 365 Supply Chain Management (40.20.040.810.530)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Hazardous material shipping documentation > Hazardous material division
- Menu item: HMIMDivisionListDisplay
- Functional area: Functional areas > Operations > Item management > Product information management

Use the captured Hazardous material division surface to maintain hazardous material division configuration within Product information management. The profile confirms the menu route, visible command buttons, grid columns, and any captured tabs; steps stop where dialogs or confirmations were not inspected.

Test cases:

- `40.20.040.810.530.100` Create hazardous material division — Prerequisite: open the cached Hazardous material division profile evidence and use only the captured controls. Verify one concrete objective: create hazardous material division; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.810.530.200` Update hazardous material division — Prerequisite: open the cached Hazardous material division profile evidence and use only the captured controls. Verify one concrete objective: update hazardous material division; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.810.530.300` View hazardous material division — Prerequisite: open the cached Hazardous material division profile evidence and use only the captured controls. Verify one concrete objective: view hazardous material division; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.810.530.400` Delete hazardous material division — Prerequisite: open the cached Hazardous material division profile evidence and use only the captured controls. Verify one concrete objective: delete hazardous material division; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.

#### Create and maintain hazardous material identification in Dynamics 365 Supply Chain Management (40.20.040.810.540)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Hazardous material shipping documentation > Hazardous material identification
- Menu item: HMIMIdentificationListDisplay
- Functional area: Functional areas > Operations > Item management > Product information management

Use the captured Hazardous material identification surface to maintain hazardous material identification configuration within Product information management. The profile confirms the menu route, visible command buttons, grid columns, and any captured tabs; steps stop where dialogs or confirmations were not inspected.

Test cases:

- `40.20.040.810.540.100` Create hazardous material identification — Prerequisite: open the cached Hazardous material identification profile evidence and use only the captured controls. Verify one concrete objective: create hazardous material identification; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.810.540.200` Update hazardous material identification — Prerequisite: open the cached Hazardous material identification profile evidence and use only the captured controls. Verify one concrete objective: update hazardous material identification; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.810.540.300` View hazardous material identification — Prerequisite: open the cached Hazardous material identification profile evidence and use only the captured controls. Verify one concrete objective: view hazardous material identification; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.810.540.400` Delete hazardous material identification — Prerequisite: open the cached Hazardous material identification profile evidence and use only the captured controls. Verify one concrete objective: delete hazardous material identification; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.810.540.500` Open identification translation for hazardous material identification — Prerequisite: open the cached Hazardous material identification profile evidence and use only the captured controls. Verify one concrete objective: open identification translation for hazardous material identification; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.

#### Create and maintain hazardous material packing description in Dynamics 365 Supply Chain Management (40.20.040.810.550)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Hazardous material shipping documentation > Hazardous material packing descriptions
- Menu item: HMIMPackDescriptionListDisplay
- Functional area: Functional areas > Operations > Item management > Product information management

Use the captured Hazardous material packing descriptions surface to maintain hazardous material packing description configuration within Product information management. The profile confirms the menu route, visible command buttons, grid columns, and any captured tabs; steps stop where dialogs or confirmations were not inspected.

Test cases:

- `40.20.040.810.550.100` Create hazardous material packing description — Prerequisite: open the cached Hazardous material packing descriptions profile evidence and use only the captured controls. Verify one concrete objective: create hazardous material packing description; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.810.550.200` Update hazardous material packing description — Prerequisite: open the cached Hazardous material packing descriptions profile evidence and use only the captured controls. Verify one concrete objective: update hazardous material packing description; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.810.550.300` View hazardous material packing description — Prerequisite: open the cached Hazardous material packing descriptions profile evidence and use only the captured controls. Verify one concrete objective: view hazardous material packing description; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.810.550.400` Delete hazardous material packing description — Prerequisite: open the cached Hazardous material packing descriptions profile evidence and use only the captured controls. Verify one concrete objective: delete hazardous material packing description; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.810.550.500` Open packing description translation for hazardous material packing description — Prerequisite: open the cached Hazardous material packing descriptions profile evidence and use only the captured controls. Verify one concrete objective: open packing description translation for hazardous material packing description; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.

#### Create and maintain hazardous material regulation in Dynamics 365 Supply Chain Management (40.20.040.810.560)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Hazardous material shipping documentation > Hazardous material regulation
- Menu item: HMIMRegulationListDisplay
- Functional area: Functional areas > Operations > Item management > Product information management

Use the captured Hazardous material regulation surface to maintain hazardous material regulation configuration within Product information management. The profile confirms the menu route, visible command buttons, grid columns, and any captured tabs; steps stop where dialogs or confirmations were not inspected.

Test cases:

- `40.20.040.810.560.100` Create hazardous material regulation — Prerequisite: open the cached Hazardous material regulation profile evidence and use only the captured controls. Verify one concrete objective: create hazardous material regulation; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.810.560.200` Update hazardous material regulation — Prerequisite: open the cached Hazardous material regulation profile evidence and use only the captured controls. Verify one concrete objective: update hazardous material regulation; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.810.560.300` View hazardous material regulation — Prerequisite: open the cached Hazardous material regulation profile evidence and use only the captured controls. Verify one concrete objective: view hazardous material regulation; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.810.560.400` Delete hazardous material regulation — Prerequisite: open the cached Hazardous material regulation profile evidence and use only the captured controls. Verify one concrete objective: delete hazardous material regulation; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.040.810.560.500` Open hazardous materials for hazardous material regulation — Prerequisite: open the cached Hazardous material regulation profile evidence and use only the captured controls. Verify one concrete objective: open hazardous materials for hazardous material regulation; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.

### Create regulated and restricted products in Dynamics 365 Supply Chain Management (40.20.040.820)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Item management

These products are subject to regulatory controls and may require documentation or restrictions in the system.

#### Maintain dual-use export certificates in Dynamics 365 Supply Chain Management (40.20.040.820.100)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Product compliance > Dual Use Products > Dual Use Certificates
- Menu item: COODualUseCerts
- Functional area: Functional areas > Operations > Item management

Maintain dual-use export certificates for explicit item, destination, certificate identifier and typed validity interval, with independently approved boolean document-print preferences. Existing regulated/restricted-product ownership is retained. Renewal, advanced export-management applicability, order acceptance and document outputs remain separate obligations; this does not retire the old misplaced branch.

Test cases:

- `40.20.040.820.100.100` Create a dual-use export certificate — Use explicit item/country/certificate/effective/expiration compound identity and typed dates. Reject collisions before New and set each explicitly supplied field. One Save, independent exact identity/field comparison. This does not retire the old misplaced branch or certify export order/printing acceptance.
- `40.20.040.820.100.200` Update dual-use certificate print flags — Use explicit item/country/certificate/effective/expiration compound identity and typed dates. Fresh before-images; change only explicitly requested boolean print flags, never identity or validity. One Save, independent exact identity/field comparison. This does not retire the old misplaced branch or certify export order/printing acceptance.

#### Configure and maintain country of origin vendor certificates in Dynamics 365 Supply Chain Management (40.20.040.820.410)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Country of origin > Count of origin Vendor Certificates
- Menu item: COOVendorCerts
- Functional area: Functional areas > Operations > Item management

Country of origin vendor certificates record certificate identifiers issued for a vendor, released item, and destination country or region during a defined validity period. They help product compliance teams track origin-related certification commitments and decide where certificate numbers should be available on commercial documents.

Establish vendor accounts, released items, country and region codes, and the organization's certificate-issuance process before creating records. Maintain the certificate number, effective and expiration dates, and the intended invoice, packing-slip, or sales-order print options. Treat the observed required fields as environment evidence and coordinate ownership with procurement, product compliance, and document-reporting teams. Standard reports do not print these certificate numbers without an implementation extension.

Certificate records are referenced for the selected vendor, item, destination, and date range and can feed extended invoices, packing slips, or order confirmations when those reports have been designed to include them. Validate a certificate by checking an in-period and expired scenario and reviewing each extended document selected for printing. Review records before expiration and whenever vendors, items, destinations, certificate terms, or report extensions change to prevent missing or misleading certification information. Use the captured Country of Origin Vendor Certificates page to maintain configuration within inspected controls. Captured controls include: New, Delete, Save.

Test cases:

- `40.20.040.820.410.100` Create Country of Origin Vendor Certificates — Create only the requested header on Country of Origin Vendor Certificates. Resolve explicit @companyId and approved environment; no example/default company. String identifiers preserve leading zeros; Effective/Expiration are typed dates with Effective not after Expiration, and printing options are explicit booleans. Reject an existing complete identity before New. Set each supplied header field separately and Save once. Reopen independently and compare each field; clicks are not persistence proof. Child membership, transaction/report acceptance and renewal remain separate requirements.
- `40.20.040.820.410.200` Delete Country of Origin Vendor Certificates — Prerequisite: open the committed Country of Origin Vendor Certificates surface in USMF. Verify one objective: delete country of origin vendor certificates and stop at the captured boundary; do not infer uninspected dialogs, confirmation, persistence, validation, or business outcomes.
- `40.20.040.820.410.300` Update Country of Origin Vendor Certificates — Update only the requested header on Country of Origin Vendor Certificates. Resolve explicit @companyId and approved environment; no example/default company. String identifiers preserve leading zeros; Effective/Expiration are typed dates with Effective not after Expiration, and printing options are explicit booleans. Require a fresh full before-image and nonempty changes restricted to printOnInvoice, printOnPackingSlip, printOnSalesOrder; reject identity/validity changes. Save only if a requested value actually differs. Reopen independently and compare each field; clicks are not persistence proof. Child membership, transaction/report acceptance and renewal remain separate requirements.

#### Configure and maintain dual use categories in Dynamics 365 Supply Chain Management (40.20.040.820.420)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Dual use products > Dual use categories
- Menu item: DualUseCategories
- Functional area: Functional areas > Operations > Item management

Dual-use categories define the export control classification codes used to identify products that can have both civilian and military applications. They provide a controlled list of full classification codes and their category, product-group, and regime components for product assignment and reporting.

Establish the organization's export-control policy and the applicable classification source before creating categories. Maintain the full code and its component values exactly as approved by compliance specialists, use clear ownership for regulatory updates, and prevent duplicate or conflicting codes. This setup supports the simpler dual-use-goods functionality and is hidden in a legal entity when advanced export management jurisdictions are enabled there.

A dual-use code is assigned on the Foreign trade information for a released product after the product is marked as dual use. The classification is then evaluated with destination-country requirements and valid certificates when a sales order is confirmed. Validate a category by assigning it to a representative released product and confirming that an order to a certificate-required destination invokes the expected certificate check. Review classifications when products, regulations, destinations, or the organization's move to advanced export management changes. Use the captured Dual Use Categories page to maintain configuration within inspected controls. Captured controls include: New, Delete, Save.

Test cases:

- `40.20.040.820.420.100` Create Dual Use Categories — Prerequisite: open the committed Dual Use Categories surface in USMF. Verify one objective: create dual use categories and stop at the captured boundary; do not infer uninspected dialogs, confirmation, persistence, validation, or business outcomes.
- `40.20.040.820.420.200` Delete Dual Use Categories — Prerequisite: open the committed Dual Use Categories surface in USMF. Verify one objective: delete dual use categories and stop at the captured boundary; do not infer uninspected dialogs, confirmation, persistence, validation, or business outcomes.
- `40.20.040.820.420.300` Update Dual Use Categories — Prerequisite: open the committed Dual Use Categories surface in USMF. Verify one objective: update dual use categories and stop at the captured boundary; do not infer uninspected dialogs, confirmation, persistence, validation, or business outcomes.

#### Configure and maintain material reporting lists in Dynamics 365 Supply Chain Management (40.20.040.820.430)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Product compliance > Regulated products regional lists
- Menu item: PdsMRCReportingList
- Functional area: Functional areas > Operations > Item management

Regulated products regional lists define named material-reporting lists for a country or region and, where required, a state or province. Organizations use them to organize jurisdiction-specific product compliance information and distinguish lists that are reportable from other regional product lists. The underlying page is captioned Material reporting lists, while the catalog title describes its product-compliance purpose.

Before configuration, identify the governing jurisdictions and the regulatory or internal reporting lists that the organization must maintain. Establish a unique list ID and clear description, select the applicable country or region and optional state or province, and determine whether the list is marked as reported. Assign ownership to the product compliance or regulatory team and avoid creating overlapping lists whose jurisdiction or purpose cannot be distinguished. Configure related product compliance records and item assignments separately; this page defines the regional list header rather than assigning every product.

The lists provide regional context for product compliance maintenance and downstream reporting or review of regulated product information. Validate each list by confirming its jurisdiction, reported status, and description match the approved compliance design, then test the related product-assignment or reporting process that consumes the list. Review the setup whenever regulations, reporting obligations, jurisdictions, product portfolios, or organizational compliance ownership change. Preserve identifiers used by historical compliance records and retire obsolete lists through controlled governance rather than repurposing them for a different jurisdiction. Use the captured Material reporting lists page to maintain configuration within inspected controls. Captured controls include: New, Delete, Save.

Test cases:

- `40.20.040.820.430.100` Create Material reporting lists — Prerequisite: open the committed Material reporting lists surface in USMF. Verify one objective: create material reporting lists and stop at the captured boundary; do not infer uninspected dialogs, confirmation, persistence, validation, or business outcomes.
- `40.20.040.820.430.200` Delete Material reporting lists — Prerequisite: open the committed Material reporting lists surface in USMF. Verify one objective: delete material reporting lists and stop at the captured boundary; do not infer uninspected dialogs, confirmation, persistence, validation, or business outcomes.
- `40.20.040.820.430.300` Update Material reporting lists — Prerequisite: open the committed Material reporting lists surface in USMF. Verify one objective: update material reporting lists and stop at the captured boundary; do not infer uninspected dialogs, confirmation, persistence, validation, or business outcomes.

#### Configure and maintain restricted products regional lists in Dynamics 365 Supply Chain Management (40.20.040.820.440)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Product compliance > Restricted products regional lists
- Menu item: PdsMRCRestrictionList
- Functional area: Functional areas > Operations > Item management

Restricted products regional lists define jurisdiction-specific lists used to identify products whose use, movement, or distribution is restricted for a country, region, or state. They provide a maintained compliance classification structure to which restricted products can be assigned and distinguish restriction lists from material reporting lists and safety-data-sheet validity settings.

Before configuration, establish the applicable jurisdictions and have compliance owners define the purpose, list type, naming convention, and authoritative source for each list. Determine whether state-level scope is required and coordinate related product safety data sheet validity rules where those controls are part of the compliance design. Keep ownership and evidence of regulatory interpretation outside the list description so configuration changes remain traceable.

The lists are consumed when products are associated with regional restrictions and compliance users review product applicability by jurisdiction. Validate a list by adding a representative product through the related Restricted products function and confirming that it appears under the intended country or state without affecting another jurisdiction. Review list definitions and product assignments whenever regulations, operating regions, product composition, or distribution channels change. The available Learn reference is broad, so enforcement behavior and legal obligations must be confirmed by the responsible compliance function. Use the captured Restricted products regional lists page to maintain configuration within inspected controls. Captured controls include: New, Delete, Save, Restricted products, Product safety data sheet validity.

Test cases:

- `40.20.040.820.440.100` Create Restricted products regional lists — Prerequisite: open the committed Restricted products regional lists surface in USMF. Verify one objective: create restricted products regional lists and stop at the captured boundary; do not infer uninspected dialogs, confirmation, persistence, validation, or business outcomes.
- `40.20.040.820.440.200` Delete Restricted products regional lists — Prerequisite: open the committed Restricted products regional lists surface in USMF. Verify one objective: delete restricted products regional lists and stop at the captured boundary; do not infer uninspected dialogs, confirmation, persistence, validation, or business outcomes.
- `40.20.040.820.440.300` Update Restricted products regional lists — Prerequisite: open the committed Restricted products regional lists surface in USMF. Verify one objective: update restricted products regional lists and stop at the captured boundary; do not infer uninspected dialogs, confirmation, persistence, validation, or business outcomes.

### Configure date effective approved customer list in Dynamics 365 Supply Chain Management (40.20.040.850)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Production > Manufacturing quality

#### Configure and maintain approved item groups in Dynamics 365 Supply Chain Management (40.20.040.850.410)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Approved customer list > Approved item groups
- Menu item: QMSApprovedItemGroup
- Functional area: Functional areas > Operations > Production > Manufacturing quality

Approved item groups collect released items that share the same customer-eligibility policy. They reduce repeated approved-customer-list maintenance by letting an implementation team authorize a customer or approved customer group to buy every item assigned to the group.

Enable the Approved customer list functionality and establish the released products before creating groups. Give each group a stable identifier and description, then add items individually or use a controlled query to assign the intended set. Decide who owns group membership and whether the group represents a commercial agreement, private-label assortment, regulated product set, or another durable sales restriction. Review the Approved customers view to understand existing relationships before changing membership.

Approved item groups are referenced by approved customer list records and are evaluated for sales orders, sales quotations, and sales agreements according to the check methods on the customer and released product. Validate a group by authorizing it for a representative customer, confirming that a member item is accepted, and testing that a nonmember item follows the configured warning or blocking behavior. Govern membership changes because adding or removing one released item can immediately change which customers may buy it. Use the captured Approved item groups page to maintain configuration within inspected controls. Captured controls include: New, Delete, Save, Add. Captured tabs include: Items, Items list, Assign items using query, Approved customers.

Test cases:

- `40.20.040.850.410.100` Create Approved item groups — Create only the requested header on Approved item groups. Resolve explicit @companyId and approved environment; no example/default company. Require an explicit exact string identity and description; no implicit identifier or default. Reject an existing complete identity before New. Set each supplied header field separately and Save once. Reopen independently and compare each field; clicks are not persistence proof. Child membership, transaction/report acceptance and renewal remain separate requirements.
- `40.20.040.850.410.200` Delete Approved item groups — Prerequisite: open the committed Approved item groups surface in USMF. Verify one objective: delete approved item groups and stop at the captured boundary; do not infer uninspected dialogs, confirmation, persistence, validation, or business outcomes.
- `40.20.040.850.410.300` Update Approved item groups — Update only the requested header on Approved item groups. Resolve explicit @companyId and approved environment; no example/default company. Require an explicit exact string identity and description; no implicit identifier or default. Require a fresh full before-image and nonempty changes restricted to description; reject identity/validity changes. Save only if a requested value actually differs. Reopen independently and compare each field; clicks are not persistence proof. Child membership, transaction/report acceptance and renewal remain separate requirements.

### Integrate with a third party CPQ products with Dynamics 365 Supply Chain Management (40.20.040.900)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Item management

Integration with CPQ (Configure, Price, Quote) tools enables advanced product configuration and quoting.

#### Configure and maintain product entity identifier codes in Dynamics 365 Supply Chain Management (40.20.040.900.410)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Product entity identifier codes
- Menu item: EcoResProductEntityIdentifierCode
- Functional area: Functional areas > Operations > Item management

Product entity identifier codes define the identifier categories and codes used to consolidate product identifiers for export to external systems. They provide readable classifications for identifier types such as product, item, barcode, external, or other supported identifiers without replacing the identifiers maintained on the underlying product records.

Before configuration, select the legal entity that owns the global product master scope and the product category hierarchy used for synchronization. Confirm which identifier types target systems require, generate the available code types, and govern their names and descriptions so integrations interpret them consistently. Coordinate barcode setups and external-code classes because generated code types can depend on those definitions.

After code types are approved, the Create identifiers process populates the global product identifier table, and related identifier and scope data can be exported. Validate by generating codes, creating identifiers for a controlled product subset, and reconciling exported codes, scopes, and source identifiers. Schedule and monitor recurring creation only after the reconciliation succeeds. Review changes with product-data and integration owners because deleting or renaming a code type can exclude identifiers or change their meaning for receiving systems. Microsoft notes that this identifier export model has limited practical use and may change, so confirm target-system compatibility. Use the captured Product entity identifier codes page to maintain configuration within inspected controls. Captured controls include: New, Delete, Generate codes, Create identifiers.

Test cases:

- `40.20.040.900.410.100` Delete Product entity identifier codes — Prerequisite: open the committed Product entity identifier codes surface in USMF. Verify one objective: delete product entity identifier codes and stop at the captured boundary; do not infer uninspected dialogs, confirmation, persistence, validation, or business outcomes.

### Integrate with a third party CPQ products in Dynamics 365 Business Central (40.20.040.901)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Item management

To integrate BC with Third party CPQ products, go to app source and search for CPQ software solutions. Then install the app and you are  ready to go.

### Configure product as raw material or ingredient in Dynamics 365 Supply Chain Management (40.20.040.910)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

Products can be set up as raw materials or ingredients for use in manufacturing or assembly.

#### Configure product as raw material or ingredient (40.20.040.910.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

System process for configure product as raw material or ingredient, grounded in the EcoResProductListPage form.

Test cases:

- `40.20.040.910.100.100` Create and configure the record — Test case: create and configure the record.
- `40.20.040.910.100.200` Use Release products — Test case: use release products.
- `40.20.040.910.100.300` Use Product attributes — Test case: use product attributes.
- `40.20.040.910.100.400` Delete the record — Test case: delete the record.

#### Review expedite codes in Dynamics 365 Supply Chain Management (40.20.040.910.610)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Distribution > Expedite codes
- Menu item: MCRExpediteTable
- Functional area: Functional areas > Operations > Item management > Product information management

Expedite codes classify the urgency assigned to an order or delivery decision. Sales and distribution administrators create a unique code and description for each approved priority, such as a high priority that should ship as soon as possible or a low priority that can follow normal scheduling. Users can apply the code on individual sales orders, and the same classification can support mode-of-delivery setup. Define each level with operationally meaningful criteria so customer service, warehouse, and transportation teams interpret urgency consistently. Avoid creating duplicate labels that do not lead to a different action, and protect high-priority choices from routine use. Validate representative orders and delivery modes to confirm that the code is available and understood by downstream teams. Questions to ask include what circumstances justify expedited handling, who may assign or override urgency, and how additional cost or capacity is approved. Listen for indicators such as rush requests communicated outside the system, every order marked urgent, inconsistent priority language, or warehouse teams unable to distinguish service commitments. Owner mapping requires review before publication.

Test cases:

- `40.20.040.910.610.100` View expedite codes — Read procedure for expedite codes using the cached Expedite codes form profile.

### Configure product as a dispensed raw material or ingredient in Dynamics 365 Supply Chain Management (40.20.040.915)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

#### Configure product as a dispensed raw material or ingredient (40.20.040.915.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

System process for configure product as a dispensed raw material or ingredient, grounded in the EcoResProductListPage form.

Test cases:

- `40.20.040.915.100.100` Create and configure the record — Test case: create and configure the record.
- `40.20.040.915.100.200` Use Release products — Test case: use release products.
- `40.20.040.915.100.300` Use Product attributes — Test case: use product attributes.
- `40.20.040.915.100.400` Delete the record — Test case: delete the record.

### Configure a work in progress (WIP) product in Dynamics 365 Supply Chain Management (40.20.040.920)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

WIP products are tracked during production, allowing for cost accumulation and inventory management.

#### Configure a work in progress (WIP) product (40.20.040.920.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

System process for configure a work in progress (wip) product, grounded in the EcoResProductListPage form.

Test cases:

- `40.20.040.920.100.100` Create and configure the record — Test case: create and configure the record.
- `40.20.040.920.100.200` Use Release products — Test case: use release products.
- `40.20.040.920.100.300` Use Product attributes — Test case: use product attributes.
- `40.20.040.920.100.400` Delete the record — Test case: delete the record.

### Create a dummy product in Dynamics 365 Supply Chain Management (40.20.040.930)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

Dummy products are placeholders used for testing, training, or process validation.

#### Create a dummy product (40.20.040.930.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

System process for create a dummy product, grounded in the EcoResProductListPage form.

Test cases:

- `40.20.040.930.100.100` Create and configure the record — Test case: create and configure the record.
- `40.20.040.930.100.200` Use Release products — Test case: use release products.
- `40.20.040.930.100.300` Use Product attributes — Test case: use product attributes.
- `40.20.040.930.100.400` Delete the record — Test case: delete the record.

### Create maintenance items in Dynamics 365 Supply Chain Management (40.20.040.940)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

Maintenance items are products used for equipment upkeep, repairs, or facility management.

#### Create maintenance items (40.20.040.940.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

System process for create maintenance items, grounded in the EcoResProductListPage form.

Test cases:

- `40.20.040.940.100.100` Create and configure the record — Test case: create and configure the record.
- `40.20.040.940.100.200` Use Release products — Test case: use release products.
- `40.20.040.940.100.300` Use Product attributes — Test case: use product attributes.
- `40.20.040.940.100.400` Delete the record — Test case: delete the record.

### Create promotional or marketing materials in Dynamics 365 Supply Chain Management (40.20.040.950)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

These items are set up for tracking promotional goods, catalogs, or marketing collateral.

#### Create promotional or marketing materials (40.20.040.950.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

System process for create promotional or marketing materials, grounded in the EcoResProductListPage form.

Test cases:

- `40.20.040.950.100.100` Create and configure the record — Test case: create and configure the record.
- `40.20.040.950.100.200` Use Release products — Test case: use release products.
- `40.20.040.950.100.300` Use Product attributes — Test case: use product attributes.
- `40.20.040.950.100.400` Delete the record — Test case: delete the record.

### Create retail store hardware in Dynamics 365 Commerce (40.20.040.960)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Commerce
- Functional area: Functional areas > Operations > Item management

Retail hardware includes POS devices, scanners, and other equipment managed in Dynamics 365 Commerce.

### Create shop supplies in Dynamics 365 Supply Chain Management (40.20.040.970)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

Shop supplies are consumable items used in manufacturing, maintenance, or daily operations.

#### Create shop supplies (40.20.040.970.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

System process for create shop supplies, grounded in the EcoResProductListPage form.

Test cases:

- `40.20.040.970.100.100` Create and configure the record — Test case: create and configure the record.
- `40.20.040.970.100.200` Use Release products — Test case: use release products.
- `40.20.040.970.100.300` Use Product attributes — Test case: use product attributes.
- `40.20.040.970.100.400` Delete the record — Test case: delete the record.

### Manage a new product launch with projects in Dynamics 365 Project Operations (40.20.040.980)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Project management and accounting
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjProjectsListPage
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/finance/localizations/malaysia/my-00011-02-customer-debit-note-project-sales-2016-11; https://learn.microsoft.com/dynamics365/finance/localizations/malaysia/my-00011-03-customer-credit-note-project-sales; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

Projects can be used to coordinate and track activities, costs, and milestones for new product launches.

#### Manage a new product launch with a project (40.20.040.980.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Project management and accounting
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjProjectsListPage
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/finance/localizations/malaysia/my-00011-02-customer-debit-note-project-sales-2016-11; https://learn.microsoft.com/dynamics365/finance/localizations/malaysia/my-00011-03-customer-credit-note-project-sales; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

System process for manage a new product launch with a project, grounded in the ProjProjectsListPage form.

Test cases:

- `40.20.040.980.100.100` Create a product launch project — Test case: create a product launch project.
- `40.20.040.980.100.200` Track launch activities and milestones — Test case: track launch activities and milestones.

## Set product prices (40.20.050.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- APQC: 3.2.2.2 Establish guidelines for applying pricing and discounting of products/services
- Functional area: Business process catalog > Design to retire
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/design-to-retire-manage-product-pricing-overview

Managing product pricing is a pivotal aspect of organizational success, influencing profitability and competitive positioning. In today's dynamic business landscape, effective product pricing requires a comprehensive approach, and when using the suite of Dynamics 365 products organizations can achieve these goals. From Dynamics 365 Commerce to Customer Service, Field Service, Project Operations, Sales, and Supply Chain Management, these interconnected tools provide a robust framework for optimizing product pricing strategies.

Dynamics 365 enables organizations to seamlessly align pricing structures with market demands and competitive landscapes, fostering transparent relationships with clients. The suite facilitates agile responses to dynamic market changes, ensuring adaptability and strategic refinement to stay ahead. Specifically, in Dynamics 365 Commerce, businesses can apply advanced pricing models for both business to business (B2B) and business to consumer (B2C) scenarios, across channels such as online, in store, and in the back office, enhancing their merchandising strategies and delivering personalized pricing experiences to diverse customer segments.

The process of managing product pricing involves a series of interconnected business processes crucial for organizational efficiency. Beginning with the definition of a robust product catalog and strategy, organizations can introduce new products seamlessly, strategically positioning them in the market. The management of product pricing involves meticulous determination of prices and eligibility for discounts, ensuring offerings align with market demands.

Simultaneously, defining product costing becomes paramount for maintaining profitability. The holistic approach extends to managing the entire product lifecycle, from introduction to retirement, ensuring continuous refinement and strategic adaptation. This integrated process within Dynamics 365 empowers organizations to navigate the complexities of product pricing with agility and foresight, contributing to sustained success.

In an organization focused on products, especially when downstream processes such as procure to pay, prospect to quote, order to cash, plan to produce, project to profit, case to resolution, service to cash, and/or record to report are part of the Dynamics 365 implementation, early consideration of business processes related to managing product pricing is essential.

The data and output of these processes impact various downstream operations and defining them early in the project ensures overall project success. If Dynamics 365 won't serve as the system of record for product data, integrations to the designated system should be considered early in the planning phase.

### Determine product price and discount eligibility in Dynamics 365 Supply Chain Management (40.20.050.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

#### Determine product price and discount eligibility (40.20.050.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

System process for determine product price and discount eligibility, grounded in the PriceDiscAdmTable_Sales form.

Test cases:

- `40.20.050.100.100.100` Create and configure the record — Test case: create and configure the record.
- `40.20.050.100.100.200` Use Lines — Test case: use lines.
- `40.20.050.100.100.300` Use Post — Test case: use post.
- `40.20.050.100.100.400` Delete the record — Test case: delete the record.

#### Create and configure trade agreement journal names in Dynamics 365 Supply Chain Management (40.20.050.100.610)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Prices and discounts > Trade agreement journal names
- Menu item: PriceDiscAdmName_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Trade agreement journal names define reusable journal categories for maintaining sales prices and discounts. Each name gives pricing administrators a consistent entry point and default relation for journals that create or update customer, item, group, or all-record trade agreement lines.

Create a controlled journal name and description for each distinct pricing-maintenance purpose, then select the appropriate default relation. Align names with pricing ownership, approval practices, and the trade agreement types used by the organization. Avoid duplicate names that obscure whether a journal is intended for base prices, line discounts, multiline discounts, or another governed pricing activity.

The names are selected when trade agreement journals are created and posted, after which valid agreement lines influence price and discount determination on sales transactions. Validate each name by creating a representative journal, confirming the expected relation defaults, posting approved lines, and testing price calculation within the intended effective dates and dimensions. Review journal names when pricing governance or trade agreement policy changes, because incorrect defaults can lead to misclassified or unintended pricing records. Owner mapping requires review before publication.

Test cases:

- `40.20.050.100.610.100` Create trade agreement journal names — Create procedure for trade agreement journal names using the cached Trade agreement journal names form profile.
- `40.20.050.100.610.200` Delete trade agreement journal names — Delete procedure for trade agreement journal names using the cached Trade agreement journal names form profile.

#### Create and configure price component code in Dynamics 365 Supply Chain Management (40.20.050.100.710)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Pricing management
- Products: Supply Chain Management
- Menu path: Pricing management > Setup > Price component codes > Price component codes
- Menu item: GUPPriceComponentCode
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Use the captured Price component codes surface to create and configure price component code in Dynamics 365 Supply Chain Management. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `40.20.050.100.710.100` Create price component code — Prerequisite: open the cached Price component codes page and perform one profile-supported objective: Create price component code. Do not infer continuation beyond captured controls.
- `40.20.050.100.710.200` View price component code — Prerequisite: open the cached Price component codes page and perform one profile-supported objective: View price component code. Do not infer continuation beyond captured controls.
- `40.20.050.100.710.300` Add header price attribute group — Prerequisite: open the cached Price component codes page and perform one profile-supported objective: Add header price attribute group. Do not infer continuation beyond captured controls.
- `40.20.050.100.710.400` Move up — Prerequisite: open the cached Price component codes page and perform one profile-supported objective: Move up. Do not infer continuation beyond captured controls.
- `40.20.050.100.710.500` Move down — Prerequisite: open the cached Price component codes page and perform one profile-supported objective: Move down. Do not infer continuation beyond captured controls.

#### Review discount periods in Dynamics 365 Supply Chain Management (40.20.050.100.910)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Supply Chain Management
- Menu path: Retail and Commerce > Pricing and discounts > Discount periods
- Menu item: RetailDiscountValidationPeriod
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Review discount periods in Dynamics 365 Supply Chain Management is performed by pricing administrators when the business needs to review or maintain this surface. Open Retail and Commerce > Pricing and discounts > Discount periods from the home page. Relevant captured information includes Company, Discount period number, Start time, Restricted time. Use the supported operations recorded in the child test cases; do not assume that an empty page or an uninspected dialog supports editing. Review the applicable record or page context before invoking a named action. Stop at the captured boundary when a continuation is not documented, and hand unresolved questions to the responsible owner. Questions to ask include how time-limited offers are approved, what exceptions apply across trading days, and who reviews overlapping eligibility windows. Listen for indicators such as overnight trading, overlapping offers, and inconsistent eligibility times.

Test cases:

- `40.20.050.100.910.100` View discount period — Start at the Dynamics 365 home page with access to Retail and Commerce > Pricing and discounts > Discount periods. Use an authorized test context and project-supplied values when a record is required. Objective: View discount period. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.

### Use groups to mass apply prices and discounts in Dynamics 365 Supply Chain Management (40.20.050.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Group customers, vendors, items, or freight charge codes for mass applying prices and discounts in Dynamics 365 SCM

#### Use groups to mass apply prices and discounts (40.20.050.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

System process for use groups to mass apply prices and discounts, grounded in the PriceDiscAdmTable_Sales form.

Test cases:

- `40.20.050.200.100.100` Create and configure the record — Test case: create and configure the record.
- `40.20.050.200.100.200` Use Lines — Test case: use lines.
- `40.20.050.200.100.300` Use Post — Test case: use post.
- `40.20.050.200.100.400` Delete the record — Test case: delete the record.

#### Create and configure item discount group in Dynamics 365 Supply Chain Management (40.20.050.200.710)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management>  Setup>  Price/discount>  Item discount groups
- Menu item: PriceDiscGroup_Invent
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Use the captured Item discount groups surface to create and configure item discount group in Dynamics 365 Supply Chain Management. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `40.20.050.200.710.100` Create item discount group — Prerequisite: open the cached Item discount groups page and perform one profile-supported objective: Create item discount group. Do not infer continuation beyond captured controls.
- `40.20.050.200.710.200` View item discount group — Prerequisite: open the cached Item discount groups page and perform one profile-supported objective: View item discount group. Do not infer continuation beyond captured controls.
- `40.20.050.200.710.300` View trade agreements (sales) — Prerequisite: open the cached Item discount groups page and perform one profile-supported objective: View trade agreements (sales). Do not infer continuation beyond captured controls.
- `40.20.050.200.710.400` View line discount — Prerequisite: open the cached Item discount groups page and perform one profile-supported objective: View line discount. Do not infer continuation beyond captured controls.
- `40.20.050.200.710.500` View trade agreements (purchase) — Prerequisite: open the cached Item discount groups page and perform one profile-supported objective: View trade agreements (purchase). Do not infer continuation beyond captured controls.

### Use charges quantity to apply additional costs in Dynamics 365 Supply Chain Management (40.20.050.225)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Change the way prices and discounts are calculated by using multiples (charges quantities) in Dynamics 365 SCM

#### Use charges quantity to apply additional costs (40.20.050.225.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

System process for use charges quantity to apply additional costs, grounded in the PriceDiscAdmTable_Sales form.

Test cases:

- `40.20.050.225.100.100` Create and configure the record — Test case: create and configure the record.
- `40.20.050.225.100.200` Use Lines — Test case: use lines.
- `40.20.050.225.100.300` Use Post — Test case: use post.
- `40.20.050.225.100.400` Delete the record — Test case: delete the record.

### Use price charges to apply costs in Dynamics 365 Supply Chain Management (40.20.050.250)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Add a fixed amount to the cost or discount of an item (price charges) in Dynamics 365 SCM

#### Use price charges to apply costs (40.20.050.250.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

System process for use price charges to apply costs, grounded in the PriceDiscAdmTable_Sales form.

Test cases:

- `40.20.050.250.100.100` Create and configure the record — Test case: create and configure the record.
- `40.20.050.250.100.200` Use Lines — Test case: use lines.
- `40.20.050.250.100.300` Use Post — Test case: use post.
- `40.20.050.250.100.400` Delete the record — Test case: delete the record.

### Assign a customer to a price list in Dynamics 365 Supply Chain Management (40.20.050.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Add a fixed amount to the cost or discount of an item (price charges) in Dynamics 365 SCM

#### Assign a customer to a price list (40.20.050.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

System process for assign a customer to a price list, grounded in the PriceDiscAdmTable_Sales form.

Test cases:

- `40.20.050.300.100.100` Create and configure the record — Test case: create and configure the record.
- `40.20.050.300.100.200` Use Lines — Test case: use lines.
- `40.20.050.300.100.300` Use Post — Test case: use post.
- `40.20.050.300.100.400` Delete the record — Test case: delete the record.

### Use attribute-based pricing in Dynamics 365 Supply Chain Management (40.20.050.325)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Attribute-based pricing adjusts prices based on product characteristics (e.g., size, color).

#### Use attribute-based pricing (40.20.050.325.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

System process for use attribute-based pricing, grounded in the PriceDiscAdmTable_Sales form.

Test cases:

- `40.20.050.325.100.100` Create and configure the record — Test case: create and configure the record.
- `40.20.050.325.100.200` Use Lines — Test case: use lines.
- `40.20.050.325.100.300` Use Post — Test case: use post.
- `40.20.050.325.100.400` Delete the record — Test case: delete the record.

#### Pricing management > Setup > Price component codes > Price component code setup (40.20.050.325.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Exact source-grounded definition owner; child cases distinguish typed Read from input preparation and do not infer a UI route.

Test cases:

- `40.20.050.325.110.100` Typed Read: Read the exact typed definition — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. Use the exact identity, fields and negative boundaries below; a source capture is not a certification of a future runtime result.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-price-component-code-setup version: 2.0-pilot description: "Use when configuring, maintaining, or verifying Price component code setup in Supply Chain Management." metadata: kind: deliverable-skill schemaVersion: 2.0-pilot effectiveId: d6689987c61231v0 microsoftId: d6689987c61231v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Supply Chain Management entryVerified: false acceptedDescription: '' configurationKeys: '' countryRegionCodes: '' featureManagementKeys: GUPGlobalEnableFeature ---  # Pricing management > Setup > Price component codes > Price component code setup  ## Description  Price component code setup defines the settings that govern Pricing management behavior for the selected organization. Implementation teams use price component code setup when establishing the module so defaults, controls, integrations, and processing choices follow the approved operating model.  Before configuration, identify the business owners for the affected policies and confirm prerequisite master data, security roles, related setup, and external services where applicable. Review the available setting groups as one design because choices can interact across transactions, automation, reporting, and exception handling. Document organization-specific decisions and avoid enabling options whose operational ownership or downstream impact is not understood.  Validate price component code setup with representative Pricing management scenarios that exercise the settings being enabled, including expected exceptions and any scheduled or integrated processing. Confirm that users receive the intended defaults and controls and that related records, documents, or reports remain consistent. Regression-test affected scenarios whenever the settings change.  ## Execution contract  Menu path: `Pricing management > Setup > Price component codes > Price component code setup` Menu item: `&mi=Display:GUPPriceComponentCodeSetup`  ## Exact typed SOURCE definition: PriceComponentCodes  This additive typed source is nonexecutable and entryVerified=false. It does not change an existing UI/manual/cache readiness claim or alias. Accepted menu `&mi=Display:GUPPriceComponentCodeSetup`, configuration ``, country `` and feature `GUPGlobalEnableFeature` remain gates, not enablement proof. No record query or business action was performed to author this model. Empty Relationships are not reference resolution, dependency absence or persistence proof.  This COMPANY model has FOUR keys ONLY: `dataAreaId` max4, `Name` REQUIRED max80, `PriceAttributeGroup` max60 and `SourceLevel` Header0/Line1. Read identity requires ALL FOUR explicit components, including intentional blank group; omission is not blank or default Header0. Name/group/sourcelevel are readonly-existing AND editable-on-create. `PriceComponent` is REQUIRED and create-only but NOT a fifth key. MANDATORY CLAIM ERRATUM: the original sealed procedure said 'REQUIRED PriceComponent and MaintenanceMode'. That REQUIRED modifier does NOT apply to MaintenanceMode. ONLY Name and PriceComponent have explicit IsRequired markers. MaintenanceMode IsRequired is NOT returned; no required/optional/default policy is invented. MaintenanceMode is readonly-existing/editable-on-create, NOT a key, and its GUPPriceComponentCodeMaintenanceMode enum domain is NOT returned: assignment stays HELD. The original claim remains immutable in structured evidence, qualified by np20-fix.json; no new metadata contract or replay is represented. PriceComponent exact sparse values are 0,1,2,3,4,7,8,10,11; no5/6/9, default or zero loss. RetailDiscountConcurrency Exclusive0/BestPrice1/Compounded2/AlwaysApply3/PriceAttributeCombinationPriority4 is DISTINCT from GUPAutoChargeConcurrency AlwaysApply0/PriceAttributeCombinationPriority1. Header/Line NoYes All flags do not prove blank-group clearing or source-level precedence. Priority Int has no range/default/rank algorithm. Existing BPC APPROVED/COMPLETE UI alias/cache proof remains intact; this nonexecutable typed overlay does not downgrade old UI proof or remove operations.  Literal metadata Name `PriceComponentCode`, AOT `GUPPriceComponentCodeEntity`; discovered entity set `PriceComponentCodes`.  Full primary key in declared order: `dataAreaId`, `Name`, `PriceAttributeGroup`, `SourceLevel`.  | Exact field | Declared LIVE constraints | |---|---| | `dataAreaId` | {"Type": "String", "Label": "Company", "MaxLength": 4} | | `Name` | {"Type": "String", "Label": "Price component code", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 80} | | `PriceAttributeGroup` | {"Type": "String", "Label": "Price attribute group", "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 60} | | `SourceLevel` | {"Type": "Enum", "Label": "SourceLevel", "IsReadOnly": true, "IsEditableOnCreate": true, "EnumType": "GUPPricingAttributeSourceLevel", "EnumNamespace": "Microsoft.Dynamics.DataEntities"} | | `PriceComponentCodeGroup` | {"Type": "String", "Label": "Price component code group", "MaxLength": 60} | | `PriceComponent` | {"Type": "Enum", "Label": "Price component", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "EnumType": "GUPPriceComponent", "EnumNamespace": "Microsoft.Dynamics.DataEntities"} | | `ConcurrencyMode` | {"Type": "Enum", "Label": "Default discount concurrency mode", "EnumType": "RetailDiscountConcurrency", "EnumNamespace": "Microsoft.Dynamics.DataEntities"} | | `Description` | {"Type": "String", "Label": "Description", "MaxLength": 60} | | `MaintenanceMode` | {"Type": "Enum", "Label": "Maintenance mode", "IsReadOnly": true, "IsEditableOnCreate": true, "EnumType": "GUPPriceComponentCodeMaintenanceMode", "EnumNamespace": "Microsoft.Dynamics.DataEntities"} | | `Priority` | {"Type": "Int", "Label": "Rank"} | | `HeaderPriceAttributeGroupAllEnabled` | {"Type": "Enum", "Label": "Use all in header group", "EnumType": "NoYes", "EnumNamespace": "Microsoft.Dynamics.DataEntities"} | | `AutoChargesConcurrencyMode` | {"Type": "Enum", "Label": "Default auto charge concurrency mode", "EnumType": "GUPAutoChargeConcurrency", "EnumNamespace": "Microsoft.Dynamics.DataEntities"} | | `LinePriceAttributeGroupAllEnabled` | {"Type": "Enum", "Label": "Use all in line group", "EnumType": "NoYes", "EnumNamespace": "Microsoft.Dynamics.DataEntities"} |  Exact returned enum domains (unlisted domains remain unresolved):  - `GUPPricingAttributeSourceLevel`: `{"Header": 0, "Line": 1}` - `GUPPriceComponent`: `{"BasePriceInventoryPrice": 1, "BasePriceSalesPrice": 2, "BasePricePurchasePrice": 0, "SalesTradeAgreement": 3, "PriceMarginComponentAdjustment": 4, "RetailDiscounts": 7, "AutoCharges": 8, "RebateManagement": 10, "RetailShippingDiscounts": 11}` - `RetailDiscountConcurrency`: `{"Exclusive": 0, "BestPrice": 1, "Compounded": 2, "AlwaysApply": 3, "PriceAttributeCombinationPriority": 4}` - `NoYes`: `{"No": 0, "Yes": 1}` - `GUPAutoChargeConcurrency`: `{"AlwaysApply": 0, "PriceAttributeCombinationPriority": 1}`  ### Read the exact typed definition  Operation key: `source:d6689987c61231v0:read-typed-definition`  Expected result: Under a separately verified authorized read transport, return at most one exact complete key and bounded declared projection, or explicitly report missing, ambiguous or denied access. This source authoring does not execute that read or establish public transport.  - 1. Accept caller @definitionIdentity; require explicit presence of every declared key component, not truthiness. Preserve zero and intentional blanks. Omitted keys are not blanks, defaults or wildcards. - 2. Require all FOUR exact key components explicitly. Keep intentional blank PriceAttributeGroup and SourceLevel Header0 distinct from omitted inputs. Select the declared scalar fields only; raw MaintenanceMode may be observed without interpreting it as an allowed input value. Never add PriceComponent or MaintenanceMode to the key. - 3. Check supplied string lengths and enum domains exactly as returned above. Unknown type/null acceptance stays an explicit input issue; do not coerce, substitute a related entity, or resolve references using broad queries. - 4. Bind only the independently authorized `PriceComponentCodes` / `GUPPriceComponentCodeEntity` read transport under separate authority. Use the full key and bounded projection; zero matches is missing, more than one ambiguous, denied access explicit. Do not select a substitute or claim exhaustive absence from pagination. - 5. Compare every returned key component exactly and report literal scalar values/mismatches separately. Do not infer validation, links, references, ownership, rule evaluation, price ordering or business persistence from row existence.  ### Prepare omission-aware typed definition inputs  Operation key: `source:d6689987c61231v0:prepare-typed-inputs`  Expected result: Produce only caller-supplied typed SOURCE values and explicit unresolved-input holds; preserve omission separately from blank, null, false and zero. This prepares neither an enabled Create nor a UI/API mutation.  - 1. Accept caller @definitionInputs only for the exact declared fields; report unknown fields explicitly. Keep all omitted values omitted instead of filling defaults or silently removing requested fields. - 2. Require only the explicit metadata-required Name and PriceComponent. Validate supplied Name80/group60/company4 and each enum against ITS OWN exact domain. Do not fill omitted company/group/SourceLevel or default Header0. PriceComponentCodeGroup60/Description60/PriorityInt have no supplied required/range/default policy. Do not accept or assign MaintenanceMode until its domain is independently grounded; report that hold, do not guess requiredness or drop it silently. Keep supplied Header/Line flags distinct without clearing IDs or computing precedence. No pricing activation, Validate, discount/rebate/tax/invoice mutation, recalculation, links or posting-profile creation. - 3. Validate each supplied field using its exact returned type, string bound and OWN enum domain; preserve zero, required-field presence and intentional blanks without inferring a global blank/default policy. Missing enum domains block assignment instead of creating guessed values. - 4. Retain readonly-existing and explicit editable-on-create flags exactly. Absence of those flags is not requiredness, edit permission or a Create ban; metadata alone never authorizes ordinary key Update, a UI setter or an API transport. - 5. Keep the entire candidate and explicit holds for separate exact UI/reference/owner/transport/persistence review. No Save/Create/Update/Delete, action invocation, feature/company change, business/security query or financial operation is executed by these source-only steps.  Use the fresh exact identity/key/company/projection contract and field validation in case 40.20.050.325.110.110 before constructing a typed Read. The pinned futureQueryShape is illustrative, not runnable parameter syntax; do not execute it unchanged or infer absent metadata flags.
- `40.20.050.325.110.110` Prepare: Prepare omission-aware typed definition inputs — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-price-component-code-setup version: 2.0-pilot description: "Use when configuring, maintaining, or verifying Price component code setup in Supply Chain Management." metadata: kind: deliverable-skill schemaVersion: 2.0-pilot effectiveId: d6689987c61231v0 microsoftId: d6689987c61231v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Supply Chain Management entryVerified: false acceptedDescription: '' configurationKeys: '' countryRegionCodes: '' featureManagementKeys: GUPGlobalEnableFeature ---  # Pricing management > Setup > Price component codes > Price component code setup  ## Description  Price component code setup defines the settings that govern Pricing management behavior for the selected organization. Implementation teams use price component code setup when establishing the module so defaults, controls, integrations, and processing choices follow the approved operating model.  Before configuration, identify the business owners for the affected policies and confirm prerequisite master data, security roles, related setup, and external services where applicable. Review the available setting groups as one design because choices can interact across transactions, automation, reporting, and exception handling. Document organization-specific decisions and avoid enabling options whose operational ownership or downstream impact is not understood.  Validate price component code setup with representative Pricing management scenarios that exercise the settings being enabled, including expected exceptions and any scheduled or integrated processing. Confirm that users receive the intended defaults and controls and that related records, documents, or reports remain consistent. Regression-test affected scenarios whenever the settings change.  ## Execution contract  Menu path: `Pricing management > Setup > Price component codes > Price component code setup` Menu item: `&mi=Display:GUPPriceComponentCodeSetup`  ## Exact typed SOURCE definition: PriceComponentCodes  This additive typed source is nonexecutable and entryVerified=false. It does not change an existing UI/manual/cache readiness claim or alias. Accepted menu `&mi=Display:GUPPriceComponentCodeSetup`, configuration ``, country `` and feature `GUPGlobalEnableFeature` remain gates, not enablement proof. No record query or business action was performed to author this model. Empty Relationships are not reference resolution, dependency absence or persistence proof.  This COMPANY model has FOUR keys ONLY: `dataAreaId` max4, `Name` REQUIRED max80, `PriceAttributeGroup` max60 and `SourceLevel` Header0/Line1. Read identity requires ALL FOUR explicit components, including intentional blank group; omission is not blank or default Header0. Name/group/sourcelevel are readonly-existing AND editable-on-create. `PriceComponent` is REQUIRED and create-only but NOT a fifth key. MANDATORY CLAIM ERRATUM: the original sealed procedure said 'REQUIRED PriceComponent and MaintenanceMode'. That REQUIRED modifier does NOT apply to MaintenanceMode. ONLY Name and PriceComponent have explicit IsRequired markers. MaintenanceMode IsRequired is NOT returned; no required/optional/default policy is invented. MaintenanceMode is readonly-existing/editable-on-create, NOT a key, and its GUPPriceComponentCodeMaintenanceMode enum domain is NOT returned: assignment stays HELD. The original claim remains immutable in structured evidence, qualified by np20-fix.json; no new metadata contract or replay is represented. PriceComponent exact sparse values are 0,1,2,3,4,7,8,10,11; no5/6/9, default or zero loss. RetailDiscountConcurrency Exclusive0/BestPrice1/Compounded2/AlwaysApply3/PriceAttributeCombinationPriority4 is DISTINCT from GUPAutoChargeConcurrency AlwaysApply0/PriceAttributeCombinationPriority1. Header/Line NoYes All flags do not prove blank-group clearing or source-level precedence. Priority Int has no range/default/rank algorithm. Existing BPC APPROVED/COMPLETE UI alias/cache proof remains intact; this nonexecutable typed overlay does not downgrade old UI proof or remove operations.  Literal metadata Name `PriceComponentCode`, AOT `GUPPriceComponentCodeEntity`; discovered entity set `PriceComponentCodes`.  Full primary key in declared order: `dataAreaId`, `Name`, `PriceAttributeGroup`, `SourceLevel`.  | Exact field | Declared LIVE constraints | |---|---| | `dataAreaId` | {"Type": "String", "Label": "Company", "MaxLength": 4} | | `Name` | {"Type": "String", "Label": "Price component code", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 80} | | `PriceAttributeGroup` | {"Type": "String", "Label": "Price attribute group", "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 60} | | `SourceLevel` | {"Type": "Enum", "Label": "SourceLevel", "IsReadOnly": true, "IsEditableOnCreate": true, "EnumType": "GUPPricingAttributeSourceLevel", "EnumNamespace": "Microsoft.Dynamics.DataEntities"} | | `PriceComponentCodeGroup` | {"Type": "String", "Label": "Price component code group", "MaxLength": 60} | | `PriceComponent` | {"Type": "Enum", "Label": "Price component", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "EnumType": "GUPPriceComponent", "EnumNamespace": "Microsoft.Dynamics.DataEntities"} | | `ConcurrencyMode` | {"Type": "Enum", "Label": "Default discount concurrency mode", "EnumType": "RetailDiscountConcurrency", "EnumNamespace": "Microsoft.Dynamics.DataEntities"} | | `Description` | {"Type": "String", "Label": "Description", "MaxLength": 60} | | `MaintenanceMode` | {"Type": "Enum", "Label": "Maintenance mode", "IsReadOnly": true, "IsEditableOnCreate": true, "EnumType": "GUPPriceComponentCodeMaintenanceMode", "EnumNamespace": "Microsoft.Dynamics.DataEntities"} | | `Priority` | {"Type": "Int", "Label": "Rank"} | | `HeaderPriceAttributeGroupAllEnabled` | {"Type": "Enum", "Label": "Use all in header group", "EnumType": "NoYes", "EnumNamespace": "Microsoft.Dynamics.DataEntities"} | | `AutoChargesConcurrencyMode` | {"Type": "Enum", "Label": "Default auto charge concurrency mode", "EnumType": "GUPAutoChargeConcurrency", "EnumNamespace": "Microsoft.Dynamics.DataEntities"} | | `LinePriceAttributeGroupAllEnabled` | {"Type": "Enum", "Label": "Use all in line group", "EnumType": "NoYes", "EnumNamespace": "Microsoft.Dynamics.DataEntities"} |  Exact returned enum domains (unlisted domains remain unresolved):  - `GUPPricingAttributeSourceLevel`: `{"Header": 0, "Line": 1}` - `GUPPriceComponent`: `{"BasePriceInventoryPrice": 1, "BasePriceSalesPrice": 2, "BasePricePurchasePrice": 0, "SalesTradeAgreement": 3, "PriceMarginComponentAdjustment": 4, "RetailDiscounts": 7, "AutoCharges": 8, "RebateManagement": 10, "RetailShippingDiscounts": 11}` - `RetailDiscountConcurrency`: `{"Exclusive": 0, "BestPrice": 1, "Compounded": 2, "AlwaysApply": 3, "PriceAttributeCombinationPriority": 4}` - `NoYes`: `{"No": 0, "Yes": 1}` - `GUPAutoChargeConcurrency`: `{"AlwaysApply": 0, "PriceAttributeCombinationPriority": 1}`  ### Read the exact typed definition  Operation key: `source:d6689987c61231v0:read-typed-definition`  Expected result: Under a separately verified authorized read transport, return at most one exact complete key and bounded declared projection, or explicitly report missing, ambiguous or denied access. This source authoring does not execute that read or establish public transport.  - 1. Accept caller @definitionIdentity; require explicit presence of every declared key component, not truthiness. Preserve zero and intentional blanks. Omitted keys are not blanks, defaults or wildcards. - 2. Require all FOUR exact key components explicitly. Keep intentional blank PriceAttributeGroup and SourceLevel Header0 distinct from omitted inputs. Select the declared scalar fields only; raw MaintenanceMode may be observed without interpreting it as an allowed input value. Never add PriceComponent or MaintenanceMode to the key. - 3. Check supplied string lengths and enum domains exactly as returned above. Unknown type/null acceptance stays an explicit input issue; do not coerce, substitute a related entity, or resolve references using broad queries. - 4. Bind only the independently authorized `PriceComponentCodes` / `GUPPriceComponentCodeEntity` read transport under separate authority. Use the full key and bounded projection; zero matches is missing, more than one ambiguous, denied access explicit. Do not select a substitute or claim exhaustive absence from pagination. - 5. Compare every returned key component exactly and report literal scalar values/mismatches separately. Do not infer validation, links, references, ownership, rule evaluation, price ordering or business persistence from row existence.  ### Prepare omission-aware typed definition inputs  Operation key: `source:d6689987c61231v0:prepare-typed-inputs`  Expected result: Produce only caller-supplied typed SOURCE values and explicit unresolved-input holds; preserve omission separately from blank, null, false and zero. This prepares neither an enabled Create nor a UI/API mutation.  - 1. Accept caller @definitionInputs only for the exact declared fields; report unknown fields explicitly. Keep all omitted values omitted instead of filling defaults or silently removing requested fields. - 2. Require only the explicit metadata-required Name and PriceComponent. Validate supplied Name80/group60/company4 and each enum against ITS OWN exact domain. Do not fill omitted company/group/SourceLevel or default Header0. PriceComponentCodeGroup60/Description60/PriorityInt have no supplied required/range/default policy. Do not accept or assign MaintenanceMode until its domain is independently grounded; report that hold, do not guess requiredness or drop it silently. Keep supplied Header/Line flags distinct without clearing IDs or computing precedence. No pricing activation, Validate, discount/rebate/tax/invoice mutation, recalculation, links or posting-profile creation. - 3. Validate each supplied field using its exact returned type, string bound and OWN enum domain; preserve zero, required-field presence and intentional blanks without inferring a global blank/default policy. Missing enum domains block assignment instead of creating guessed values. - 4. Retain readonly-existing and explicit editable-on-create flags exactly. Absence of those flags is not requiredness, edit permission or a Create ban; metadata alone never authorizes ordinary key Update, a UI setter or an API transport. - 5. Keep the entire candidate and explicit holds for separate exact UI/reference/owner/transport/persistence review. No Save/Create/Update/Delete, action invocation, feature/company change, business/security query or financial operation is executed by these source-only steps.  Fresh exact metadata and typed Read shape (supersedes only older field observations, never grants execution authority): { "scope": { "entitySetName": "PriceComponentCodes", "entityName": "PriceComponentCode", "aotName": "GUPPriceComponentCodeEntity", "rootTableIsGlobal": false, "rootTableIdIsNotBusinessIdentity": 29996, "observedCompany": "CCUS", "requiredFields": [ "Name", "PriceComponent" ], "missingEnumDomains": [ "GUPPriceComponentCodeMaintenanceMode" ], "interpretation": "Absent flags are unknown, not false. MaxLength 0/2147483647 are literal observed metadata, not approved payload sizes. No returned domain is invented. RootTableId is never a reference resolver. Public inherited write acceptance was not fetched." }, "readCandidate": { "kind": "read-candidate", "enabled": false, "executed": false, "actualExplicitKeyFields": [ "dataAreaId", "Name", "PriceAttributeGroup", "SourceLevel" ], "keyTypes": { "dataAreaId": { "Type": "String", "Label": "Company", "MaxLength": 4 }, "Name": { "Type": "String", "Label": "Price component code", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 80 }, "PriceAttributeGroup": { "Type": "String", "Label": "Price attribute group", "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 60 }, "SourceLevel": { "Type": "Enum", "Label": "SourceLevel", "IsReadOnly": true, "IsEditableOnCreate": true, "EnumType": "GUPPricingAttributeSourceLevel", "EnumNamespace": "Microsoft.Dynamics.DataEntities" } }, "exactIdentityBindings": { "companyIdParameterFromInput": "dataAreaId", "nonCompanyPredicates": [ { "field": "Name", "input": "@Name", "constraintSource": "fieldContract.fields.Name.observed" }, { "field": "PriceAttributeGroup", "input": "@PriceAttributeGroup", "constraintSource": "fieldContract.fields.PriceAttributeGroup.observed" }, { "field": "SourceLevel", "input": "@SourceLevel", "constraintSource": "fieldContract.fields.SourceLevel.observed" } ], "everyKeyComponentRequiredForIdentity": true }, "projection": [ "dataAreaId", "Name", "PriceAttributeGroup", "SourceLevel", "PriceComponentCodeGroup", "PriceComponent", "ConcurrencyMode", "Description", "MaintenanceMode", "Priority", "HeaderPriceAttributeGroupAllEnabled", "AutoChargesConcurrencyMode", "LinePriceAttributeGroupAllEnabled" ], "excludedSecretFields": [], "futureQueryTool": "CXGFOMCP-data_find_entities_sql", "queryInvoked": false, "futureQueryShape": "SELECT TOP 2 e.Name AS [Name], e.PriceAttributeGroup AS [PriceAttributeGroup], e.SourceLevel AS [SourceLevel], e.PriceComponentCodeGroup AS [PriceComponentCodeGroup], e.PriceComponent AS [PriceComponent], e.ConcurrencyMode AS [ConcurrencyMode], e.Description AS [Description], e.MaintenanceMode AS [MaintenanceMode], e.Priority AS [Priority], e.HeaderPriceAttributeGroupAllEnabled AS [HeaderPriceAttributeGroupAllEnabled], e.AutoChargesConcurrencyMode AS [AutoChargesConcurrencyMode], e.LinePriceAttributeGroupAllEnabled AS [LinePriceAttributeGroupAllEnabled] FROM PriceComponentCodes e WHERE e.Name = @Name AND e.PriceAttributeGroup = @PriceAttributeGroup AND e.SourceLevel = @SourceLevel", "futureQueryShapeIsExecutable": false, "placeholderPolicy": "Illustrative typed input markers only, not a parameter API or runnable SQL. Construct literal syntax only after separate authorization and current contract validation. Company-specific dataAreaId is bound through companyId; do not silently omit other keys. For Cross-company only, SELECT dataAreaId and filter its exact value. String/date/guid/enum literals require transport-specific validation.", "companyContext": "Explicit approved companyId must match dataAreaId key; CCUS is observed, never a default.", "resultHandling": "No match, denied access, multiple matches or incomplete identity remain explicit; never pick a first row or broaden the scope.", "gates": "Separate read authority, native access and verified source binding required. No business records were read for this research." }, "mutationResearch": { "candidateOnly": true, "enabled": false, "essentialMissingInputs": [ "All dataAreaId, Name, PriceAttributeGroup and SourceLevel key components; do not omit a blank-looking component.", "Required PriceComponent and separately approved create-only MaintenanceMode if requested; its enum values were NOT returned.", "Requested mutable component fields with actual domain values and exact group references.", "Reviewed source/public write contract; no key/create-only edits, price calculation, activation, posting or automatic attribute-group creation." ], "independentlyVerifiedPublicWriteContract": false, "mandatoryFieldsFromFreshMetadata": [ "Name", "PriceComponent" ], "fullKeyFieldsRequiredEvenWithoutIsRequiredFlag": [ "dataAreaId", "Name", "PriceAttributeGroup", "SourceLevel" ], "note": "Metadata-backed source/input drafting is not approval, dispatch, persistence evidence, readiness, native authority or a supported CRUD implementation." } }

#### Create and configure an attribute-based pricing formula in Dynamics 365 Supply Chain Management (40.20.050.325.200)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Prices and discounts > Attribute-based pricing details
- Menu item: &mi=Display:PDSCalculationTable
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Create the attribute-based pricing formula header, then enter and validate its equation using the existing variable-maintenance procedure at 40.20.050.325.300.100. Retain formula identity, name and description and explicit units/range assumptions. Equation validation is a configuration check, not an evaluated transaction price or product association. Do not use the unrelated constraint-based product configurator price-model editor.

Test cases:

- `40.20.050.325.200.100` Create an attribute-based pricing formula — Open PDSCalculationTable, select New, enter supplied Attribute-based pricing ID, and supplied Name/Description in header fields. Select Save and record actual response. This creates a header only; do not enter an equation, validate a formula or apply prices. Continue through the separately proposed Enter and validate equation procedure for the same existing pricing ID after its approved variables have been maintained; header Save is not equation validation.
- `40.20.050.325.200.200` Enter and validate an attribute-based pricing equation — For an exact existing @pricingId in @company, use the existing .300.100 variable procedure for the complete approved @elements set, including applicable batch attributes/constants. Enter the approved @equation in Equation and run Validate equation. Record the actual validation response without inventing success wording. Save only after successful validation, reopen, and compare the equation and each expected variable field. This does not associate products, reprice orders or execute business tests.

#### Add equation variables to an attribute-based pricing formula in Dynamics 365 Supply Chain Management (40.20.050.325.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Prices and discounts > Attribute-based pricing details
- Menu item: &mi=Display:PDSCalculationTable
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Add a captured equation-element child row to an existing pricing formula. During discovery, ask which attributes and constants participate and how units and ranges are governed. Listen for missing attributes, inconsistent units, unbounded constants, and formulas without accountable owners.

Test cases:

- `40.20.050.325.300.100` Add a variable to an attribute-based pricing formula — Select supplied existing Attribute-based pricing ID and open Elements. Select Add variable. In captured equation-element row enter supplied Equation element/Equation element type and supplied Attribute or Constant where permitted by the selected type. Preserve unsupplied values; do not invent enum options, units or equations. Select Save. Stop if Add variable leaves the captured element-row contract.

#### Create and configure a price attribute group in Dynamics 365 Supply Chain Management (40.20.050.325.400)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Pricing management
- Products: Supply Chain Management
- Menu path: Pricing management > Setup > Price attribute groups > Price attribute groups
- Menu item: &mi=Display:GUPPricingAttributeGroup
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Create one bounded General setup hierarchy under the real attribute-based pricing owner; block Validation, Attributes, and Delete continuations. During discovery, ask how Description, Friendly name, and Help text should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Description, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `40.20.050.325.400.100` Create a price attribute group — Execute only the exact captured steps and stop at the stated evidence boundary.

#### Create and configure discount claim posting in Dynamics 365 Finance (40.20.050.325.610)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Pricing management
- Products: Supply Chain Management
- Menu path: Pricing management > Setup > Posting > Discount claim posting
- Menu item: GUPDiscountPostingProfile
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Use the captured Discount claim posting surface to create and configure discount claim posting in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `40.20.050.325.610.100` Create discount claim posting — Prerequisite: open the cached Discount claim posting page and perform one profile-supported objective: Create discount claim posting. Do not infer continuation beyond captured controls.
- `40.20.050.325.610.200` View discount claim posting — Prerequisite: open the cached Discount claim posting page and perform one profile-supported objective: View discount claim posting. Do not infer continuation beyond captured controls.
- `40.20.050.325.610.300` Delete discount claim posting — Prerequisite: open the cached Discount claim posting page and perform one profile-supported objective: Delete discount claim posting. Do not infer continuation beyond captured controls.

### Create unit group and add units to manage prices in Dynamics 365 Supply Chain Management (40.20.050.375)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Units > Units
- Menu item: UnitOfMeasure
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/set-up-oioubl-electronic-invoicing; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/manage-unit-measure; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-exchange-data

Unit groups allow for managing prices across different units of measure (e.g., each, box, case).

#### Create a unit group and add units for pricing (40.20.050.375.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Units > Units
- Menu item: UnitOfMeasure
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/set-up-oioubl-electronic-invoicing; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/manage-unit-measure; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-exchange-data

System process for create a unit group and add units for pricing, grounded in the UnitOfMeasure form.

Test cases:

- `40.20.050.375.100.100` Create a unit — Test case: create a unit.
- `40.20.050.375.100.200` Set up unit conversions — Test case: set up unit conversions.

### Define product pricing with price lists in Dynamics 365 Supply Chain Management (40.20.050.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

Product pricing can be established using price lists, allowing organizations to set standard prices for items and manage them centrally. This supports consistent pricing across sales and purchasing processes.

#### Define product pricing with price lists (40.20.050.400.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

System process for define product pricing with price lists, grounded in the PriceDiscAdmTable_Sales form.

Test cases:

- `40.20.050.400.100.100` Create and configure the record — Test case: create and configure the record.
- `40.20.050.400.100.200` Use Lines — Test case: use lines.
- `40.20.050.400.100.300` Use Post — Test case: use post.
- `40.20.050.400.100.400` Delete the record — Test case: delete the record.

### Establish quantity breaks for pricing in Dynamics 365 Supply Chain Management (40.20.050.425)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Quantity breaks provide discounts for larger purchases.

#### Establish quantity breaks for pricing (40.20.050.425.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

System process for establish quantity breaks for pricing, grounded in the PriceDiscAdmTable_Sales form.

Test cases:

- `40.20.050.425.100.100` Create and configure the record — Test case: create and configure the record.
- `40.20.050.425.100.200` Use Lines — Test case: use lines.
- `40.20.050.425.100.300` Use Post — Test case: use post.
- `40.20.050.425.100.400` Delete the record — Test case: delete the record.

### Use commodity pricing in Dynamics 365 Supply Chain Management (40.20.050.450)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

Commodity pricing enables dynamic price updates based on market rates for raw materials or goods, supporting industries where input costs fluctuate.

#### Use commodity pricing (40.20.050.450.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

System process for use commodity pricing, grounded in the PriceDiscAdmTable_Sales form.

Test cases:

- `40.20.050.450.100.100` Create and configure the record — Test case: create and configure the record.
- `40.20.050.450.100.200` Use Lines — Test case: use lines.
- `40.20.050.450.100.300` Use Post — Test case: use post.
- `40.20.050.450.100.400` Delete the record — Test case: delete the record.

#### Create and configure pricing component posting in Dynamics 365 Finance (40.20.050.450.610)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Pricing management
- Products: Supply Chain Management
- Menu path: Pricing management > Setup > Posting > Pricing component posting
- Menu item: GUPPriceComponentCodePostingProfile
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

Use the captured Pricing component posting surface to create and configure pricing component posting in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `40.20.050.450.610.100` Create pricing component posting — Prerequisite: open the cached Pricing component posting page and perform one profile-supported objective: Create pricing component posting. Do not infer continuation beyond captured controls.
- `40.20.050.450.610.200` View pricing component posting — Prerequisite: open the cached Pricing component posting page and perform one profile-supported objective: View pricing component posting. Do not infer continuation beyond captured controls.
- `40.20.050.450.610.300` Add — Prerequisite: open the cached Pricing component posting page and perform one profile-supported objective: Add. Do not infer continuation beyond captured controls.
- `40.20.050.450.610.400` Remove — Prerequisite: open the cached Pricing component posting page and perform one profile-supported objective: Remove. Do not infer continuation beyond captured controls.
- `40.20.050.450.610.500` Delete pricing component posting — Prerequisite: open the cached Pricing component posting page and perform one profile-supported objective: Delete pricing component posting. Do not infer continuation beyond captured controls.

#### Create and configure pricing management parameter in Dynamics 365 Finance (40.20.050.450.620)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Pricing management
- Products: Supply Chain Management
- Menu path: Pricing management > Setup > Pricing management parameters
- Menu item: GUPParameters
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

Use the captured Pricing management parameters surface to create and configure pricing management parameter in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `40.20.050.450.620.100` View pricing management parameter — Prerequisite: open the cached Pricing management parameters page and perform one profile-supported objective: View pricing management parameter. Do not infer continuation beyond captured controls.
- `40.20.050.450.620.200` Open in Microsoft Office — Prerequisite: open the cached Pricing management parameters page and perform one profile-supported objective: Open in Microsoft Office. Do not infer continuation beyond captured controls.

### Create multi-line discounts in Dynamics 365 Supply Chain Management (40.20.050.475)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Multi-line discounts apply when multiple items are purchased together.

#### Create multi-line discounts (40.20.050.475.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

System process for create multi-line discounts, grounded in the PriceDiscAdmTable_Sales form.

Test cases:

- `40.20.050.475.100.100` Create and configure the record — Test case: create and configure the record.
- `40.20.050.475.100.200` Use Lines — Test case: use lines.
- `40.20.050.475.100.300` Use Post — Test case: use post.
- `40.20.050.475.100.400` Delete the record — Test case: delete the record.

#### Create and configure item allocation key in Dynamics 365 Finance (40.20.050.475.610)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory and warehouse management> Setup> Forecast> Item allocation keys
- Menu item: ForecastItemAllocation
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Use the captured Item allocation keys surface to create and configure item allocation key in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `40.20.050.475.610.100` Create item allocation key — Prerequisite: open the cached Item allocation keys page and perform one profile-supported objective: Create item allocation key. Do not infer continuation beyond captured controls.
- `40.20.050.475.610.200` Assign items — Prerequisite: open the cached Item allocation keys page and perform one profile-supported objective: Assign items. Do not infer continuation beyond captured controls.
- `40.20.050.475.610.300` Wizard — Prerequisite: open the cached Item allocation keys page and perform one profile-supported objective: Wizard. Do not infer continuation beyond captured controls.
- `40.20.050.475.610.400` Supply schedule — Prerequisite: open the cached Item allocation keys page and perform one profile-supported objective: Supply schedule. Do not infer continuation beyond captured controls.
- `40.20.050.475.610.500` Demand forecast — Prerequisite: open the cached Item allocation keys page and perform one profile-supported objective: Demand forecast. Do not infer continuation beyond captured controls.

#### Create and configure customer price/discount group in Dynamics 365 Finance (40.20.050.475.620)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management>  Setup>  Price/discount>  Customer price/discount groups
- Menu item: PriceDiscGroup_Cust
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Use the captured Customer price/discount groups surface to create and configure customer price/discount group in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `40.20.050.475.620.100` Create customer price/discount group — Prerequisite: open the cached Customer price/discount groups page and perform one profile-supported objective: Create customer price/discount group. Do not infer continuation beyond captured controls.
- `40.20.050.475.620.200` View customer price/discount group — Prerequisite: open the cached Customer price/discount groups page and perform one profile-supported objective: View customer price/discount group. Do not infer continuation beyond captured controls.
- `40.20.050.475.620.300` View trade agreements (sales) — Prerequisite: open the cached Customer price/discount groups page and perform one profile-supported objective: View trade agreements (sales). Do not infer continuation beyond captured controls.
- `40.20.050.475.620.400` View sales prices — Prerequisite: open the cached Customer price/discount groups page and perform one profile-supported objective: View sales prices. Do not infer continuation beyond captured controls.
- `40.20.050.475.620.500` View trade agreements (purchase) — Prerequisite: open the cached Customer price/discount groups page and perform one profile-supported objective: View trade agreements (purchase). Do not infer continuation beyond captured controls.

#### Create and configure mix and match line group in Dynamics 365 Finance (40.20.050.475.630)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Pricing management
- Products: Supply Chain Management
- Menu path: Pricing management > During-sales pricing > Discounts > Mix and match line groups
- Menu item: GUPMixAndMatchLineGroups
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Use the captured Mix and match line groups surface to create and configure mix and match line group in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `40.20.050.475.630.100` Create mix and match line group — Prerequisite: open the cached Mix and match line groups page and perform one profile-supported objective: Create mix and match line group. Do not infer continuation beyond captured controls.
- `40.20.050.475.630.200` View mix and match line group — Prerequisite: open the cached Mix and match line groups page and perform one profile-supported objective: View mix and match line group. Do not infer continuation beyond captured controls.
- `40.20.050.475.630.300` Delete mix and match line group — Prerequisite: open the cached Mix and match line groups page and perform one profile-supported objective: Delete mix and match line group. Do not infer continuation beyond captured controls.

### Use purchase agreements for purchase pricing in Dynamics 365 Supply Chain Management (40.20.050.500)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Purchase agreements
- Menu item: PurchAgreementListPage
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates
- References: https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-commitments-public-sector; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-procurement-sourcing-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/accounts-payable-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/control-access-purchase-agreements-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/procurement/financial-tags-procurement; https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-agreements; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-purchase-agreement

Purchase agreements set negotiated prices and terms with vendors.

#### Use purchase agreements for purchase pricing (40.20.050.500.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Purchase agreements
- Menu item: PurchAgreementListPage
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates
- References: https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-commitments-public-sector; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-procurement-sourcing-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/accounts-payable-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/control-access-purchase-agreements-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/procurement/financial-tags-procurement; https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-agreements; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-purchase-agreement

System process for use purchase agreements for purchase pricing, grounded in the PurchAgreementListPage form.

Test cases:

- `40.20.050.500.100.100` Create and configure the record — Test case: create and configure the record.

### Use sales agreements for sales pricing in Dynamics 365 Supply Chain Management (40.20.050.525)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Sales agreements > Sales agreements
- Menu item: SalesAgreementListPage
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates
- References: https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/sales-agreements; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/enter-sales-agreements; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/fulfill-sales-agreements

Sales agreements define terms and prices for customer sales over time.

#### Use sales agreements for sales pricing (40.20.050.525.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Sales agreements > Sales agreements
- Menu item: SalesAgreementListPage
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates
- References: https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/sales-agreements; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/enter-sales-agreements; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/fulfill-sales-agreements

System process for use sales agreements for sales pricing, grounded in the SalesAgreementListPage form.

Test cases:

- `40.20.050.525.100.100` Create and configure the record — Test case: create and configure the record.
- `40.20.050.525.100.200` Use Confirmation — Test case: use confirmation.
- `40.20.050.525.100.300` Use Pro forma — Test case: use pro forma.

### Use smart rounding for sales prices in Dynamics 365 Supply Chain Management (40.20.050.550)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Smart rounding automatically adjusts prices to preferred increments

#### Use smart rounding for sales prices (40.20.050.550.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

System process for use smart rounding for sales prices, grounded in the PriceDiscAdmTable_Sales form.

Test cases:

- `40.20.050.550.100.100` Create and configure the record — Test case: create and configure the record.
- `40.20.050.550.100.200` Use Lines — Test case: use lines.
- `40.20.050.550.100.300` Use Post — Test case: use post.
- `40.20.050.550.100.400` Delete the record — Test case: delete the record.

#### Create and configure a smart rounding version in Dynamics 365 Supply Chain Management (40.20.050.550.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Pricing management
- Products: Supply Chain Management
- Menu path: Pricing management > Setup > Trade agreement prices > Smart rounding
- Menu item: &mi=Display:PriceDiscSmartRounding
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Create the smart rounding version header using only the captured New, Rounding version, Name, and Save controls. Rule maintenance, simulation, membership, population, removal, and deletion remain outside this bounded operation. During discovery, ask how Lower limit, Name, and Rounding version should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Lower limit, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `40.20.050.550.200.100` Create a smart rounding version — Use the captured header controls and stop after Save.

#### Maintain activate price/discount in Dynamics 365 Supply Chain Management (40.20.050.550.610)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Prices and discounts > Activate price/discount
- Menu item: PriceDiscActivation_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Activate price and discount controls determine which sales trade-agreement searches are enabled for combinations of items, customers, and price groups. Pricing administrators configure the page before trade agreements are relied on so the sales pricing engine searches only the approved relationship types. The setup is organized across price, line discount, multiline discount, and total discount areas, with activation choices for relationships such as a specific item and customer, an item and all customers, or an item and a price group. Enable only combinations supported by the pricing design, then test representative orders for expected prices and discounts and for combinations that should not match. Changes can affect many transactions, so coordinate them with trade-agreement maintenance and approval controls. Questions to ask include which customer-item relationships drive negotiated pricing, where group pricing applies, and who approves new search combinations. Listen for indicators such as valid agreements not found, unexpected discounts, duplicate agreement coverage, users overriding prices, or pricing behavior changing after activation settings are revised. Owner mapping requires review before publication.

Test cases:

- `40.20.050.550.610.100` Update activate price/discount — Update procedure for activate price/discount using the cached Activate price/discount form profile.

### Create trade agreements to manage prices in Dynamics 365 Supply Chain Management (40.20.050.575)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Trade agreements allow for flexible pricing and discount structures for customers, vendors, or items.

#### Create a trade agreement (price) journal (40.20.050.575.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

System process derived from the PriceDiscAdmTable_Sales form: create a trade agreement (price) journal.

Test cases:

- `40.20.050.575.100.100` Create a price journal — Test case: create a price journal.
- `40.20.050.575.100.200` Delete a price journal — Test case: delete a price journal.

#### Inspect Pricing management > Setup > Trade agreement prices > Trade agreement journal names (40.20.050.575.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Pricing management > Setup > Trade agreement prices > Trade agreement journal names
- Menu item: &mi=Display:GUPPriceDiscAdmName_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Read-only inspection of Pricing management > Setup > Trade agreement prices > Trade agreement journal names through &mi=Display:GUPPriceDiscAdmName_Sales. Exact accepted sales trade-agreement journal-name definition; never substitute purchase journal context. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `40.20.050.575.110.100` Read Pricing management > Setup > Trade agreement prices > Trade agreement journal names — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Open only `&mi=Display:GUPPriceDiscAdmName_Sales` in the explicit authorized company/context; do not substitute a sibling shared-form menu. - 2. Exact GUPPriceDiscAdmName_Sales opens PriceDiscAdmName/Trade agreement journal names. Grid PriceDiscAdmName_JournalName(Name), PriceDiscAdmName_Name(Description), PriceDiscAdmName_DefaultRelation(Relation), all marked filterable. Match caller's journal name/company and actual sales-menu context; empty grid is not a completed named read. - 3. Trade agreement journals button/PriceDiscAdmTable is a downstream journal operation, not a field setter or a definition proof. Relation column has no returned editor/enum in this empty-entry state. - 4. Compare only explicitly requested values on the same uniquely identified context. If no supported key/selected parent exists, report source visibility/entry limitation without selecting an arbitrary row or treating empty children as negative membership. - 5. Leave configuration unchanged. No New/set/lookup/filter/mark/Save/Validate/Activate/application/simulation/calculation/number request or downstream execution belongs to this source continuation.

#### Enter price and discount journal lines (40.20.050.575.200)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

System process derived from the PriceDiscAdmTable_Sales form: enter price and discount journal lines.

Test cases:

- `40.20.050.575.200.100` Add a price line — Test case: add a price line.

#### Post the trade agreement journal (40.20.050.575.300)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

System process derived from the PriceDiscAdmTable_Sales form: post the trade agreement journal.

Test cases:

- `40.20.050.575.300.100` Post the journal — Test case: post the journal.

### Create trade agreements for a specific customer or vendor in Dynamics 365 Supply Chain Management (40.20.050.600)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

This enables tailored pricing for individual customers or vendors.

#### Create trade agreements for a specific customer or vendor (40.20.050.600.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

System process for create trade agreements for a specific customer or vendor, grounded in the PriceDiscAdmTable_Sales form.

Test cases:

- `40.20.050.600.100.100` Create and configure the record — Test case: create and configure the record.
- `40.20.050.600.100.200` Use Lines — Test case: use lines.
- `40.20.050.600.100.300` Use Post — Test case: use post.
- `40.20.050.600.100.400` Delete the record — Test case: delete the record.

### Create trade agreements for a group of customers or vendors in Dynamics 365 Supply Chain Management (40.20.050.625)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Allows for group-based pricing.

#### Create trade agreements for a group of customers or vendors (40.20.050.625.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

System process for create trade agreements for a group of customers or vendors, grounded in the PriceDiscAdmTable_Sales form.

Test cases:

- `40.20.050.625.100.100` Create and configure the record — Test case: create and configure the record.
- `40.20.050.625.100.200` Use Lines — Test case: use lines.
- `40.20.050.625.100.300` Use Post — Test case: use post.
- `40.20.050.625.100.400` Delete the record — Test case: delete the record.

### Create trade agreements for a group of items in Dynamics 365 Supply Chain Management (40.20.050.650)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Enables pricing by item group.

#### Create trade agreements for a group of items (40.20.050.650.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

System process for create trade agreements for a group of items, grounded in the PriceDiscAdmTable_Sales form.

Test cases:

- `40.20.050.650.100.100` Create and configure the record — Test case: create and configure the record.
- `40.20.050.650.100.200` Use Lines — Test case: use lines.
- `40.20.050.650.100.300` Use Post — Test case: use post.
- `40.20.050.650.100.400` Delete the record — Test case: delete the record.

### Create trade agreements for a specific item in Dynamics 365 Supply Chain Management (40.20.050.675)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Allows for item-specific pricing.

#### Create trade agreements for a specific item (40.20.050.675.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

System process for create trade agreements for a specific item, grounded in the PriceDiscAdmTable_Sales form.

Test cases:

- `40.20.050.675.100.100` Create and configure the record — Test case: create and configure the record.
- `40.20.050.675.100.200` Use Lines — Test case: use lines.
- `40.20.050.675.100.300` Use Post — Test case: use post.
- `40.20.050.675.100.400` Delete the record — Test case: delete the record.

### Import trade agreements for multiple legal entities in the same action in Dynamics 365 Supply Chain Management from an Excel or CSV file using Avantiico's AMCS Solution (40.20.050.680)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- ISV solution: Avantiico AMCS (Avantiico)
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates
- References: https://marketplace.microsoft.com/en-us/product/saas/avantiico-5116296.multi-company-automation?tab=overview

Using a single Excel or CSV file import lines for trade agreement journals for many legal entities at the same time using Avantiico's AMCS Solution.  This file can have data for multiple legal entities and will result in local trade agreement journals being created.

### Use affiliations to create pricing and discounts in Dynamics 365 Commerce (40.20.050.700)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Customers > Affiliations
- Menu item: RetailAffiliations
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Affiliations support special pricing for defined groups

#### Use affiliations to create pricing and discounts (40.20.050.700.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Customers > Affiliations
- Menu item: RetailAffiliations
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

System process for use affiliations to create pricing and discounts, grounded in the RetailAffiliations form.

Test cases:

- `40.20.050.700.100.100` Create an affiliation — Test case: create an affiliation.
- `40.20.050.700.100.200` Attach the affiliation to retail price groups — Test case: attach the affiliation to retail price groups.

#### Inspect Retail and Commerce > Pricing and discounts > Price groups > Affiliation price groups (40.20.050.700.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Finance
- Menu path: Retail and Commerce > Pricing and discounts > Price groups > Affiliation price groups
- Menu item: &mi=Display:RetailPriceDiscGroupAffiliations
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Read-only inspection of Retail and Commerce > Pricing and discounts > Price groups > Affiliation price groups through &mi=Display:RetailPriceDiscGroupAffiliations. Exact affiliation price-group definition/children. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `40.20.050.700.110.100` Read Retail and Commerce > Pricing and discounts > Price groups > Affiliation price groups — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Open only `&mi=Display:RetailPriceDiscGroupAffiliations` in the explicit authorized company/context; do not substitute a sibling shared-form menu. - 2. RetailPriceDiscGroupAffiliations -> RetailPriceDiscGroup/Affiliation price groups. Parent Grid PriceDiscGroup_GroupId/_Name/_RetailPricingPriorityNumber filterable. First resolve exact caller price-group/company, then inspect children; empty parent's children not negative membership proof. - 3. TabPageAffiliations/GridAffiliations fields RetailAffiliationPriceGroup_RetailAffiliation(Name) and actual spelling RetailLoyaltyTier_TireId(Loyalty tier). TabPageDiscounts/GridDiscounts RetailDiscountPriceGroup_OfferId/RetailPeriodicDiscount_Name/_PeriodicDiscountType. All captured lists empty. - 4. Compare only explicitly requested values on the same uniquely identified context. If no supported key/selected parent exists, report source visibility/entry limitation without selecting an arbitrary row or treating empty children as negative membership. - 5. Leave configuration unchanged. No New/set/lookup/filter/mark/Save/Validate/Activate/application/simulation/calculation/number request or downstream execution belongs to this source continuation.

### Set product prices for a specific catalog in Dynamics 365 Commerce (40.20.050.710)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Pricing and discounts > Category price rules
- Menu item: RetailCategoryPriceRule
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates
- References: https://learn.microsoft.com/dynamics365/commerce/tasks/category-pricing-rules-trade-agreements

Catalog pricing allows for differentiated prices by catalog.

#### Set product prices for a specific catalog (40.20.050.710.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Pricing and discounts > Category price rules
- Menu item: RetailCategoryPriceRule
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates
- References: https://learn.microsoft.com/dynamics365/commerce/tasks/category-pricing-rules-trade-agreements

System process for set product prices for a specific catalog, grounded in the RetailCategoryPriceRule form.

Test cases:

- `40.20.050.710.100.100` Define catalog price rules — Test case: define catalog price rules.

#### Inspect Retail and Commerce > Pricing and discounts > Price groups > Catalog price groups (40.20.050.710.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Commerce
- Menu path: Retail and Commerce > Pricing and discounts > Price groups > Catalog price groups
- Menu item: &mi=Display:RetailPriceDiscGroupCatalogs
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Read-only inspection of Retail and Commerce > Pricing and discounts > Price groups > Catalog price groups through &mi=Display:RetailPriceDiscGroupCatalogs. Exact catalog price-group definition/children. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `40.20.050.710.110.100` Read Retail and Commerce > Pricing and discounts > Price groups > Catalog price groups — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Open only `&mi=Display:RetailPriceDiscGroupCatalogs` in the explicit authorized company/context; do not substitute a sibling shared-form menu. - 2. RetailPriceDiscGroupCatalogs -> RetailPriceDiscGroup/Catalog price groups. Parent Grid PriceDiscGroup_GroupId/_Name/_RetailPricingPriorityNumber. TabPageCatalogs/GridCatalogs has GridCatalogs_Catalog(Friendly name) AND GridCatalogs_PriceDiscGroup(Price group), not an invented CatalogId input. - 3. Separate TabPageDiscounts/GridDiscounts has RetailDiscountPriceGroup_OfferId/RetailPeriodicDiscount_Name/_PeriodicDiscountType. Resolve parent before interpreting child memberships; all lists empty/no caller record read. - 4. Compare only explicitly requested values on the same uniquely identified context. If no supported key/selected parent exists, report source visibility/entry limitation without selecting an arbitrary row or treating empty children as negative membership. - 5. Leave configuration unchanged. No New/set/lookup/filter/mark/Save/Validate/Activate/application/simulation/calculation/number request or downstream execution belongs to this source continuation.

### Set product prices for specific channels in Dynamics 365 Commerce (40.20.050.720)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Pricing and discounts > Category price rules
- Menu item: RetailCategoryPriceRule
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates
- References: https://learn.microsoft.com/dynamics365/commerce/tasks/category-pricing-rules-trade-agreements

Channel pricing supports different prices by sales channel (e.g., online, retai

#### Set product prices for specific channels (40.20.050.720.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Pricing and discounts > Category price rules
- Menu item: RetailCategoryPriceRule
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates
- References: https://learn.microsoft.com/dynamics365/commerce/tasks/category-pricing-rules-trade-agreements

System process for set product prices for specific channels, grounded in the RetailCategoryPriceRule form.

Test cases:

- `40.20.050.720.100.100` Define channel price rules — Test case: define channel price rules.

### Create rebate agreements in Dynamics 365 Supply Chain Management (40.20.050.750)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Rebate management > Rebate management deals
- Menu item: TAMRebateDealListPage
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Rebate agreements provide post-sale incentives.

#### Create a rebate management deal (40.20.050.750.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Rebate management > Rebate management deals
- Menu item: TAMRebateDealListPage
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

System process for create a rebate management deal, grounded in the TAMRebateDealListPage form.

Test cases:

- `40.20.050.750.100.100` Create a rebate deal — Test case: create a rebate deal.
- `40.20.050.750.100.200` Activate the rebate deal — Test case: activate the rebate deal.

### Define coupons in Dynamics 365 Commerce (40.20.050.760)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Pricing and discounts > Coupons
- Menu item: GUPCoupon
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Coupons offer promotional discounts.

#### Define coupons (40.20.050.760.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Pricing and discounts > Coupons
- Menu item: GUPCoupon
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

System process for define coupons, grounded in the GUPCoupon form.

Test cases:

- `40.20.050.760.100.100` Create a coupon linked to a discount — Test case: create a coupon linked to a discount.
- `40.20.050.760.100.200` Set coupon usage limits and validity — Test case: set coupon usage limits and validity.

#### Review coupon definitions in Dynamics 365 Commerce (40.20.050.760.200)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Pricing and discounts > Coupons
- Menu item: RetailCoupon
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Review an existing coupon's identity, description, status, validity and usage settings before planning a promotion. Keep coupon-code generation, discount assignment and redemption separate from definition inspection.

Test cases:

- `40.20.050.760.200.100` View an existing coupon definition — Review the settings of one identified existing coupon before planning its use in a promotion. Inspect status, validity and usage values without modifying the coupon or applying its discount.

### Define customer specific promotions in Dynamics 365 Supply Chain Management (40.20.050.770)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Supply Chain Management
- Menu path: Retail and Commerce > Pricing and discounts > Discounts
- Menu item: GUPDiscountOffer
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates
- References: https://learn.microsoft.com/dynamics365/commerce/define-channel-specific-discounts; https://learn.microsoft.com/dynamics365/commerce/price-adjustments-discounts; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-margin-discount-pricing-rules; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-margin-price-adjustments

Promotions provide targeted discounts.

#### Define customer-specific promotions (40.20.050.770.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Supply Chain Management
- Menu path: Retail and Commerce > Pricing and discounts > Discounts
- Menu item: GUPDiscountOffer
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates
- References: https://learn.microsoft.com/dynamics365/commerce/define-channel-specific-discounts; https://learn.microsoft.com/dynamics365/commerce/price-adjustments-discounts; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-margin-discount-pricing-rules; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-margin-price-adjustments

System process for define customer-specific promotions, grounded in the GUPDiscountOffer form.

Test cases:

- `40.20.050.770.100.100` Create a promotion for a customer price group — Test case: create a promotion for a customer price group.

#### Create and maintain bar code masks setup in Dynamics 365 Supply Chain Management (40.20.050.770.210)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Supply Chain Management
- Menu path: Retail and Commerce > Inventory management > Bar codes and labels > Bar code mask setup
- Menu item: RetailBarcodeMaskSetup
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Use the cached Bar code masks setup page to create, review, and maintain bar code masks setup setup for Supply Chain Management. Ask which business policy owns this setup, which values users must standardize, who can approve changes, and how downstream channels or transactions consume the configured value. Listen for duplicate manual lists, unclear ownership, inconsistent descriptions, missing tax or posting context, or values that are changed directly in production without review.

Test cases:

- `40.20.050.770.210.100` Create bar code masks setup — Prerequisite: open Bar code masks setup from the captured menu path and use one concrete objective: Create bar code masks setup. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.770.210.200` View bar code masks setup — Prerequisite: open Bar code masks setup from the captured menu path and use one concrete objective: View bar code masks setup. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.770.210.300` Update bar code masks setup — Prerequisite: open Bar code masks setup from the captured menu path and use one concrete objective: Update bar code masks setup. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.770.210.400` Add — Prerequisite: open Bar code masks setup from the captured menu path and use one concrete objective: Add. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.770.210.500` Delete bar code masks setup — Prerequisite: open Bar code masks setup from the captured menu path and use one concrete objective: Delete bar code masks setup. Stay within cached profile controls and stop at any uninspected dialog boundary.

#### Create and maintain bar code in Dynamics 365 Supply Chain Management (40.20.050.770.220)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Supply Chain Management
- Menu path: Retail and Commerce > Inventory management > Bar codes and labels > Bar code setup
- Menu item: RetailBarcodeSetup
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Use the cached Bar codes page to create, review, and maintain bar code setup for Supply Chain Management. Ask which business policy owns this setup, which values users must standardize, who can approve changes, and how downstream channels or transactions consume the configured value. Listen for duplicate manual lists, unclear ownership, inconsistent descriptions, missing tax or posting context, or values that are changed directly in production without review.

Test cases:

- `40.20.050.770.220.100` Create bar code — Prerequisite: open Bar codes from the captured menu path and use one concrete objective: Create bar code. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.770.220.200` View bar code — Prerequisite: open Bar codes from the captured menu path and use one concrete objective: View bar code. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.770.220.300` Update bar code — Prerequisite: open Bar codes from the captured menu path and use one concrete objective: Update bar code. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.770.220.400` Delete bar code — Prerequisite: open Bar codes from the captured menu path and use one concrete objective: Delete bar code. Stay within cached profile controls and stop at any uninspected dialog boundary.

#### Create and maintain tender discount in Dynamics 365 Supply Chain Management (40.20.050.770.230)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Supply Chain Management
- Menu path: Retail and Commerce > Pricing and discounts > Tender discounts
- Menu item: RetailTenderDiscount
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Use the cached Tender discounts page to create, review, and maintain tender discount setup for Supply Chain Management. Ask which business policy owns this setup, which values users must standardize, who can approve changes, and how downstream channels or transactions consume the configured value. Listen for duplicate manual lists, unclear ownership, inconsistent descriptions, missing tax or posting context, or values that are changed directly in production without review.

Test cases:

- `40.20.050.770.230.100` View tender discount — Prerequisite: open Tender discounts from the captured menu path and use one concrete objective: View tender discount. Stay within cached profile controls and stop at any uninspected dialog boundary.

#### Create and maintain warranty group in Dynamics 365 Supply Chain Management (40.20.050.770.240)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Supply Chain Management
- Menu path: Retail and Commerce > Products and categories > Warranty > Warranty groups
- Menu item: RetailWarrantyGroups
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Use the cached Warranty groups page to create, review, and maintain warranty group setup for Supply Chain Management. Ask which business policy owns this setup, which values users must standardize, who can approve changes, and how downstream channels or transactions consume the configured value. Listen for duplicate manual lists, unclear ownership, inconsistent descriptions, missing tax or posting context, or values that are changed directly in production without review.

Test cases:

- `40.20.050.770.240.100` Create warranty group — Prerequisite: open Warranty groups from the captured menu path and use one concrete objective: Create warranty group. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.770.240.200` View warranty group — Prerequisite: open Warranty groups from the captured menu path and use one concrete objective: View warranty group. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.770.240.300` Delete warranty group — Prerequisite: open Warranty groups from the captured menu path and use one concrete objective: Delete warranty group. Stay within cached profile controls and stop at any uninspected dialog boundary.

### Define item specific promotions in Dynamics 365 Supply Chain Management (40.20.050.780)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Supply Chain Management
- Menu path: Retail and Commerce > Pricing and discounts > Discounts
- Menu item: GUPDiscountOffer
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates
- References: https://learn.microsoft.com/dynamics365/commerce/define-channel-specific-discounts; https://learn.microsoft.com/dynamics365/commerce/price-adjustments-discounts; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-margin-discount-pricing-rules; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-margin-price-adjustments

Item promotions offer discounts on specific products.

#### Define item-specific promotions (40.20.050.780.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Supply Chain Management
- Menu path: Retail and Commerce > Pricing and discounts > Discounts
- Menu item: GUPDiscountOffer
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates
- References: https://learn.microsoft.com/dynamics365/commerce/define-channel-specific-discounts; https://learn.microsoft.com/dynamics365/commerce/price-adjustments-discounts; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-margin-discount-pricing-rules; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-margin-price-adjustments

System process for define item-specific promotions, grounded in the GUPDiscountOffer form.

Test cases:

- `40.20.050.780.100.100` Create a promotion for specific items — Test case: create a promotion for specific items.

#### Create and maintain item - bar code in Dynamics 365 Supply Chain Management (40.20.050.780.210)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Supply Chain Management
- Menu path: Retail and Commerce > Inventory management > Bar codes and labels > Bar codes
- Menu item: InventItemBarcode
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Use the cached Item - bar code page to create, review, and maintain item - bar code setup for Supply Chain Management. Ask which business policy owns this setup, which values users must standardize, who can approve changes, and how downstream channels or transactions consume the configured value. Listen for duplicate manual lists, unclear ownership, inconsistent descriptions, missing tax or posting context, or values that are changed directly in production without review.

Test cases:

- `40.20.050.780.210.100` Create item - bar code — Prerequisite: open Item - bar code from the captured menu path and use one concrete objective: Create item - bar code. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.780.210.200` View item - bar code — Prerequisite: open Item - bar code from the captured menu path and use one concrete objective: View item - bar code. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.780.210.300` Update item - bar code — Prerequisite: open Item - bar code from the captured menu path and use one concrete objective: Update item - bar code. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.780.210.400` Product section location — Prerequisite: open Item - bar code from the captured menu path and use one concrete objective: Product section location. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.780.210.500` Display dimensions — Prerequisite: open Item - bar code from the captured menu path and use one concrete objective: Display dimensions. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.780.210.600` Delete item - bar code — Prerequisite: open Item - bar code from the captured menu path and use one concrete objective: Delete item - bar code. Stay within cached profile controls and stop at any uninspected dialog boundary.

#### Create and maintain bar code mask character in Dynamics 365 Supply Chain Management (40.20.050.780.220)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Supply Chain Management
- Menu path: Retail and Commerce > Inventory management > Bar codes and labels > Mask characters
- Menu item: RetailBarcodeMaskCharacter
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Use the cached Bar code mask characters page to create, review, and maintain bar code mask character setup for Supply Chain Management. Ask which business policy owns this setup, which values users must standardize, who can approve changes, and how downstream channels or transactions consume the configured value. Listen for duplicate manual lists, unclear ownership, inconsistent descriptions, missing tax or posting context, or values that are changed directly in production without review.

Test cases:

- `40.20.050.780.220.100` Create bar code mask character — Prerequisite: open Bar code mask characters from the captured menu path and use one concrete objective: Create bar code mask character. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.780.220.200` View bar code mask character — Prerequisite: open Bar code mask characters from the captured menu path and use one concrete objective: View bar code mask character. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.780.220.300` Update bar code mask character — Prerequisite: open Bar code mask characters from the captured menu path and use one concrete objective: Update bar code mask character. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.780.220.400` Delete bar code mask character — Prerequisite: open Bar code mask characters from the captured menu path and use one concrete objective: Delete bar code mask character. Stay within cached profile controls and stop at any uninspected dialog boundary.

#### Create and maintain configure recommendation in Dynamics 365 Supply Chain Management (40.20.050.780.230)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Supply Chain Management
- Menu path: Retail and Commerce > Product recommendations > Configure recommendations
- Menu item: RetailRecoListsConfiguration
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Use the cached Configure recommendations page to create, review, and maintain configure recommendation setup for Supply Chain Management. Ask which business policy owns this setup, which values users must standardize, who can approve changes, and how downstream channels or transactions consume the configured value. Listen for duplicate manual lists, unclear ownership, inconsistent descriptions, missing tax or posting context, or values that are changed directly in production without review.

Test cases:

- `40.20.050.780.230.100` View configure recommendation — Prerequisite: open Configure recommendations from the captured menu path and use one concrete objective: View configure recommendation. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.780.230.200` Update configure recommendation — Prerequisite: open Configure recommendations from the captured menu path and use one concrete objective: Update configure recommendation. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.780.230.300` View product recommendations — Prerequisite: open Configure recommendations from the captured menu path and use one concrete objective: View product recommendations. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.780.230.400` Add line — Prerequisite: open Configure recommendations from the captured menu path and use one concrete objective: Add line. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.780.230.500` Remove — Prerequisite: open Configure recommendations from the captured menu path and use one concrete objective: Remove. Stay within cached profile controls and stop at any uninspected dialog boundary.

#### Create and maintain category image in Dynamics 365 Supply Chain Management (40.20.050.780.240)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Retail and Commerce
- Products: Supply Chain Management
- Menu path: Retail and Commerce > Products and categories > Category images
- Menu item: RetailCategoryImage
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Use the cached Category images page to create, review, and maintain category image setup for Supply Chain Management. Ask which business policy owns this setup, which values users must standardize, who can approve changes, and how downstream channels or transactions consume the configured value. Listen for duplicate manual lists, unclear ownership, inconsistent descriptions, missing tax or posting context, or values that are changed directly in production without review.

Test cases:

- `40.20.050.780.240.100` Create category gallery image — Explicit company and exact Category media scope; authorized media administrator. Caller supplies an existing exact Media ID for Read/Update/reference/view, or an approved unused integer ID and externally hosted URL for Create. Update requires at least one explicit replacement. Template inputs require separate approval for affected channels. No association, local upload, synchronization or publication is authorized.
- `40.20.050.780.240.200` View category image properties — Explicit company and exact Category media scope; authorized media administrator. Caller supplies an existing exact Media ID for Read/Update/reference/view, or an approved unused integer ID and externally hosted URL for Create. Update requires at least one explicit replacement. Template inputs require separate approval for affected channels. No association, local upload, synchronization or publication is authorized.
- `40.20.050.780.240.300` Update category image properties — Explicit company and exact Category media scope; authorized media administrator. Caller supplies an existing exact Media ID for Read/Update/reference/view, or an approved unused integer ID and externally hosted URL for Create. Update requires at least one explicit replacement. Template inputs require separate approval for affected channels. No association, local upload, synchronization or publication is authorized.
- `40.20.050.780.240.400` Define category media template — Explicit company and exact Category media scope; authorized media administrator. Caller supplies an existing exact Media ID for Read/Update/reference/view, or an approved unused integer ID and externally hosted URL for Create. Update requires at least one explicit replacement. Template inputs require separate approval for affected channels. No association, local upload, synchronization or publication is authorized.
- `40.20.050.780.240.500` View category image references — Explicit company and exact Category media scope; authorized media administrator. Caller supplies an existing exact Media ID for Read/Update/reference/view, or an approved unused integer ID and externally hosted URL for Create. Update requires at least one explicit replacement. Template inputs require separate approval for affected channels. No association, local upload, synchronization or publication is authorized.
- `40.20.050.780.240.600` View category image — Explicit company and exact Category media scope; authorized media administrator. Caller supplies an existing exact Media ID for Read/Update/reference/view, or an approved unused integer ID and externally hosted URL for Create. Update requires at least one explicit replacement. Template inputs require separate approval for affected channels. No association, local upload, synchronization or publication is authorized.

#### Create and maintain mass update worksheet in Dynamics 365 Supply Chain Management (40.20.050.780.250)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Supply Chain Management
- Menu path: Retail and Commerce > Products and categories > Mass update worksheet
- Menu item: RetailMassUpdateWorksheet
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Use the cached Mass update worksheet page to create, review, and maintain mass update worksheet setup for Supply Chain Management. Ask which business policy owns this setup, which values users must standardize, who can approve changes, and how downstream channels or transactions consume the configured value. Listen for duplicate manual lists, unclear ownership, inconsistent descriptions, missing tax or posting context, or values that are changed directly in production without review.

Test cases:

- `40.20.050.780.250.100` Create mass update worksheet — Prerequisite: open Mass update worksheet from the captured menu path and use one concrete objective: Create mass update worksheet. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.780.250.200` View mass update worksheet — Prerequisite: open Mass update worksheet from the captured menu path and use one concrete objective: View mass update worksheet. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.780.250.300` Update mass update worksheet — Prerequisite: open Mass update worksheet from the captured menu path and use one concrete objective: Update mass update worksheet. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.780.250.400` Delete mass update worksheet — Prerequisite: open Mass update worksheet from the captured menu path and use one concrete objective: Delete mass update worksheet. Stay within cached profile controls and stop at any uninspected dialog boundary.

#### Create and maintain product image in Dynamics 365 Supply Chain Management (40.20.050.780.260)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Supply Chain Management
- Menu path: Retail and Commerce > Products and categories > Product images
- Menu item: RetailProductImage
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Use the cached Product images page to create, review, and maintain product image setup for Supply Chain Management. Ask which business policy owns this setup, which values users must standardize, who can approve changes, and how downstream channels or transactions consume the configured value. Listen for duplicate manual lists, unclear ownership, inconsistent descriptions, missing tax or posting context, or values that are changed directly in production without review.

Test cases:

- `40.20.050.780.260.100` Create product gallery image — Explicit company and exact Product media scope; authorized media administrator. Caller supplies an existing exact Media ID for Read/Update/reference/view, or an approved unused integer ID and externally hosted URL for Create. Update requires at least one explicit replacement. Template inputs require separate approval for affected channels. No association, local upload, synchronization or publication is authorized.
- `40.20.050.780.260.200` View product image properties — Explicit company and exact Product media scope; authorized media administrator. Caller supplies an existing exact Media ID for Read/Update/reference/view, or an approved unused integer ID and externally hosted URL for Create. Update requires at least one explicit replacement. Template inputs require separate approval for affected channels. No association, local upload, synchronization or publication is authorized.
- `40.20.050.780.260.300` Update product image properties — Explicit company and exact Product media scope; authorized media administrator. Caller supplies an existing exact Media ID for Read/Update/reference/view, or an approved unused integer ID and externally hosted URL for Create. Update requires at least one explicit replacement. Template inputs require separate approval for affected channels. No association, local upload, synchronization or publication is authorized.
- `40.20.050.780.260.400` Define product media template — Explicit company and exact Product media scope; authorized media administrator. Caller supplies an existing exact Media ID for Read/Update/reference/view, or an approved unused integer ID and externally hosted URL for Create. Update requires at least one explicit replacement. Template inputs require separate approval for affected channels. No association, local upload, synchronization or publication is authorized.
- `40.20.050.780.260.500` View product image references — Explicit company and exact Product media scope; authorized media administrator. Caller supplies an existing exact Media ID for Read/Update/reference/view, or an approved unused integer ID and externally hosted URL for Create. Update requires at least one explicit replacement. Template inputs require separate approval for affected channels. No association, local upload, synchronization or publication is authorized.
- `40.20.050.780.260.600` View product image — Explicit company and exact Product media scope; authorized media administrator. Caller supplies an existing exact Media ID for Read/Update/reference/view, or an approved unused integer ID and externally hosted URL for Create. Update requires at least one explicit replacement. Template inputs require separate approval for affected channels. No association, local upload, synchronization or publication is authorized.

#### Create and maintain product variant in Dynamics 365 Supply Chain Management (40.20.050.780.270)

- Work item type: System process
- Type: Master data
- Status: 30 - Updated
- Module: Retail and Commerce
- Products: Supply Chain Management
- Menu path: Retail and Commerce > Products and categories > Product variants
- Menu item: EcoResProductVariantsAction
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Use the cached Product variants page to create, review, and maintain product variant setup for Supply Chain Management. Ask which business policy owns this setup, which values users must standardize, who can approve changes, and how downstream channels or transactions consume the configured value. Listen for duplicate manual lists, unclear ownership, inconsistent descriptions, missing tax or posting context, or values that are changed directly in production without review.

Test cases:

- `40.20.050.780.270.100` View product variant — Prerequisite: open Product variants from the captured menu path and use one concrete objective: View product variant. Stay within cached profile controls and stop at any uninspected dialog boundary.  Inputs: explicit product master/variant numbers and expectedValues. { "sessionId": "33691584-270a-4280-956d-0ba30ed9d8b6", "tool": "CXGFOMCP-form_open_menu_item", "exactRequestedMenuResult": "No menu item found matching 'EcoResProductVariants' by name or label.", "lookup": { "tool": "CXGFOMCP-form_find_menu_item", "term": "Product variants", "acceptedMenu": "EcoResProductVariantsAction", "type": "Display" }, "actualGrid": "GridVariants", "filterableColumns": [ "EcoResDistinctProductVariant_ProductMasterGridVariants", "EcoResDistinctProductVariant_DisplayProductNumberGridVariants", "EcoResProductTranslation_NameGridVariants", "DistinctProductVariant_SearchNameGridVariants", "SetupConfig_Configuration", "SetupSize_Size", "SetupColor_Color", "Setup_Style", "Setup_ProductVersion", "EcoResDistinctProductVariant_RetaiTotalWeight" ], "rowCountObserved": 0, "hasNextPageObserved": false, "recordMutationPerformed": false, "extraction": "Exact selected properties of the native read-only response, not a public entity-to-UI alias or complete raw response." }  Read recovery does not establish a Create/variant-generation/release UI contract, engineering workflow or writable dimension controls. ProductVariants typed metadata remains independent evidence, not an enabled transport.
- `40.20.050.780.270.200` Update product variant — Prerequisite: open Product variants from the captured menu path and use one concrete objective: Update product variant. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.780.270.300` Translations — Prerequisite: open Product variants from the captured menu path and use one concrete objective: Translations. Stay within cached profile controls and stop at any uninspected dialog boundary.

#### Create and maintain product by category in Dynamics 365 Supply Chain Management (40.20.050.780.280)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Supply Chain Management
- Menu path: Retail and Commerce > Products and categories > Products by category
- Menu item: RetailproductsbyCategory
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Use the cached Products by category page to create, review, and maintain product by category setup for Supply Chain Management. Ask which business policy owns this setup, which values users must standardize, who can approve changes, and how downstream channels or transactions consume the configured value. Listen for duplicate manual lists, unclear ownership, inconsistent descriptions, missing tax or posting context, or values that are changed directly in production without review.

Test cases:

- `40.20.050.780.280.100` Create product by category — Prerequisite: open Products by category from the captured menu path and use one concrete objective: Create product by category. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.780.280.200` View product by category — Prerequisite: open Products by category from the captured menu path and use one concrete objective: View product by category. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.780.280.300` Update product by category — Prerequisite: open Products by category from the captured menu path and use one concrete objective: Update product by category. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.780.280.400` Change product number — Prerequisite: open Products by category from the captured menu path and use one concrete objective: Change product number. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.780.280.500` Add products — Prerequisite: open Products by category from the captured menu path and use one concrete objective: Add products. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.780.280.600` Remove products — Prerequisite: open Products by category from the captured menu path and use one concrete objective: Remove products. Stay within cached profile controls and stop at any uninspected dialog boundary.

#### Create and maintain supplemental product category in Dynamics 365 Supply Chain Management (40.20.050.780.290)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Supply Chain Management
- Menu path: Retail and Commerce > Products and categories > Supplemental product categories
- Menu item: RetailCategorySpecialManagement
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Use the cached Supplemental product categories page to create, review, and maintain supplemental product category setup for Supply Chain Management. Ask which business policy owns this setup, which values users must standardize, who can approve changes, and how downstream channels or transactions consume the configured value. Listen for duplicate manual lists, unclear ownership, inconsistent descriptions, missing tax or posting context, or values that are changed directly in production without review.

Test cases:

- `40.20.050.780.290.100` Create supplemental product category — Prerequisite: open Supplemental product categories from the captured menu path and use one concrete objective: Create supplemental product category. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.780.290.200` View supplemental product category — Prerequisite: open Supplemental product categories from the captured menu path and use one concrete objective: View supplemental product category. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.780.290.300` Translations — Prerequisite: open Supplemental product categories from the captured menu path and use one concrete objective: Translations. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.780.290.400` Delete supplemental product category — Prerequisite: open Supplemental product categories from the captured menu path and use one concrete objective: Delete supplemental product category. Stay within cached profile controls and stop at any uninspected dialog boundary.

### Define logic for applying multiple promotions in Dynamics 365 Supply Chain Management (40.20.050.790)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Supply Chain Management
- Menu path: Retail and Commerce > Pricing and discounts > Discounts
- Menu item: GUPDiscountOffer
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates
- References: https://learn.microsoft.com/dynamics365/commerce/define-channel-specific-discounts; https://learn.microsoft.com/dynamics365/commerce/price-adjustments-discounts; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-margin-discount-pricing-rules; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-margin-price-adjustments

This manages how overlapping promotions are applied.

#### Define concurrency logic for multiple promotions (40.20.050.790.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Supply Chain Management
- Menu path: Retail and Commerce > Pricing and discounts > Discounts
- Menu item: GUPDiscountOffer
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates
- References: https://learn.microsoft.com/dynamics365/commerce/define-channel-specific-discounts; https://learn.microsoft.com/dynamics365/commerce/price-adjustments-discounts; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-margin-discount-pricing-rules; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-margin-price-adjustments

System process for define concurrency logic for multiple promotions, grounded in the GUPDiscountOffer form.

Test cases:

- `40.20.050.790.100.100` Set discount concurrency and priority — Test case: set discount concurrency and priority.
- `40.20.050.790.100.200` Maintain the discount exclusion list — Test case: maintain the discount exclusion list.

#### Create and maintain catalog image in Dynamics 365 Supply Chain Management (40.20.050.790.210)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Supply Chain Management
- Menu path: Retail and Commerce > Catalogs and assortments > Catalog images
- Menu item: CatalogImages
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Use the cached Catalog images page to create, review, and maintain catalog image setup for Supply Chain Management. Ask which business policy owns this setup, which values users must standardize, who can approve changes, and how downstream channels or transactions consume the configured value. Listen for duplicate manual lists, unclear ownership, inconsistent descriptions, missing tax or posting context, or values that are changed directly in production without review.

Test cases:

- `40.20.050.790.210.100` Create catalog image — Prerequisite: open Catalog images from the captured menu path and use one concrete objective: Create catalog image. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.790.210.200` View catalog image — Prerequisite: open Catalog images from the captured menu path and use one concrete objective: View catalog image. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.790.210.300` Update catalog image — Prerequisite: open Catalog images from the captured menu path and use one concrete objective: Update catalog image. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.790.210.400` Define media template — Prerequisite: open Catalog images from the captured menu path and use one concrete objective: Define media template. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.790.210.500` View references — Prerequisite: open Catalog images from the captured menu path and use one concrete objective: View references. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.790.210.600` View — Prerequisite: open Catalog images from the captured menu path and use one concrete objective: View. Stay within cached profile controls and stop at any uninspected dialog boundary.

#### Create and maintain product label report in Dynamics 365 Supply Chain Management (40.20.050.790.220)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Supply Chain Management
- Menu path: Retail and Commerce > Inventory management > Bar codes and labels > Product label reports
- Menu item: RetailInventItemLabelReportSetup_Item
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Use the cached Product label reports page to create, review, and maintain product label report setup for Supply Chain Management. Ask which business policy owns this setup, which values users must standardize, who can approve changes, and how downstream channels or transactions consume the configured value. Listen for duplicate manual lists, unclear ownership, inconsistent descriptions, missing tax or posting context, or values that are changed directly in production without review.

Test cases:

- `40.20.050.790.220.100` Create product label report — Prerequisite: open Product label reports from the captured menu path and use one concrete objective: Create product label report. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.790.220.200` View product label report — Prerequisite: open Product label reports from the captured menu path and use one concrete objective: View product label report. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.790.220.300` Update product label report — Prerequisite: open Product label reports from the captured menu path and use one concrete objective: Update product label report. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.790.220.400` Delete product label report — Prerequisite: open Product label reports from the captured menu path and use one concrete objective: Delete product label report. Stay within cached profile controls and stop at any uninspected dialog boundary.

#### Create and maintain shelf label report in Dynamics 365 Supply Chain Management (40.20.050.790.230)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Supply Chain Management
- Menu path: Retail and Commerce > Inventory management > Bar codes and labels > Shelf label reports
- Menu item: RetailInventItemLabelReportSetup_Shelf
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Use the cached Shelf label reports page to create, review, and maintain shelf label report setup for Supply Chain Management. Ask which business policy owns this setup, which values users must standardize, who can approve changes, and how downstream channels or transactions consume the configured value. Listen for duplicate manual lists, unclear ownership, inconsistent descriptions, missing tax or posting context, or values that are changed directly in production without review.

Test cases:

- `40.20.050.790.230.100` Create shelf label report mapping — Explicit company and approved report name; appropriate mapping-maintenance access. Create uses an unused mapping; Update requires an explicit unused replacement; Delete is restricted to the approved unused mapping. Report execution and report-designer changes are outside this case.
- `40.20.050.790.230.200` View shelf label report mapping — Prerequisite: open Shelf label reports from the captured menu path and use one concrete objective: View shelf label report. Stay within cached profile controls and stop at any uninspected dialog boundary.  Static-declared inspection only; runtime visibility, extensions, dynamic controls and gates are not certified. No mutation, secret retrieval or represented business operation.  Inputs: [ { "name": "existingRecordIdentity", "requirement": "Use type + ReportName; this menu supplies RetailLabelTypeBase::ShelfLabel.", "source": "explicit operator request or independently retained existing-record identity; no fabricated default" } ]  Source restrictions: [ "Source recovery remains in progress; absence from retained archives is not a terminal unsupported decision.", "Evidence and proposed inspection steps confer no permission to query, open, execute, publish or mutate a business system.", "No Save/Create/Update/Delete operation is inferred from edit flags, datasource permissions or New/Delete buttons.", "Static declared controls and types are not proof of current runtime visibility, availability, native permissions or persistence.", "No source execution/publication status, catalog lifecycle or current Skill metadata is changed by this handoff.", "Static declarations only; not live UI, current server metadata or execution authority.", "Omitted properties remain unknown; SDK defaults and runtime changes are not inferred.", "Extension declarations/modifications are retained, not composed into effective runtime metadata.", "Table and EDT inheritance is retained, not flattened into required/manual-entry fields.", "Methods are hashed, not interpreted; dynamic controls, feature/security/company gates remain unverified.", "Auto-generated field-group controls, parts and entity/Office registration need separate closure review.", "UI fields, commands, affordances, manual notes and prior capture evidence are not replaced.", "Original method Source bodies were reduced to hashes by aot_pilot.py; action implementation and dialog continuations are not retained.", "Proposed READ operations below are static-grounded authoring candidates, not executed or runtime-certified operations." ]  Prohibited actions: []
- `40.20.050.790.230.300` Update shelf label report mapping — Explicit company and approved report name; appropriate mapping-maintenance access. Create uses an unused mapping; Update requires an explicit unused replacement; Delete is restricted to the approved unused mapping. Report execution and report-designer changes are outside this case.
- `40.20.050.790.230.400` Delete shelf label report mapping — Explicit company and approved report name; appropriate mapping-maintenance access. Create uses an unused mapping; Update requires an explicit unused replacement; Delete is restricted to the approved unused mapping. Report execution and report-designer changes are outside this case.

### Define mix and match promotions in Dynamics 365 Commerce (40.20.050.800)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Pricing and discounts > Mix and match discounts
- Menu item: GUPDiscountMixAndMatch
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates
- References: https://learn.microsoft.com/dynamics365/commerce/define-channel-specific-discounts; https://learn.microsoft.com/dynamics365/commerce/price-adjustments-discounts; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-margin-discount-pricing-rules; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-margin-price-adjustments

Mix and match allows for bundled discounts.

#### Define mix and match promotions (40.20.050.800.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Pricing and discounts > Mix and match discounts
- Menu item: GUPDiscountMixAndMatch
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates
- References: https://learn.microsoft.com/dynamics365/commerce/define-channel-specific-discounts; https://learn.microsoft.com/dynamics365/commerce/price-adjustments-discounts; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-margin-discount-pricing-rules; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-margin-price-adjustments

System process for define mix and match promotions, grounded in the GUPDiscountMixAndMatch form.

Test cases:

- `40.20.050.800.100.100` Create a mix and match discount — Test case: create a mix and match discount.

#### Inspect Retail and Commerce > Pricing and discounts > Mix and match discounts > Mix and match discounts (40.20.050.800.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Commerce
- Menu path: Retail and Commerce > Pricing and discounts > Mix and match discounts > Mix and match discounts
- Menu item: &mi=Display:RetailDiscountMixAndMatch
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Read-only inspection of Retail and Commerce > Pricing and discounts > Mix and match discounts > Mix and match discounts through &mi=Display:RetailDiscountMixAndMatch. Exact mix-and-match discount definition, not quantity/threshold/shipping aliases. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `40.20.050.800.110.100` Read Retail and Commerce > Pricing and discounts > Mix and match discounts > Mix and match discounts — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Open only `&mi=Display:RetailDiscountMixAndMatch` in the explicit authorized company/context; do not substitute a sibling shared-form menu. - 2. Exact RetailDiscountMixAndMatch -> RetailPeriodicDiscount/Mix and match discounts. Grid RetailPeriodicDiscount_OfferId/_Name/_PeriodicDiscountType all filterable. Required read identity is caller OfferId+company+accepted mix-and-match context; no actual numeric DiscountType enum returned. - 3. General has Link-only Currency_CurrencyCode/PeriodicDiscount_OfferLedgerDimension, checkbox OverridePriorityCheckBox and Integer EffectivePriorityNumber. Observed false/0 are not required policy, discount rate or evidence a discount exists. - 4. Details HeaderDetailsTabPage and Price/discount DiscountOfferTabPage actually opened; BOTH remain childless in empty-parent state. Do NOT manufacture benefit/amount/count/discount account/header inputs or claim those tabs contain validated controls. NewAllDiscountsButton child MixAndMatchDiscount is only observed and NOT invoked. - 5. Compare only explicitly requested values on the same uniquely identified context. If no supported key/selected parent exists, report source visibility/entry limitation without selecting an arbitrary row or treating empty children as negative membership. - 6. Leave configuration unchanged. No New/set/lookup/filter/mark/Save/Validate/Activate/application/simulation/calculation/number request or downstream execution belongs to this source continuation.

#### Review mix-and-match line groups in Dynamics 365 Commerce (40.20.050.800.200)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Pricing and discounts > Mix and match discounts > Mix and match line groups
- Menu item: RetailMixAndMatchLineGroups
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Review the line-group requirement and color for an identified mix-and-match discount. Match the discount and line group together so the requirement is interpreted in the correct promotion context.

Test cases:

- `40.20.050.800.200.100` View a mix-and-match discount line group — Review the product-count requirement and color of one line group in its identified discount. Keep the group identity qualified by the parent discount and legal entity.

### Create discounts in Dynamics 365 Commerce (40.20.050.810)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Pricing and discounts > Discounts
- Menu item: GUPDiscountOffer
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates
- References: https://learn.microsoft.com/dynamics365/commerce/define-channel-specific-discounts; https://learn.microsoft.com/dynamics365/commerce/price-adjustments-discounts; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-margin-discount-pricing-rules; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-margin-price-adjustments

Mix and match allows for bundled discounts.

#### Create a retail discount (40.20.050.810.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Pricing and discounts > Discounts
- Menu item: GUPDiscountOffer
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates
- References: https://learn.microsoft.com/dynamics365/commerce/define-channel-specific-discounts; https://learn.microsoft.com/dynamics365/commerce/price-adjustments-discounts; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-margin-discount-pricing-rules; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-margin-price-adjustments

System process for create a retail discount, grounded in the GUPDiscountOffer form.

Test cases:

- `40.20.050.810.100.100` Create the discount — Test case: create the discount.
- `40.20.050.810.100.200` Assign the discount to retail price groups — Test case: assign the discount to retail price groups.
- `40.20.050.810.100.300` Validate the discount — Test case: validate the discount.

#### Inspect Retail and Commerce > Pricing and discounts > Price adjustments (40.20.050.810.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Commerce
- Menu path: Retail and Commerce > Pricing and discounts > Price adjustments
- Menu item: &mi=Display:RetailDiscountPromotion
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Read-only inspection of Retail and Commerce > Pricing and discounts > Price adjustments through &mi=Display:RetailDiscountPromotion. Exact promotion-discount definition only. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `40.20.050.810.110.100` Read Retail and Commerce > Pricing and discounts > Price adjustments — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Open only `&mi=Display:RetailDiscountPromotion` in the explicit authorized company/context; do not substitute a sibling shared-form menu. - 2. Exact RetailDiscountPromotion -> RetailPeriodicDiscount/Price adjustments. Grid RetailPeriodicDiscount_OfferId/_Name/_PeriodicDiscountType filterable; keep Price-adjustment menu context distinct from other underlying-form discounts. - 3. General Link-only Currency_CurrencyCode/PeriodicDiscount_OfferLedgerDimension; OverridePriorityCheckBox and EffectivePriorityNumber fields. Child NewAllDiscountsButton/PriceAdjustments observed only. Empty list/HasNextPage=false; no actual benefit editor or type enum exposed. - 4. Compare only explicitly requested values on the same uniquely identified context. If no supported key/selected parent exists, report source visibility/entry limitation without selecting an arbitrary row or treating empty children as negative membership. - 5. Leave configuration unchanged. No New/set/lookup/filter/mark/Save/Validate/Activate/application/simulation/calculation/number request or downstream execution belongs to this source continuation.

#### Inspect GUPDiscountsAll configuration (40.20.050.810.120)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Menu item: GUPDiscountsAll
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Actual all-discounts header inspection; no activation, validation or price calculation. Static-declared inspection only; runtime visibility, extensions, dynamic controls and gates are not certified. No mutation, secret retrieval or represented business operation.

Test cases:

- `40.20.050.810.120.100` Inspect discount identity, state, currency and validity — Static-declared inspection only; runtime visibility, extensions, dynamic controls and gates are not certified. No mutation, secret retrieval or represented business operation.  Inputs: [ { "name": "existingRecordIdentity", "requirement": "Use OfferId replacement key and preserve the menu RetailAllDiscountsQuery scope.", "source": "explicit operator request or independently retained existing-record identity; no fabricated default" } ]  Source restrictions: [ "Source recovery remains in progress; absence from retained archives is not a terminal unsupported decision.", "Evidence and proposed inspection steps confer no permission to query, open, execute, publish or mutate a business system.", "No Save/Create/Update/Delete operation is inferred from edit flags, datasource permissions or New/Delete buttons.", "Static declared controls and types are not proof of current runtime visibility, availability, native permissions or persistence.", "No source execution/publication status, catalog lifecycle or current Skill metadata is changed by this handoff.", "Static declarations only; not live UI, current server metadata or execution authority.", "Omitted properties remain unknown; SDK defaults and runtime changes are not inferred.", "Extension declarations/modifications are retained, not composed into effective runtime metadata.", "Table and EDT inheritance is retained, not flattened into required/manual-entry fields.", "Methods are hashed, not interpreted; dynamic controls, feature/security/company gates remain unverified.", "Auto-generated field-group controls, parts and entity/Office registration need separate closure review.", "UI fields, commands, affordances, manual notes and prior capture evidence are not replaced.", "Original method Source bodies were reduced to hashes by aot_pilot.py; action implementation and dialog continuations are not retained.", "Proposed READ operations below are static-grounded authoring candidates, not executed or runtime-certified operations." ]  Prohibited actions: ["NewAllDiscountsButton", "DiscountOffer", "MixAndMatchDiscount", "QuatityDiscount", "ThresholdDiscount", "PriceAdjustments", "ShippingThresholdDiscounts", "MarginComponentPriceAdjustments", "GUPDiscountOffer", "GUPDiscountMixAndMatch", "GUPQuatityDiscount", "GUPThresholdDiscount", "GUPFreeItemDiscount", "RetailPeriodicDiscountCopyList", "RetailPeriodicDiscountTranslation", "SwitchToLegacyViewButton", "SwitchToPropertyBasedViewButton", "RetailDiscountPriceGroupMenuItemButton", "RetailMultibuyDiscountLine", "RetailMixAndMatchLineGroupsMenuButton", "ViewSharedProductsButton", "ResetValidation", "ValidationLog", "GUPPeriodicDiscountCopy", "EditHeaderPricingAttrGrp", "EditHeaderPricingAttrGrpV2", "GUPDiscountPriceComponentGroupExclusionList", "FundList", "MultibuyTiersAddButton", "MultibuyTiersRemoveButton", "GUPTiersAddButton", "GUPTiersRemoveButton", "RetailPeriodicDiscount_GUPFreeItemDiscount_Repeatable", "FreeItemTiersAddButton", "FreeItemTiersRemoveButton", "DiscountType", "TiersAddButton", "TiersRemoveButton", "RBODiscountOfferTable_DateValidationType", "AddButton", "AddProducts", "EditLinePricingAttrGrp", "EditLinePricingAttrGrpV2", "RetailPeriodicDiscountLinePricingRulePreviewAll", "RetailPeriodicDiscountLinePricingRulePreviewAllV2", "RemoveButton", "GUPPeriodicDiscountLineCopy", "InventDimParmFixedAction", "Attachements", "ExplodeItem", "FreeItemLinesAddButton", "FreeItemLinesRemoveButton", "AddButtonThresholdApplying", "AddProductsThresholdApplying", "EditLinePricingAttrGrpThresholdApplying", "EditLinePricingAttrGrpThresholdApplyingV2", "RetailPeriodicDiscountLinePricingRulePreviewAllThresholdApplying", "RetailPeriodicDiscountLinePricingRulePreviewAllThresholdApplyingV2", "RemoveButtonThresholdApplying", "AttachementsThresholdApplying", "ExplodeItemThresholdApplying", "ClaimAddButton", "ClaimDeleteButton", "NonClaimAddButton", "NonClaimDeleteButton", "AdditionalClaimAddButton", "AdditionalClaimDeleteButton", "ClaimAddButtonFreeItem", "ClaimDeleteButtonFreeItem", "NonClaimAddButtonFreeItem", "NonClaimDeleteButtonFreeItem", "AdditionalClaimAddButtonFreeItem", "AdditionalClaimDeleteButtonFreeItem"]
- `40.20.050.810.120.110` Inspect header pricing attributes and pricing sequence — Static-declared inspection only; runtime visibility, extensions, dynamic controls and gates are not certified. No mutation, secret retrieval or represented business operation.  Inputs: [ { "name": "existingRecordIdentity", "requirement": "Use OfferId replacement key and preserve the menu RetailAllDiscountsQuery scope.", "source": "explicit operator request or independently retained existing-record identity; no fabricated default" } ]  Source restrictions: [ "Source recovery remains in progress; absence from retained archives is not a terminal unsupported decision.", "Evidence and proposed inspection steps confer no permission to query, open, execute, publish or mutate a business system.", "No Save/Create/Update/Delete operation is inferred from edit flags, datasource permissions or New/Delete buttons.", "Static declared controls and types are not proof of current runtime visibility, availability, native permissions or persistence.", "No source execution/publication status, catalog lifecycle or current Skill metadata is changed by this handoff.", "Static declarations only; not live UI, current server metadata or execution authority.", "Omitted properties remain unknown; SDK defaults and runtime changes are not inferred.", "Extension declarations/modifications are retained, not composed into effective runtime metadata.", "Table and EDT inheritance is retained, not flattened into required/manual-entry fields.", "Methods are hashed, not interpreted; dynamic controls, feature/security/company gates remain unverified.", "Auto-generated field-group controls, parts and entity/Office registration need separate closure review.", "UI fields, commands, affordances, manual notes and prior capture evidence are not replaced.", "Original method Source bodies were reduced to hashes by aot_pilot.py; action implementation and dialog continuations are not retained.", "Proposed READ operations below are static-grounded authoring candidates, not executed or runtime-certified operations." ]  Prohibited actions: ["NewAllDiscountsButton", "DiscountOffer", "MixAndMatchDiscount", "QuatityDiscount", "ThresholdDiscount", "PriceAdjustments", "ShippingThresholdDiscounts", "MarginComponentPriceAdjustments", "GUPDiscountOffer", "GUPDiscountMixAndMatch", "GUPQuatityDiscount", "GUPThresholdDiscount", "GUPFreeItemDiscount", "RetailPeriodicDiscountCopyList", "RetailPeriodicDiscountTranslation", "SwitchToLegacyViewButton", "SwitchToPropertyBasedViewButton", "RetailDiscountPriceGroupMenuItemButton", "RetailMultibuyDiscountLine", "RetailMixAndMatchLineGroupsMenuButton", "ViewSharedProductsButton", "ResetValidation", "ValidationLog", "GUPPeriodicDiscountCopy", "EditHeaderPricingAttrGrp", "EditHeaderPricingAttrGrpV2", "GUPDiscountPriceComponentGroupExclusionList", "FundList", "MultibuyTiersAddButton", "MultibuyTiersRemoveButton", "GUPTiersAddButton", "GUPTiersRemoveButton", "RetailPeriodicDiscount_GUPFreeItemDiscount_Repeatable", "FreeItemTiersAddButton", "FreeItemTiersRemoveButton", "DiscountType", "TiersAddButton", "TiersRemoveButton", "RBODiscountOfferTable_DateValidationType", "AddButton", "AddProducts", "EditLinePricingAttrGrp", "EditLinePricingAttrGrpV2", "RetailPeriodicDiscountLinePricingRulePreviewAll", "RetailPeriodicDiscountLinePricingRulePreviewAllV2", "RemoveButton", "GUPPeriodicDiscountLineCopy", "InventDimParmFixedAction", "Attachements", "ExplodeItem", "FreeItemLinesAddButton", "FreeItemLinesRemoveButton", "AddButtonThresholdApplying", "AddProductsThresholdApplying", "EditLinePricingAttrGrpThresholdApplying", "EditLinePricingAttrGrpThresholdApplyingV2", "RetailPeriodicDiscountLinePricingRulePreviewAllThresholdApplying", "RetailPeriodicDiscountLinePricingRulePreviewAllThresholdApplyingV2", "RemoveButtonThresholdApplying", "AttachementsThresholdApplying", "ExplodeItemThresholdApplying", "ClaimAddButton", "ClaimDeleteButton", "NonClaimAddButton", "NonClaimDeleteButton", "AdditionalClaimAddButton", "AdditionalClaimDeleteButton", "ClaimAddButtonFreeItem", "ClaimDeleteButtonFreeItem", "NonClaimAddButtonFreeItem", "NonClaimDeleteButtonFreeItem", "AdditionalClaimAddButtonFreeItem", "AdditionalClaimDeleteButtonFreeItem"]

#### Inspect GUPFreeItemDiscount configuration (40.20.050.810.130)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Menu item: GUPFreeItemDiscount
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Distinct free-item discount intent, thresholds and quantities; never alias mix-and-match or shipping discounts. Static-declared inspection only; runtime visibility, extensions, dynamic controls and gates are not certified. No mutation, secret retrieval or represented business operation.

Test cases:

- `40.20.050.810.130.100` Inspect free-item discount identity and eligibility settings — Static-declared inspection only; runtime visibility, extensions, dynamic controls and gates are not certified. No mutation, secret retrieval or represented business operation.  Inputs: [ { "name": "existingRecordIdentity", "requirement": "Use OfferId and FreeItem menu subtype; tier identity requires FreeItemId + QtyOrAmountThreshold.", "source": "explicit operator request or independently retained existing-record identity; no fabricated default" } ]  Source restrictions: [ "Source recovery remains in progress; absence from retained archives is not a terminal unsupported decision.", "Evidence and proposed inspection steps confer no permission to query, open, execute, publish or mutate a business system.", "No Save/Create/Update/Delete operation is inferred from edit flags, datasource permissions or New/Delete buttons.", "Static declared controls and types are not proof of current runtime visibility, availability, native permissions or persistence.", "No source execution/publication status, catalog lifecycle or current Skill metadata is changed by this handoff.", "Static declarations only; not live UI, current server metadata or execution authority.", "Omitted properties remain unknown; SDK defaults and runtime changes are not inferred.", "Extension declarations/modifications are retained, not composed into effective runtime metadata.", "Table and EDT inheritance is retained, not flattened into required/manual-entry fields.", "Methods are hashed, not interpreted; dynamic controls, feature/security/company gates remain unverified.", "Auto-generated field-group controls, parts and entity/Office registration need separate closure review.", "UI fields, commands, affordances, manual notes and prior capture evidence are not replaced.", "Original method Source bodies were reduced to hashes by aot_pilot.py; action implementation and dialog continuations are not retained.", "Proposed READ operations below are static-grounded authoring candidates, not executed or runtime-certified operations." ]  Prohibited actions: ["NewAllDiscountsButton", "DiscountOffer", "MixAndMatchDiscount", "QuatityDiscount", "ThresholdDiscount", "PriceAdjustments", "ShippingThresholdDiscounts", "MarginComponentPriceAdjustments", "GUPDiscountOffer", "GUPDiscountMixAndMatch", "GUPQuatityDiscount", "GUPThresholdDiscount", "GUPFreeItemDiscount", "RetailPeriodicDiscountCopyList", "RetailPeriodicDiscountTranslation", "SwitchToLegacyViewButton", "SwitchToPropertyBasedViewButton", "RetailDiscountPriceGroupMenuItemButton", "RetailMultibuyDiscountLine", "RetailMixAndMatchLineGroupsMenuButton", "ViewSharedProductsButton", "ResetValidation", "ValidationLog", "GUPPeriodicDiscountCopy", "EditHeaderPricingAttrGrp", "EditHeaderPricingAttrGrpV2", "GUPDiscountPriceComponentGroupExclusionList", "FundList", "MultibuyTiersAddButton", "MultibuyTiersRemoveButton", "GUPTiersAddButton", "GUPTiersRemoveButton", "RetailPeriodicDiscount_GUPFreeItemDiscount_Repeatable", "FreeItemTiersAddButton", "FreeItemTiersRemoveButton", "DiscountType", "TiersAddButton", "TiersRemoveButton", "RBODiscountOfferTable_DateValidationType", "AddButton", "AddProducts", "EditLinePricingAttrGrp", "EditLinePricingAttrGrpV2", "RetailPeriodicDiscountLinePricingRulePreviewAll", "RetailPeriodicDiscountLinePricingRulePreviewAllV2", "RemoveButton", "GUPPeriodicDiscountLineCopy", "InventDimParmFixedAction", "Attachements", "ExplodeItem", "FreeItemLinesAddButton", "FreeItemLinesRemoveButton", "AddButtonThresholdApplying", "AddProductsThresholdApplying", "EditLinePricingAttrGrpThresholdApplying", "EditLinePricingAttrGrpThresholdApplyingV2", "RetailPeriodicDiscountLinePricingRulePreviewAllThresholdApplying", "RetailPeriodicDiscountLinePricingRulePreviewAllThresholdApplyingV2", "RemoveButtonThresholdApplying", "AttachementsThresholdApplying", "ExplodeItemThresholdApplying", "ClaimAddButton", "ClaimDeleteButton", "NonClaimAddButton", "NonClaimDeleteButton", "AdditionalClaimAddButton", "AdditionalClaimDeleteButton", "ClaimAddButtonFreeItem", "ClaimDeleteButtonFreeItem", "NonClaimAddButtonFreeItem", "NonClaimDeleteButtonFreeItem", "AdditionalClaimAddButtonFreeItem", "AdditionalClaimDeleteButtonFreeItem"]
- `40.20.050.810.130.110` Inspect free-item quantity or amount thresholds and supplementary quantities — Static-declared inspection only; runtime visibility, extensions, dynamic controls and gates are not certified. No mutation, secret retrieval or represented business operation.  Inputs: [ { "name": "existingRecordIdentity", "requirement": "Use OfferId and FreeItem menu subtype; tier identity requires FreeItemId + QtyOrAmountThreshold.", "source": "explicit operator request or independently retained existing-record identity; no fabricated default" } ]  Source restrictions: [ "Source recovery remains in progress; absence from retained archives is not a terminal unsupported decision.", "Evidence and proposed inspection steps confer no permission to query, open, execute, publish or mutate a business system.", "No Save/Create/Update/Delete operation is inferred from edit flags, datasource permissions or New/Delete buttons.", "Static declared controls and types are not proof of current runtime visibility, availability, native permissions or persistence.", "No source execution/publication status, catalog lifecycle or current Skill metadata is changed by this handoff.", "Static declarations only; not live UI, current server metadata or execution authority.", "Omitted properties remain unknown; SDK defaults and runtime changes are not inferred.", "Extension declarations/modifications are retained, not composed into effective runtime metadata.", "Table and EDT inheritance is retained, not flattened into required/manual-entry fields.", "Methods are hashed, not interpreted; dynamic controls, feature/security/company gates remain unverified.", "Auto-generated field-group controls, parts and entity/Office registration need separate closure review.", "UI fields, commands, affordances, manual notes and prior capture evidence are not replaced.", "Original method Source bodies were reduced to hashes by aot_pilot.py; action implementation and dialog continuations are not retained.", "Proposed READ operations below are static-grounded authoring candidates, not executed or runtime-certified operations." ]  Prohibited actions: ["NewAllDiscountsButton", "DiscountOffer", "MixAndMatchDiscount", "QuatityDiscount", "ThresholdDiscount", "PriceAdjustments", "ShippingThresholdDiscounts", "MarginComponentPriceAdjustments", "GUPDiscountOffer", "GUPDiscountMixAndMatch", "GUPQuatityDiscount", "GUPThresholdDiscount", "GUPFreeItemDiscount", "RetailPeriodicDiscountCopyList", "RetailPeriodicDiscountTranslation", "SwitchToLegacyViewButton", "SwitchToPropertyBasedViewButton", "RetailDiscountPriceGroupMenuItemButton", "RetailMultibuyDiscountLine", "RetailMixAndMatchLineGroupsMenuButton", "ViewSharedProductsButton", "ResetValidation", "ValidationLog", "GUPPeriodicDiscountCopy", "EditHeaderPricingAttrGrp", "EditHeaderPricingAttrGrpV2", "GUPDiscountPriceComponentGroupExclusionList", "FundList", "MultibuyTiersAddButton", "MultibuyTiersRemoveButton", "GUPTiersAddButton", "GUPTiersRemoveButton", "RetailPeriodicDiscount_GUPFreeItemDiscount_Repeatable", "FreeItemTiersAddButton", "FreeItemTiersRemoveButton", "DiscountType", "TiersAddButton", "TiersRemoveButton", "RBODiscountOfferTable_DateValidationType", "AddButton", "AddProducts", "EditLinePricingAttrGrp", "EditLinePricingAttrGrpV2", "RetailPeriodicDiscountLinePricingRulePreviewAll", "RetailPeriodicDiscountLinePricingRulePreviewAllV2", "RemoveButton", "GUPPeriodicDiscountLineCopy", "InventDimParmFixedAction", "Attachements", "ExplodeItem", "FreeItemLinesAddButton", "FreeItemLinesRemoveButton", "AddButtonThresholdApplying", "AddProductsThresholdApplying", "EditLinePricingAttrGrpThresholdApplying", "EditLinePricingAttrGrpThresholdApplyingV2", "RetailPeriodicDiscountLinePricingRulePreviewAllThresholdApplying", "RetailPeriodicDiscountLinePricingRulePreviewAllThresholdApplyingV2", "RemoveButtonThresholdApplying", "AttachementsThresholdApplying", "ExplodeItemThresholdApplying", "ClaimAddButton", "ClaimDeleteButton", "NonClaimAddButton", "NonClaimDeleteButton", "AdditionalClaimAddButton", "AdditionalClaimDeleteButton", "ClaimAddButtonFreeItem", "ClaimDeleteButtonFreeItem", "NonClaimAddButtonFreeItem", "NonClaimDeleteButtonFreeItem", "AdditionalClaimAddButtonFreeItem", "AdditionalClaimDeleteButtonFreeItem"]

### Create trade allowance contracts in Dynamics 365 Supply Chain Management (40.20.050.820)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Trade allowance agreements
- Menu item: TAMListPage
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates
- References: https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/trade-allowance

#### Create trade allowance contracts (40.20.050.820.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Trade allowance agreements
- Menu item: TAMListPage
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates
- References: https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/trade-allowance

System process for create trade allowance contracts, grounded in the TAMListPage form.

Test cases:

- `40.20.050.820.100.100` Create and configure the record — Test case: create and configure the record.
- `40.20.050.820.100.200` Use Internal approved — Test case: use internal approved.
- `40.20.050.820.100.300` Use Confirmed — Test case: use confirmed.
- `40.20.050.820.100.400` Delete the record — Test case: delete the record.

### Create discounts for loyalty programs in Dynamics 365 Commerce (40.20.050.830)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Pricing and discounts > Discounts
- Menu item: GUPDiscountOffer
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates
- References: https://learn.microsoft.com/dynamics365/commerce/define-channel-specific-discounts; https://learn.microsoft.com/dynamics365/commerce/price-adjustments-discounts; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-margin-discount-pricing-rules; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-margin-price-adjustments

Loyalty discounts reward repeat customers.

#### Create discounts for loyalty programs (40.20.050.830.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Pricing and discounts > Discounts
- Menu item: GUPDiscountOffer
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates
- References: https://learn.microsoft.com/dynamics365/commerce/define-channel-specific-discounts; https://learn.microsoft.com/dynamics365/commerce/price-adjustments-discounts; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-margin-discount-pricing-rules; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-margin-price-adjustments

System process for create discounts for loyalty programs, grounded in the GUPDiscountOffer form.

Test cases:

- `40.20.050.830.100.100` Create a loyalty discount — Test case: create a loyalty discount.

#### Inspect Retail and Commerce > Pricing and discounts > Price groups > Loyalty price groups (40.20.050.830.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Commerce
- Menu path: Retail and Commerce > Pricing and discounts > Price groups > Loyalty price groups
- Menu item: &mi=Display:RetailPriceDiscGroupLoyalty
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Read-only inspection of Retail and Commerce > Pricing and discounts > Price groups > Loyalty price groups through &mi=Display:RetailPriceDiscGroupLoyalty. Exact loyalty price-group definition/children; no invented LoyaltyProgramId control. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `40.20.050.830.110.100` Read Retail and Commerce > Pricing and discounts > Price groups > Loyalty price groups — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Open only `&mi=Display:RetailPriceDiscGroupLoyalty` in the explicit authorized company/context; do not substitute a sibling shared-form menu. - 2. RetailPriceDiscGroupLoyalty -> RetailPriceDiscGroup/Loyalty price groups. Parent Grid PriceDiscGroup_GroupId/_Name/_RetailPricingPriorityNumber. Actual TabPageAffiliations/GridAffiliations returns RetailAffiliationPriceGroup_RetailAffiliation and RetailLoyaltyTier_TireId, not a returned LoyaltyProgramId editor. - 3. TabPageDiscounts/GridDiscounts actual discount OfferId/Name/PeriodicDiscountType. Keep accepted Loyalty menu/caption independent from Affiliation menu despite identical returned child structure. Empty parent/children do not prove absence of all loyalty pricing. - 4. Compare only explicitly requested values on the same uniquely identified context. If no supported key/selected parent exists, report source visibility/entry limitation without selecting an arbitrary row or treating empty children as negative membership. - 5. Leave configuration unchanged. No New/set/lookup/filter/mark/Save/Validate/Activate/application/simulation/calculation/number request or downstream execution belongs to this source continuation.

### Create mix and match discounts in Dynamics 365 Commerce (40.20.050.840)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Pricing and discounts > Mix and match discounts
- Menu item: GUPDiscountMixAndMatch
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates
- References: https://learn.microsoft.com/dynamics365/commerce/define-channel-specific-discounts; https://learn.microsoft.com/dynamics365/commerce/price-adjustments-discounts; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-margin-discount-pricing-rules; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-margin-price-adjustments

Mix and match supports bundled offers.

#### Create mix and match discounts (40.20.050.840.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Pricing and discounts > Mix and match discounts
- Menu item: GUPDiscountMixAndMatch
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates
- References: https://learn.microsoft.com/dynamics365/commerce/define-channel-specific-discounts; https://learn.microsoft.com/dynamics365/commerce/price-adjustments-discounts; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-margin-discount-pricing-rules; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-margin-price-adjustments

System process for create mix and match discounts, grounded in the GUPDiscountMixAndMatch form.

Test cases:

- `40.20.050.840.100.100` Create a mix and match discount — Test case: create a mix and match discount.

### Create prices and discounts for price groups in Dynamics 365 Commerce (40.20.050.850)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Pricing and discounts > Retail price groups
- Menu item: RetailPriceDiscGroup
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates
- References: https://learn.microsoft.com/dynamics365/commerce/set-up-customer-loyalty-program

#### Create prices and discounts for price groups (40.20.050.850.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Pricing and discounts > Retail price groups
- Menu item: RetailPriceDiscGroup
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates
- References: https://learn.microsoft.com/dynamics365/commerce/set-up-customer-loyalty-program

System process for create prices and discounts for price groups, grounded in the RetailPriceDiscGroup form.

Test cases:

- `40.20.050.850.100.100` Create a retail price group — Test case: create a retail price group.
- `40.20.050.850.100.200` Assign the price group to channels, catalogs, or affiliations — Test case: assign the price group to channels, catalogs, or affiliations.

#### Inspect Retail and Commerce > Products and categories > Vendor catalog import > Price point groups (40.20.050.850.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Commerce
- Menu path: Retail and Commerce > Products and categories > Vendor catalog import > Price point groups
- Menu item: &mi=Display:RetailSalesPricePointGroup
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Read-only inspection of Retail and Commerce > Products and categories > Vendor catalog import > Price point groups through &mi=Display:RetailSalesPricePointGroup. Commerce price-group/price-point/rounding/vendor pricing setup or saved simulation definition; no pricing calculation/application. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `40.20.050.850.110.100` Read Retail and Commerce > Products and categories > Vendor catalog import > Price point groups — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Identify caller group through Grid_GroupId and compare Grid_Description. PricePoints/PricePointsGrid exposes FSHSalesPricePoint_Amount as Price; group header is distinct from its member prices. - 3. Return actual values and complete matched scope, or exact missing/ambiguous/different identity; leave configuration unchanged without New, reference application, Save, OK, generation or activation.
- `40.20.050.850.110.110` Prepare: Named header and supported entry source — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-price-point-groups version: "2.0-pilot" description: "Use when configuring, maintaining, or verifying Price point groups in Commerce." metadata: kind: "deliverable-skill" schemaVersion: "2.0-pilot" effectiveId: "d6689987c58256v0" microsoftId: "d6689987c58256v0" deliverableType: "Configuration" executionStatus: "blocked-evidence" publicationReadiness: "draft" statusReasonCodes: [] products: ["Commerce"] sourceEnvironment: "https://finance.sandbox.operations.dynamics.com" sourceProductVersion: "10.0.48 (10.0.2645.111)" sourcePlatformVersion: "Update72 (7.0.7996.102)" sourceVersionObservedAt: "2026-09-30T04:06:30Z" aliases: ["d6689987c58256v0", "Retail and Commerce > Products and categories > Vendor catalog import > Price point groups"] ---  # Retail and Commerce > Products and categories > Vendor catalog import > Price point groups  ## Description  Price point groups defines reusable Retail and Commerce values or rules that users select when completing related setup and business processes. Organizations configure price point groups when standardized choices are needed for consistent processing, classification, control, or reporting.  Before configuration, agree the naming convention, ownership, allowed scope, and criteria for creating, changing, or retiring entries. Confirm prerequisite records and localization or feature applicability where relevant. Keep the list concise and unambiguous so users can distinguish active choices and avoid duplicate or obsolete values that fragment reporting or produce inconsistent transaction behavior.  Validate price point groups by creating or reviewing a representative entry, reopening it to confirm the saved values, and testing that it can be selected in an appropriate Retail and Commerce scenario. Confirm that the resulting transaction, document, calculation, inquiry, or report reflects the intended choice without changing production data solely for testing. Review the configuration when policies, organizational structures, regulatory requirements, channels, or downstream processes change.  ## Used by business processes  ## Source qualification  Detailed context-scoped source is supplied below. Existing execution/readiness gates remain unchanged; wider intent and unresolved requested branches retain their own precise boundaries.  ## Execution contract  Menu path: `Retail and Commerce > Products and categories > Vendor catalog import > Price point groups` Menu item: `&mi=Display:RetailSalesPricePointGroup`  ## Grounded source scope  Require caller-approved `@company`, the named operation, complete existing-record or requested new-definition identity and only its explicit inputs. Preserve omission versus intentional blank, false and zero. Accepted catalog Description and retained richer/fallback business copy are distinct; neither is rewritten. Keep existing metadata execution/readiness authority and all target configuration/localization/feature gates. Source authoring is not execution permission or an approved owning graph.  Read uses the exact accepted menu/context and freshly resolved unique full identity, including actual parent, period, report/design, module/reference or company discriminators. Missing or ambiguous identities remain explicit discrepancies, not a first-row choice or a new fixture. Filtering clears marks; specify the intended marking and inspect actual returned state rather than assume an Unmarked request was honored. Read/inspection does not commit, generate, apply references or trigger business effects.  Readonly ReferenceGroup wrappers and child display inputs/Links are not raw setters. HasLookup does not establish editability or compatibility. Resolve exact approved reference through its actual context-specific lookup and descriptive identity, fresh pagination/row resolution and actual parent application; unresolved application stays a precise requested-branch hold. Null/omitted editability is unknown. A named positive New header remains positive source even without historical Save; empty buffers/zeroes/current policy values are not defaults or persistence. Child entry, selected-record lifecycle, owner, domain and application gaps do not erase basic header source.  The candidate procedures below describe bounded source-supported preparation, not a write/replay recipe. Future mutation requires separate authorization for the exact target/payload, current editable required controls, genuine commit control and independently reselected full-identity/all-requested-value comparison plus omitted-field before-images. Client options use actual OK, task dialogs their actual Ok, image content has no supported upload contract, and parameter/number mappings do not acquire a generic Save guarantee. Preserve warnings/errors/uncertain effects and stop without retry, silent field removal, policy default, reference substitution or transport switch.  ## Retained target gates  - Products MS BPC: `Commerce` - Configuration keys MS BPC: `Retail`  ## Explicit inputs  | Input | Type/scope | Binding | | --- | --- | --- | | `@company` | explicit authorized scope | Observed CCUS is not a default; preserve any wider actual setting scope. | | `@groupId` | required string | CopyOfFSHSalesPricePointGroup_PricePointGroupId; Read Grid_GroupId. | | `@description` | optional string | CopyOfFSHSalesPricePointGroup_Description; Grid_Description. | | `@roundingType` | explicit enum / optional | FSHSalesPricePointGroup_RoundingType Up0/Down1/Nearest2, no default. | | `@pricesExpected` | scoped comparisons / optional | PricePointsGrid FSHSalesPricePoint_Amount readonly, no child entry. |  ## Specific source boundaries  Positive required group header/default-rounding enum is separate from explicitly readonly member Amount. No child Add path, member price setter or populated-group claim.  ### Exact context-scoped Read  Operation key: `source:d6689987c58256v0:read`  Expected result: Report the group identity/description and default rounding separately from its actual member prices. Header preparation is not a populated or applied price point group.  - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Identify caller group through Grid_GroupId and compare Grid_Description. PricePoints/PricePointsGrid exposes FSHSalesPricePoint_Amount as Price; group header is distinct from its member prices. - 3. Return actual values and complete matched scope, or exact missing/ambiguous/different identity; leave configuration unchanged without New, reference application, Save, OK, generation or activation.  ### Named header and supported entry source  Operation key: `source:d6689987c58256v0:createcandidate`  Expected result: Report the group identity/description and default rounding separately from its actual member prices. Header preparation is not a populated or applied price point group.  - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. SystemDefinedNewButton was invoked. CopyOfFSHSalesPricePointGroup_PricePointGroupId is required; CopyOfFSHSalesPricePointGroup_Description is separate. - 3. FSHSalesPricePointGroup_RoundingType actual options are Up0, Down1, Nearest2. Observed Up0 is not an approved policy default; request an explicit choice only when the caller wants that setting changed.

#### Inspect Retail and Commerce > Products and categories > Vendor catalog import > Rounding method group (40.20.050.850.120)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Commerce
- Menu path: Retail and Commerce > Products and categories > Vendor catalog import > Rounding method group
- Menu item: &mi=Display:RetailRoundingMethodGroup
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Read-only inspection of Retail and Commerce > Products and categories > Vendor catalog import > Rounding method group through &mi=Display:RetailRoundingMethodGroup. Commerce price-group/price-point/rounding/vendor pricing setup or saved simulation definition; no pricing calculation/application. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `40.20.050.850.120.100` Read Retail and Commerce > Products and categories > Vendor catalog import > Rounding method group — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Use parent Grid/FSHRoundingMethodGroup_RoundingMethodId and FSHRoundingMethodGroup_Description to identify the group before treating GridCopy1 as its rounding rules. - 3. GridCopy1 exposes FSHRoundingMethod_Minimum, AmountAddedBefore, RoundingType, Precision and AmountAddedAfter. Type options are Up0, Down1, Nearest2. Four observed0.00 values are not defaults, valid bounds or an approved rounding formula. - 4. Return actual values and complete matched scope, or exact missing/ambiguous/different identity; leave configuration unchanged without New, reference application, Save, OK, generation or activation.
- `40.20.050.850.120.110` Prepare: Named header and supported entry source — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-rounding-method-group version: "2.0-pilot" description: "Use when configuring, maintaining, or verifying Rounding method group in Commerce." metadata: kind: "deliverable-skill" schemaVersion: "2.0-pilot" effectiveId: "d6689987c58257v0" microsoftId: "d6689987c58257v0" deliverableType: "Configuration" executionStatus: "blocked-evidence" publicationReadiness: "draft" statusReasonCodes: [] products: ["Commerce"] sourceEnvironment: "https://finance.sandbox.operations.dynamics.com" sourceProductVersion: "10.0.48 (10.0.2645.111)" sourcePlatformVersion: "Update72 (7.0.7996.102)" sourceVersionObservedAt: "2026-09-30T04:06:30Z" aliases: ["d6689987c58257v0", "Retail and Commerce > Products and categories > Vendor catalog import > Rounding method group"] ---  # Retail and Commerce > Products and categories > Vendor catalog import > Rounding method group  ## Description  Rounding method group defines reusable Retail and Commerce values or rules that users select when completing related setup and business processes. Organizations configure rounding method group when standardized choices are needed for consistent processing, classification, control, or reporting.  Before configuration, agree the naming convention, ownership, allowed scope, and criteria for creating, changing, or retiring entries. Confirm prerequisite records and localization or feature applicability where relevant. Keep the list concise and unambiguous so users can distinguish active choices and avoid duplicate or obsolete values that fragment reporting or produce inconsistent transaction behavior.  Validate rounding method group by creating or reviewing a representative entry, reopening it to confirm the saved values, and testing that it can be selected in an appropriate Retail and Commerce scenario. Confirm that the resulting transaction, document, calculation, inquiry, or report reflects the intended choice without changing production data solely for testing. Review the configuration when policies, organizational structures, regulatory requirements, channels, or downstream processes change.  ## Used by business processes  ## Source qualification  Detailed context-scoped source is supplied below. Existing execution/readiness gates remain unchanged; wider intent and unresolved requested branches retain their own precise boundaries.  ## Execution contract  Menu path: `Retail and Commerce > Products and categories > Vendor catalog import > Rounding method group` Menu item: `&mi=Display:RetailRoundingMethodGroup`  ## Grounded source scope  Require caller-approved `@company`, the named operation, complete existing-record or requested new-definition identity and only its explicit inputs. Preserve omission versus intentional blank, false and zero. Accepted catalog Description and retained richer/fallback business copy are distinct; neither is rewritten. Keep existing metadata execution/readiness authority and all target configuration/localization/feature gates. Source authoring is not execution permission or an approved owning graph.  Read uses the exact accepted menu/context and freshly resolved unique full identity, including actual parent, period, report/design, module/reference or company discriminators. Missing or ambiguous identities remain explicit discrepancies, not a first-row choice or a new fixture. Filtering clears marks; specify the intended marking and inspect actual returned state rather than assume an Unmarked request was honored. Read/inspection does not commit, generate, apply references or trigger business effects.  Readonly ReferenceGroup wrappers and child display inputs/Links are not raw setters. HasLookup does not establish editability or compatibility. Resolve exact approved reference through its actual context-specific lookup and descriptive identity, fresh pagination/row resolution and actual parent application; unresolved application stays a precise requested-branch hold. Null/omitted editability is unknown. A named positive New header remains positive source even without historical Save; empty buffers/zeroes/current policy values are not defaults or persistence. Child entry, selected-record lifecycle, owner, domain and application gaps do not erase basic header source.  The candidate procedures below describe bounded source-supported preparation, not a write/replay recipe. Future mutation requires separate authorization for the exact target/payload, current editable required controls, genuine commit control and independently reselected full-identity/all-requested-value comparison plus omitted-field before-images. Client options use actual OK, task dialogs their actual Ok, image content has no supported upload contract, and parameter/number mappings do not acquire a generic Save guarantee. Preserve warnings/errors/uncertain effects and stop without retry, silent field removal, policy default, reference substitution or transport switch.  ## Retained target gates  - Products MS BPC: `Commerce` - Configuration keys MS BPC: `Retail`  ## Explicit inputs  | Input | Type/scope | Binding | | --- | --- | --- | | `@company` | explicit authorized scope | Observed CCUS is not a default; preserve any wider actual setting scope. | | `@roundingGroup` | required string | FSHRoundingMethodGroup_RoundingMethodIdCopy1; Read FSHRoundingMethodGroup_RoundingMethodId. | | `@description` | optional string | FSHRoundingMethodGroup_DescriptionCopy1 versus parent Description. | | `@rulesExpected` | five explicit requested values / optional | GridCopy1 FSHRoundingMethod_Minimum/AmountAddedBefore/RoundingType/Precision/AmountAddedAfter. Type Up0/Down1/Nearest2. Precision IsEditable=null UNKNOWN, not readonly or unconditional setter; no invented positive constraint. |  ## Specific source boundaries  Precision metadata is exactly IsEditable=null, not false or true. Preserve plain prefix NoMatch versus five rendered fields; do not force comparison-only semantics or invent unconditional child setters, positive precision, row order or rounding algorithm.  ### Exact context-scoped Read  Operation key: `source:d6689987c58257v0:read`  Expected result: A named parent definition and a separately qualified list of its actual minimum/adjustment/type/precision rule values; no calculated prices or rounding correctness certificate.  - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Use parent Grid/FSHRoundingMethodGroup_RoundingMethodId and FSHRoundingMethodGroup_Description to identify the group before treating GridCopy1 as its rounding rules. - 3. GridCopy1 exposes FSHRoundingMethod_Minimum, AmountAddedBefore, RoundingType, Precision and AmountAddedAfter. Type options are Up0, Down1, Nearest2. Four observed0.00 values are not defaults, valid bounds or an approved rounding formula. - 4. Return actual values and complete matched scope, or exact missing/ambiguous/different identity; leave configuration unchanged without New, reference application, Save, OK, generation or activation.  ### Named header and supported entry source  Operation key: `source:d6689987c58257v0:createcandidate`  Expected result: A named parent definition and a separately qualified list of its actual minimum/adjustment/type/precision rule values; no calculated prices or rounding correctness certificate.  - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Actual root New exposes required FSHRoundingMethodGroup_RoundingMethodIdCopy1 and separate FSHRoundingMethodGroup_DescriptionCopy1. - 3. A zero-valued child row was already shown with an empty parent before New and remained after New. Do not claim a saved rule, add-child action or parent linkage from that row. - 4. The exact precision metadata lookup succeeded with IsEditable=null. The preceding prefix FSHRoundingMethod_ plain NoMatch is not evidence that the five rendered rule controls are absent.

#### Inspect Retail and Commerce > Products and categories > Vendor catalog import > Vendor sales price margin setup (40.20.050.850.130)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Commerce
- Menu path: Retail and Commerce > Products and categories > Vendor catalog import > Vendor sales price margin setup
- Menu item: &mi=Display:RetailVendorSalesPriceMarginSetup
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Read-only inspection of Retail and Commerce > Products and categories > Vendor catalog import > Vendor sales price margin setup through &mi=Display:RetailVendorSalesPriceMarginSetup. Commerce price-group/price-point/rounding/vendor pricing setup or saved simulation definition; no pricing calculation/application. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `40.20.050.850.130.100` Read Retail and Commerce > Products and categories > Vendor catalog import > Vendor sales price margin setup — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Resolve full caller company/vendor/category context through Grid FSHVendorSalesPriceMarginSetup_VendAccount and RetailVendorSalesPriceMarginSetup_RetailCategoryId; vendName is a comparison, not another vendor selector. - 3. Compare FSHVendorSalesPriceMarginSetup_suggestedContributionRatio separately from FSHVendorSalesPriceMarginSetup_ContributionRatio. Actual help describes suggested and actual sales-price factors; do not silently relabel them percentages or invent a margin-to-price equation. - 4. Return actual values and complete matched scope, or exact missing/ambiguous/different identity; leave configuration unchanged without New, reference application, Save, OK, generation or activation.
- `40.20.050.850.130.110` Prepare: Named header and supported entry source — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-vendor-sales-price-margin-setup version: "2.0-pilot" description: "Use when configuring, maintaining, or verifying Vendor sales price margin setup in Commerce." metadata: kind: "deliverable-skill" schemaVersion: "2.0-pilot" effectiveId: "d6689987c58258v0" microsoftId: "d6689987c58258v0" deliverableType: "Configuration" executionStatus: "blocked-evidence" publicationReadiness: "draft" statusReasonCodes: [] products: ["Commerce"] sourceEnvironment: "https://finance.sandbox.operations.dynamics.com" sourceProductVersion: "10.0.48 (10.0.2645.111)" sourcePlatformVersion: "Update72 (7.0.7996.102)" sourceVersionObservedAt: "2026-09-30T04:06:30Z" aliases: ["d6689987c58258v0", "Retail and Commerce > Products and categories > Vendor catalog import > Vendor sales price margin setup"] ---  # Retail and Commerce > Products and categories > Vendor catalog import > Vendor sales price margin setup  ## Description  Vendor sales price margin setup defines the settings that govern Retail and Commerce behavior for the selected organization. Implementation teams use vendor sales price margin setup when establishing the module so defaults, controls, integrations, and processing choices follow the approved operating model.  Before configuration, identify the business owners for the affected policies and confirm prerequisite master data, security roles, related setup, and external services where applicable. Review the available setting groups as one design because choices can interact across transactions, automation, reporting, and exception handling. Document organization-specific decisions and avoid enabling options whose operational ownership or downstream impact is not understood.  Validate vendor sales price margin setup with representative Retail and Commerce scenarios that exercise the settings being enabled, including expected exceptions and any scheduled or integrated processing. Confirm that users receive the intended defaults and controls and that related records, documents, or reports remain consistent. Regression-test affected scenarios whenever the settings change.  ## Used by business processes  ## Source qualification  Detailed context-scoped source is supplied below. Existing execution/readiness gates remain unchanged; wider intent and unresolved requested branches retain their own precise boundaries.  ## Execution contract  Menu path: `Retail and Commerce > Products and categories > Vendor catalog import > Vendor sales price margin setup` Menu item: `&mi=Display:RetailVendorSalesPriceMarginSetup`  ## Grounded source scope  Require caller-approved `@company`, the named operation, complete existing-record or requested new-definition identity and only its explicit inputs. Preserve omission versus intentional blank, false and zero. Accepted catalog Description and retained richer/fallback business copy are distinct; neither is rewritten. Keep existing metadata execution/readiness authority and all target configuration/localization/feature gates. Source authoring is not execution permission or an approved owning graph.  Read uses the exact accepted menu/context and freshly resolved unique full identity, including actual parent, period, report/design, module/reference or company discriminators. Missing or ambiguous identities remain explicit discrepancies, not a first-row choice or a new fixture. Filtering clears marks; specify the intended marking and inspect actual returned state rather than assume an Unmarked request was honored. Read/inspection does not commit, generate, apply references or trigger business effects.  Readonly ReferenceGroup wrappers and child display inputs/Links are not raw setters. HasLookup does not establish editability or compatibility. Resolve exact approved reference through its actual context-specific lookup and descriptive identity, fresh pagination/row resolution and actual parent application; unresolved application stays a precise requested-branch hold. Null/omitted editability is unknown. A named positive New header remains positive source even without historical Save; empty buffers/zeroes/current policy values are not defaults or persistence. Child entry, selected-record lifecycle, owner, domain and application gaps do not erase basic header source.  The candidate procedures below describe bounded source-supported preparation, not a write/replay recipe. Future mutation requires separate authorization for the exact target/payload, current editable required controls, genuine commit control and independently reselected full-identity/all-requested-value comparison plus omitted-field before-images. Client options use actual OK, task dialogs their actual Ok, image content has no supported upload contract, and parameter/number mappings do not acquire a generic Save guarantee. Preserve warnings/errors/uncertain effects and stop without retry, silent field removal, policy default, reference substitution or transport switch.  ## Retained target gates  - Products MS BPC: `Commerce` - Configuration keys MS BPC: `Retail`  ## Explicit inputs  | Input | Type/scope | Binding | | --- | --- | --- | | `@company` | explicit authorized scope | Observed CCUS is not a default; preserve any wider actual setting scope. | | `@vendorCategory` | required complete requested identity | Company+FSHVendorSalesPriceMarginSetup_VendAccount+RetailVendorSalesPriceMarginSetup_RetailCategoryId; vendor required/lookup-backed, category readonly wrapper. | | `@suggestedFactor` | explicit number comparison / requested input | FSHVendorSalesPriceMarginSetup_suggestedContributionRatio; actual help factor, no percent/formula assumption. | | `@actualFactor` | explicit number comparison / requested input | FSHVendorSalesPriceMarginSetup_ContributionRatio distinct; category lookup currently invalid/inactive hierarchy, no activation/retry. |  ## Specific source boundaries  Own vendor-margin New and own invalid/inactive category-hierarchy error. Do not activate/retry, infer cause, substitute hierarchy or raw-set readonly category. Suggested/actual factors remain distinct, not percentages.  ### Exact context-scoped Read  Operation key: `source:d6689987c58258v0:read`  Expected result: An exact vendor/category-qualified margin setup with suggested versus operative factor distinguished. No recalculated product prices, catalog import or activated category hierarchy is implied.  - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Resolve full caller company/vendor/category context through Grid FSHVendorSalesPriceMarginSetup_VendAccount and RetailVendorSalesPriceMarginSetup_RetailCategoryId; vendName is a comparison, not another vendor selector. - 3. Compare FSHVendorSalesPriceMarginSetup_suggestedContributionRatio separately from FSHVendorSalesPriceMarginSetup_ContributionRatio. Actual help describes suggested and actual sales-price factors; do not silently relabel them percentages or invent a margin-to-price equation. - 4. Return actual values and complete matched scope, or exact missing/ambiguous/different identity; leave configuration unchanged without New, reference application, Save, OK, generation or activation.  ### Named header and supported entry source  Operation key: `source:d6689987c58258v0:createcandidate`  Expected result: An exact vendor/category-qualified margin setup with suggested versus operative factor distinguished. No recalculated product prices, catalog import or activated category hierarchy is implied.  - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Root New was invoked and showed two unkeyed zero-factor rows. FSHVendorSalesPriceMarginSetup_VendAccount is required/HasLookup=true; no vendor value was entered or looked up. - 3. RetailVendorSalesPriceMarginSetup_RetailCategoryId is a readonly ReferenceGroup with HasLookup=true; its child Name is display, not a raw foreign-key setter. - 4. Actual category lookup returned EcoResCategory::lookupCategoryHierarchy incorrectly called: specified category hierarchy is not valid or is not active. No category list opened, value was selected or hierarchy activated.

#### Inspect Retail and Commerce > Products and categories > Vendor catalog import > Vendor sales price point setup (40.20.050.850.140)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Commerce
- Menu path: Retail and Commerce > Products and categories > Vendor catalog import > Vendor sales price point setup
- Menu item: &mi=Display:RetailVendorSalesPricePointSetup
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Read-only inspection of Retail and Commerce > Products and categories > Vendor catalog import > Vendor sales price point setup through &mi=Display:RetailVendorSalesPricePointSetup. Commerce price-group/price-point/rounding/vendor pricing setup or saved simulation definition; no pricing calculation/application. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `40.20.050.850.140.100` Read Retail and Commerce > Products and categories > Vendor catalog import > Vendor sales price point setup — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Use Grid FSHVendorSalesPricePointSetup_VendAccount and FSHVendorSalesPricePointSetup_RetailCategoryId, then compare FSHVendorSalesPricePointSetup_suggestedRetailPrice and FSHVendorSalesPricePointSetup_SalesPrice separately. - 3. Keep the exact Suggested retail price label and the actual help text The factor that is used to calculate the sales price visible as a source ambiguity; do not infer currency, percentage semantics, contribution-ratio alias or a calculation formula. - 4. Return actual values and complete matched scope, or exact missing/ambiguous/different identity; leave configuration unchanged without New, reference application, Save, OK, generation or activation.
- `40.20.050.850.140.110` Prepare: Named header and supported entry source — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-vendor-sales-price-point-setup version: "2.0-pilot" description: "Use when configuring, maintaining, or verifying Vendor sales price point setup in Commerce." metadata: kind: "deliverable-skill" schemaVersion: "2.0-pilot" effectiveId: "d6689987c58259v0" microsoftId: "d6689987c58259v0" deliverableType: "Configuration" executionStatus: "blocked-evidence" publicationReadiness: "draft" statusReasonCodes: [] products: ["Commerce"] sourceEnvironment: "https://finance.sandbox.operations.dynamics.com" sourceProductVersion: "10.0.48 (10.0.2645.111)" sourcePlatformVersion: "Update72 (7.0.7996.102)" sourceVersionObservedAt: "2026-09-30T04:06:30Z" aliases: ["d6689987c58259v0", "Retail and Commerce > Products and categories > Vendor catalog import > Vendor sales price point setup"] ---  # Retail and Commerce > Products and categories > Vendor catalog import > Vendor sales price point setup  ## Description  Vendor sales price point setup defines the settings that govern Retail and Commerce behavior for the selected organization. Implementation teams use vendor sales price point setup when establishing the module so defaults, controls, integrations, and processing choices follow the approved operating model.  Before configuration, identify the business owners for the affected policies and confirm prerequisite master data, security roles, related setup, and external services where applicable. Review the available setting groups as one design because choices can interact across transactions, automation, reporting, and exception handling. Document organization-specific decisions and avoid enabling options whose operational ownership or downstream impact is not understood.  Validate vendor sales price point setup with representative Retail and Commerce scenarios that exercise the settings being enabled, including expected exceptions and any scheduled or integrated processing. Confirm that users receive the intended defaults and controls and that related records, documents, or reports remain consistent. Regression-test affected scenarios whenever the settings change.  ## Used by business processes  ## Source qualification  Detailed context-scoped source is supplied below. Existing execution/readiness gates remain unchanged; wider intent and unresolved requested branches retain their own precise boundaries.  ## Execution contract  Menu path: `Retail and Commerce > Products and categories > Vendor catalog import > Vendor sales price point setup` Menu item: `&mi=Display:RetailVendorSalesPricePointSetup`  ## Grounded source scope  Require caller-approved `@company`, the named operation, complete existing-record or requested new-definition identity and only its explicit inputs. Preserve omission versus intentional blank, false and zero. Accepted catalog Description and retained richer/fallback business copy are distinct; neither is rewritten. Keep existing metadata execution/readiness authority and all target configuration/localization/feature gates. Source authoring is not execution permission or an approved owning graph.  Read uses the exact accepted menu/context and freshly resolved unique full identity, including actual parent, period, report/design, module/reference or company discriminators. Missing or ambiguous identities remain explicit discrepancies, not a first-row choice or a new fixture. Filtering clears marks; specify the intended marking and inspect actual returned state rather than assume an Unmarked request was honored. Read/inspection does not commit, generate, apply references or trigger business effects.  Readonly ReferenceGroup wrappers and child display inputs/Links are not raw setters. HasLookup does not establish editability or compatibility. Resolve exact approved reference through its actual context-specific lookup and descriptive identity, fresh pagination/row resolution and actual parent application; unresolved application stays a precise requested-branch hold. Null/omitted editability is unknown. A named positive New header remains positive source even without historical Save; empty buffers/zeroes/current policy values are not defaults or persistence. Child entry, selected-record lifecycle, owner, domain and application gaps do not erase basic header source.  The candidate procedures below describe bounded source-supported preparation, not a write/replay recipe. Future mutation requires separate authorization for the exact target/payload, current editable required controls, genuine commit control and independently reselected full-identity/all-requested-value comparison plus omitted-field before-images. Client options use actual OK, task dialogs their actual Ok, image content has no supported upload contract, and parameter/number mappings do not acquire a generic Save guarantee. Preserve warnings/errors/uncertain effects and stop without retry, silent field removal, policy default, reference substitution or transport switch.  ## Retained target gates  - Products MS BPC: `Commerce` - Configuration keys MS BPC: `Retail`  ## Explicit inputs  | Input | Type/scope | Binding | | --- | --- | --- | | `@company` | explicit authorized scope | Observed CCUS is not a default; preserve any wider actual setting scope. | | `@vendorCategory` | required complete requested identity | Company+FSHVendorSalesPricePointSetup_VendAccount+FSHVendorSalesPricePointSetup_RetailCategoryId; own required vendor/readonly category context. | | `@suggestedPriceExpected` | explicit number comparison | FSHVendorSalesPricePointSetup_suggestedRetailPrice; Suggested retail price label/factor help ambiguity retained, no invented currency/percent. | | `@actualPriceExpected` | explicit number comparison | FSHVendorSalesPricePointSetup_SalesPrice; own category lookup failure, not margin context proof. |  ## Specific source boundaries  Independent vendor-price New/category lookup failure and suggested-price label/factor-help ambiguity; not margin-source alias or a formula. Do not infer price currency, raw-set category, activate hierarchy or retry.  ### Exact context-scoped Read  Operation key: `source:d6689987c58259v0:read`  Expected result: An exact vendor/category-specific setup with suggested and actual fields distinguished, not a price-point group membership, live product price change or successful catalog import.  - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Use Grid FSHVendorSalesPricePointSetup_VendAccount and FSHVendorSalesPricePointSetup_RetailCategoryId, then compare FSHVendorSalesPricePointSetup_suggestedRetailPrice and FSHVendorSalesPricePointSetup_SalesPrice separately. - 3. Keep the exact Suggested retail price label and the actual help text The factor that is used to calculate the sales price visible as a source ambiguity; do not infer currency, percentage semantics, contribution-ratio alias or a calculation formula. - 4. Return actual values and complete matched scope, or exact missing/ambiguous/different identity; leave configuration unchanged without New, reference application, Save, OK, generation or activation.  ### Named header and supported entry source  Operation key: `source:d6689987c58259v0:createcandidate`  Expected result: An exact vendor/category-specific setup with suggested and actual fields distinguished, not a price-point group membership, live product price change or successful catalog import.  - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Actual New exposes required lookup-backed FSHVendorSalesPricePointSetup_VendAccount and a readonly lookup-backed FSHVendorSalesPricePointSetup_RetailCategoryId wrapper; its child Name is not a raw setter. - 3. The independent exact category lookup returned the same invalid/inactive-hierarchy error on this form. Preserve its own response; do not reuse the margin form's response as this form's proof.

#### Inspect Retail and Commerce > Pricing and discounts > Price simulator (40.20.050.850.150)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Commerce
- Menu path: Retail and Commerce > Pricing and discounts > Price simulator
- Menu item: &mi=Display:RetailPriceSimulatorV2
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Read-only inspection of Retail and Commerce > Pricing and discounts > Price simulator through &mi=Display:RetailPriceSimulatorV2. Commerce price-group/price-point/rounding/vendor pricing setup or saved simulation definition; no pricing calculation/application. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `40.20.050.850.150.100` Read Retail and Commerce > Pricing and discounts > Price simulator — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Open only `&mi=Display:RetailPriceSimulatorV2` in the explicit authorized company/context; do not substitute a sibling shared-form menu. - 2. Exact RetailPriceSimulatorV2 -> actual RetailPricingSimulatorV2/Price simulator. Grid PricingSimulatorSalesTransaction_SimulationName/_Description filterable. Detail SimulationName1 Input IsRequired=true; Description1 separate. Empty list, no named simulation created. - 3. General tab readonly typed PricingSimulatorSalesTransaction_RetailChannelTable wrapper with nested OMOperatingUnit_Name, DateTime ..._ChannelDateTime and EnableDiagnostics checkbox. Observed timestamp is capture context, NOT required customer default. - 4. Actually expanded PricingSimulatorSalesTransSummaryTabPage exposes readonly Real ..._LineItemCount, ..._TransactionTotal(Subtotal), ..._TotalDiscount, ..._TotalMargin(Total margin percent). All0.00 in empty context are NOT calculated successful results; LineItemCount is actually Real, not a fabricated integer setter. - 5. Compare only explicitly requested values on the same uniquely identified context. If no supported key/selected parent exists, report source visibility/entry limitation without selecting an arbitrary row or treating empty children as negative membership. - 6. Leave configuration unchanged. No New/set/lookup/filter/mark/Save/Validate/Activate/application/simulation/calculation/number request or downstream execution belongs to this source continuation.

### Create quantity discounts in Dynamics 365 Commerce (40.20.050.860)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Pricing and discounts > Quantity discounts
- Menu item: GUPDiscountMultibuy
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

#### Create quantity discounts (40.20.050.860.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Pricing and discounts > Quantity discounts
- Menu item: GUPDiscountMultibuy
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

System process for create quantity discounts, grounded in the GUPDiscountMultibuy form.

Test cases:

- `40.20.050.860.100.100` Create a quantity discount — Test case: create a quantity discount.
- `40.20.050.860.100.200` Assign the quantity discount to price groups — Test case: assign the quantity discount to price groups.

#### Create and maintain quantity discount in Dynamics 365 Supply Chain Management (40.20.050.860.210)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Supply Chain Management
- Menu path: Retail and Commerce > Pricing and discounts > Quantity discounts
- Menu item: RetailDiscountMultibuy
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Use the cached Quantity discounts page to create, review, and maintain quantity discount setup for Supply Chain Management. Ask which business policy owns this setup, which values users must standardize, who can approve changes, and how downstream channels or transactions consume the configured value. Listen for duplicate manual lists, unclear ownership, inconsistent descriptions, missing tax or posting context, or values that are changed directly in production without review.

Test cases:

- `40.20.050.860.210.100` Create quantity discount — Prerequisite: open Quantity discounts from the captured menu path and use one concrete objective: Create quantity discount. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.860.210.200` View quantity discount — Prerequisite: open Quantity discounts from the captured menu path and use one concrete objective: View quantity discount. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.860.210.300` Update quantity discount — Prerequisite: open Quantity discounts from the captured menu path and use one concrete objective: Update quantity discount. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.860.210.400` Price groups — Prerequisite: open Quantity discounts from the captured menu path and use one concrete objective: Price groups. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.860.210.500` Validation logs — Prerequisite: open Quantity discounts from the captured menu path and use one concrete objective: Validation logs. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.050.860.210.600` Copy — Prerequisite: open Quantity discounts from the captured menu path and use one concrete objective: Copy. Stay within cached profile controls and stop at any uninspected dialog boundary.

### Setup discount lists in Dynamics 365 Commerce (40.20.050.870)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Pricing and discounts > Discounts
- Menu item: GUPDiscountOffer
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates
- References: https://learn.microsoft.com/dynamics365/commerce/define-channel-specific-discounts; https://learn.microsoft.com/dynamics365/commerce/price-adjustments-discounts; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-margin-discount-pricing-rules; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-margin-price-adjustments

#### Set up discount lists (40.20.050.870.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Pricing and discounts > Discounts
- Menu item: GUPDiscountOffer
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates
- References: https://learn.microsoft.com/dynamics365/commerce/define-channel-specific-discounts; https://learn.microsoft.com/dynamics365/commerce/price-adjustments-discounts; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-margin-discount-pricing-rules; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-margin-price-adjustments

System process for set up discount lists, grounded in the GUPDiscountOffer form.

Test cases:

- `40.20.050.870.100.100` Create a discount with line items — Test case: create a discount with line items.

### Create threshold discounts in Dynamics 365 Commerce (40.20.050.880)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Pricing and discounts > Threshold discounts
- Menu item: GUPDiscountThreshold
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

#### Create threshold discounts (40.20.050.880.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Pricing and discounts > Threshold discounts
- Menu item: GUPDiscountThreshold
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

System process for create threshold discounts, grounded in the GUPDiscountThreshold form.

Test cases:

- `40.20.050.880.100.100` Create a threshold discount — Test case: create a threshold discount.
- `40.20.050.880.100.200` Assign the threshold discount to price groups — Test case: assign the threshold discount to price groups.

#### Inspect Retail and Commerce > Pricing and discounts > Shipping discounts (40.20.050.880.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Commerce
- Menu path: Retail and Commerce > Pricing and discounts > Shipping discounts
- Menu item: &mi=Display:RetailShippingThresholdDiscounts
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Read-only inspection of Retail and Commerce > Pricing and discounts > Shipping discounts through &mi=Display:RetailShippingThresholdDiscounts. Exact threshold or shipping-threshold discount context kept distinct, no activation or application. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `40.20.050.880.110.100` Read Retail and Commerce > Pricing and discounts > Shipping discounts — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Open only `&mi=Display:RetailShippingThresholdDiscounts` in the explicit authorized company/context; do not substitute a sibling shared-form menu. - 2. RetailShippingThresholdDiscounts -> RetailPeriodicDiscount/Shipping discounts. Grid RetailPeriodicDiscount_OfferId/_Name/_PeriodicDiscountType; preserve shipping context, not general Threshold-discount alias. - 3. General contains ONLY Link Currency_CurrencyCode/PeriodicDiscount_OfferLedgerDimension/DeliveryModeId. No delivered numeric threshold/rate/quantity editor or override-priority controls in this returned context. NewAllDiscountsButton child ShippingThresholdDiscounts observed NOT invoked. - 4. Compare only explicitly requested values on the same uniquely identified context. If no supported key/selected parent exists, report source visibility/entry limitation without selecting an arbitrary row or treating empty children as negative membership. - 5. Leave configuration unchanged. No New/set/lookup/filter/mark/Save/Validate/Activate/application/simulation/calculation/number request or downstream execution belongs to this source continuation.

#### Inspect Retail and Commerce > Pricing and discounts > Threshold discounts (40.20.050.880.120)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Commerce
- Menu path: Retail and Commerce > Pricing and discounts > Threshold discounts
- Menu item: &mi=Display:RetailDiscountThreshold
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Read-only inspection of Retail and Commerce > Pricing and discounts > Threshold discounts through &mi=Display:RetailDiscountThreshold. Exact threshold or shipping-threshold discount context kept distinct, no activation or application. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `40.20.050.880.120.100` Read Retail and Commerce > Pricing and discounts > Threshold discounts — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Open only `&mi=Display:RetailDiscountThreshold` in the explicit authorized company/context; do not substitute a sibling shared-form menu. - 2. Exact RetailDiscountThreshold -> RetailPeriodicDiscount/Threshold discounts. Grid RetailPeriodicDiscount_OfferId/_Name/_PeriodicDiscountType filterable; keep separate from absent GUPDiscountThreshold and Shipping-discount context. - 3. General Link-only Currency_CurrencyCode/PeriodicDiscount_OfferLedgerDimension; OverridePriorityCheckBox/EffectivePriorityNumber. NewAllDiscountsButton child ThresholdDiscount observed only. No numeric threshold/discount benefit/tiers exposed at empty entry. - 4. Compare only explicitly requested values on the same uniquely identified context. If no supported key/selected parent exists, report source visibility/entry limitation without selecting an arbitrary row or treating empty children as negative membership. - 5. Leave configuration unchanged. No New/set/lookup/filter/mark/Save/Validate/Activate/application/simulation/calculation/number request or downstream execution belongs to this source continuation.

### Create trade agreement with line discounts in Dynamics 365 Supply Chain Management (40.20.050.890)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

#### Create trade agreement with line discounts (40.20.050.890.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

System process for create trade agreement with line discounts, grounded in the PriceDiscAdmTable_Sales form.

Test cases:

- `40.20.050.890.100.100` Create and configure the record — Test case: create and configure the record.
- `40.20.050.890.100.200` Use Lines — Test case: use lines.
- `40.20.050.890.100.300` Use Post — Test case: use post.
- `40.20.050.890.100.400` Delete the record — Test case: delete the record.

#### Create and configure trade agreement journal in Dynamics 365 Finance (40.20.050.890.810)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Pricing management
- Products: Supply Chain Management
- Menu path: Pricing management > During-sales pricing > Sales trade agreement price > Trade agreement journals
- Menu item: GUPPriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Use the captured Trade agreement journals surface to create and configure trade agreement journal in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `40.20.050.890.810.100` Create trade agreement journal — Prerequisite: open the cached Trade agreement journals page and perform one profile-supported objective: Create trade agreement journal. Do not infer continuation beyond captured controls.
- `40.20.050.890.810.200` View trade agreement journal — Prerequisite: open the cached Trade agreement journals page and perform one profile-supported objective: View trade agreement journal. Do not infer continuation beyond captured controls.
- `40.20.050.890.810.300` Lines — Prerequisite: open the cached Trade agreement journals page and perform one profile-supported objective: Lines. Do not infer continuation beyond captured controls.
- `40.20.050.890.810.400` Delete trade agreement journal — Prerequisite: open the cached Trade agreement journals page and perform one profile-supported objective: Delete trade agreement journal. Do not infer continuation beyond captured controls.

### Create trade agreement with  multiline discounts in Dynamics 365 Supply Chain Management (40.20.050.900)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

#### Create trade agreement with  multiline discounts (40.20.050.900.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

System process for create trade agreement with  multiline discounts, grounded in the PriceDiscAdmTable_Sales form.

Test cases:

- `40.20.050.900.100.100` Create and configure the record — Test case: create and configure the record.
- `40.20.050.900.100.200` Use Lines — Test case: use lines.
- `40.20.050.900.100.300` Use Post — Test case: use post.
- `40.20.050.900.100.400` Delete the record — Test case: delete the record.

### Create trade agreement with total discounts in Dynamics 365 Supply Chain Management (40.20.050.910)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

#### Create trade agreement with total discounts (40.20.050.910.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

System process for create trade agreement with total discounts, grounded in the PriceDiscAdmTable_Sales form.

Test cases:

- `40.20.050.910.100.100` Create and configure the record — Test case: create and configure the record.
- `40.20.050.910.100.200` Use Lines — Test case: use lines.
- `40.20.050.910.100.300` Use Post — Test case: use post.
- `40.20.050.910.100.400` Delete the record — Test case: delete the record.

## Design bills of materials (40.20.080.000)

- Work item type: Process
- Type: Master data
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 2.3.1.8.1 Design for manufacturing
- Functional area: Business process catalog > Design to retire

This process entails creating BOMs that define the components and quantities required to manufacture a product. Dynamics 365 finance and operations apps supports BOM creation, versioning, and integration with production processes.

### Combine two or more products to create a bundle in Dynamics 365 Commerce (40.20.080.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Commerce
- Functional area: Functional areas > Operations > Item management

In base Dynamics 365 finance and operations apps, bundling in Commerce allows multiple products to be sold together as a single package, often for promotional or convenience purposes. This is typically used in retail scenarios to offer grouped products at a set price or with special incentives.

### Combine two or more products to assemble a kit in Dynamics 365 Supply Chain Management (40.20.080.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Supply Chain Management
- Menu path: Retail and Commerce > Products and categories > Kit orders
- Menu item: RetailKitAssembleKit
- Functional area: Functional areas > Operations > Item management

In Dynamics 365 Supply Chain Management, assembling a kit involves grouping components or products to create a ready-to-use set, which can be managed as a single item for sales or inventory purposes. Kits are often used for field operations or manufacturing where a predefined set of items is required.

#### Combine two or more products to assemble a kit (40.20.080.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Supply Chain Management
- Menu path: Retail and Commerce > Products and categories > Kit orders
- Menu item: RetailKitAssembleKit
- Functional area: Functional areas > Operations > Item management

System process for combine two or more products to assemble a kit, grounded in the RetailKitAssembleKit form.

Test cases:

- `40.20.080.200.100.100` Create and configure the record — Test case: create and configure the record.

#### Create and maintain warranty setting in Dynamics 365 Supply Chain Management (40.20.080.200.210)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Supply Chain Management
- Menu path: Retail and Commerce > Products and categories > Warranty > Warranty settings
- Menu item: RetailWarrantySettings
- Functional area: Functional areas > Operations > Item management

Use the cached Warranty settings page to create, review, and maintain warranty setting setup for Supply Chain Management. Ask which business policy owns this setup, which values users must standardize, who can approve changes, and how downstream channels or transactions consume the configured value. Listen for duplicate manual lists, unclear ownership, inconsistent descriptions, missing tax or posting context, or values that are changed directly in production without review.

Test cases:

- `40.20.080.200.210.100` View warranty setting — Prerequisite: open Warranty settings from the captured menu path and use one concrete objective: View warranty setting. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.080.200.210.200` Update warranty setting — Prerequisite: open Warranty settings from the captured menu path and use one concrete objective: Update warranty setting. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.080.200.210.300` Refresh channel list — Prerequisite: open Warranty settings from the captured menu path and use one concrete objective: Refresh channel list. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.080.200.210.400` Prompt for warranty — Prerequisite: open Warranty settings from the captured menu path and use one concrete objective: Prompt for warranty. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.080.200.210.500` Enable all — Prerequisite: open Warranty settings from the captured menu path and use one concrete objective: Enable all. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.20.080.200.210.600` Disable all — Prerequisite: open Warranty settings from the captured menu path and use one concrete objective: Disable all. Stay within cached profile controls and stop at any uninspected dialog boundary.

### Maintain multilevel bills of materials in Dynamics 365 Supply Chain Management (40.20.080.300)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Bills of materials and formulas > Bills of materials
- Menu item: BOMTable
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/scrap-calculations; https://learn.microsoft.com/dynamics365/supply-chain/pim/dimension-based-product-configuration; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-bill-materials-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-configuration-rules; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/define-configuration-route; https://learn.microsoft.com/dynamics365/supply-chain/production-control/batch-balancing; https://learn.microsoft.com/dynamics365/supply-chain/production-control/bill-of-material-bom; https://learn.microsoft.com/dynamics365/supply-chain/production-control/consumption; https://learn.microsoft.com/dynamics365/supply-chain/production-control/reserve-same-batch-production-order; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-formula-copying-existing-formula

Multilevel BOMs in Dynamics 365 finance and operations apps allow for complex assemblies where finished goods are composed of subassemblies, which themselves may have their own BOMs. This supports manufacturing processes with layered components and enables tracking of costs and inventory across multiple levels.

#### Maintain multilevel bills of materials (40.20.080.300.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Bills of materials and formulas > Bills of materials
- Menu item: BOMTable
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/scrap-calculations; https://learn.microsoft.com/dynamics365/supply-chain/pim/dimension-based-product-configuration; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-bill-materials-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-configuration-rules; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/define-configuration-route; https://learn.microsoft.com/dynamics365/supply-chain/production-control/batch-balancing; https://learn.microsoft.com/dynamics365/supply-chain/production-control/bill-of-material-bom; https://learn.microsoft.com/dynamics365/supply-chain/production-control/consumption; https://learn.microsoft.com/dynamics365/supply-chain/production-control/reserve-same-batch-production-order; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-formula-copying-existing-formula

System process for maintain multilevel bills of materials, grounded in the BOMTable form.

Test cases:

- `40.20.080.300.100.100` Create and configure the record — Test case: create and configure the record.
- `40.20.080.300.100.200` Use Designer — Test case: use designer.
- `40.20.080.300.100.300` Use Copy — Test case: use copy.
- `40.20.080.300.100.400` Delete the record — Test case: delete the record.

### Maintain multilevel BOM in Dynamics 365 Business Central (40.20.080.301)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Item management > Engineering

A multilevel BOM contains several subassemblies, each of which can also be a single-level BOMs.

### Maintain single level bills of materials in Dynamics 365 Supply Chain Management (40.20.080.400)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Bills of materials and formulas > Bills of materials
- Menu item: BOMTable
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/scrap-calculations; https://learn.microsoft.com/dynamics365/supply-chain/pim/dimension-based-product-configuration; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-bill-materials-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-configuration-rules; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/define-configuration-route; https://learn.microsoft.com/dynamics365/supply-chain/production-control/batch-balancing; https://learn.microsoft.com/dynamics365/supply-chain/production-control/bill-of-material-bom; https://learn.microsoft.com/dynamics365/supply-chain/production-control/consumption; https://learn.microsoft.com/dynamics365/supply-chain/production-control/reserve-same-batch-production-order; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-formula-copying-existing-formula

Single level BOMs represent assemblies where all components are listed directly under the finished product, without subassemblies. This is suitable for simpler manufacturing or assembly processes.

#### Create a bill of materials (40.20.080.400.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Bills of materials and formulas > Bills of materials
- Menu item: BOMTable
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/scrap-calculations; https://learn.microsoft.com/dynamics365/supply-chain/pim/dimension-based-product-configuration; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-bill-materials-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-configuration-rules; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/define-configuration-route; https://learn.microsoft.com/dynamics365/supply-chain/production-control/batch-balancing; https://learn.microsoft.com/dynamics365/supply-chain/production-control/bill-of-material-bom; https://learn.microsoft.com/dynamics365/supply-chain/production-control/consumption; https://learn.microsoft.com/dynamics365/supply-chain/production-control/reserve-same-batch-production-order; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-formula-copying-existing-formula

System process derived from the BOMTable form: create a bill of materials.

Test cases:

- `40.20.080.400.100.100` Create a bill of materials — Test case: create a bill of materials.
- `40.20.080.400.100.200` Delete a bill of materials — Test case: delete a bill of materials.

#### Add components in the BOM designer (40.20.080.400.200)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Bills of materials and formulas > Bills of materials
- Menu item: BOMTable
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/scrap-calculations; https://learn.microsoft.com/dynamics365/supply-chain/pim/dimension-based-product-configuration; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-bill-materials-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-configuration-rules; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/define-configuration-route; https://learn.microsoft.com/dynamics365/supply-chain/production-control/batch-balancing; https://learn.microsoft.com/dynamics365/supply-chain/production-control/bill-of-material-bom; https://learn.microsoft.com/dynamics365/supply-chain/production-control/consumption; https://learn.microsoft.com/dynamics365/supply-chain/production-control/reserve-same-batch-production-order; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-formula-copying-existing-formula

System process derived from the BOMTable form: add components in the bom designer.

Test cases:

- `40.20.080.400.200.100` Add a component line — Test case: add a component line.

#### Validate a bill of materials (40.20.080.400.300)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Bills of materials and formulas > Bills of materials
- Menu item: BOMTable
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/scrap-calculations; https://learn.microsoft.com/dynamics365/supply-chain/pim/dimension-based-product-configuration; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-bill-materials-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-configuration-rules; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/define-configuration-route; https://learn.microsoft.com/dynamics365/supply-chain/production-control/batch-balancing; https://learn.microsoft.com/dynamics365/supply-chain/production-control/bill-of-material-bom; https://learn.microsoft.com/dynamics365/supply-chain/production-control/consumption; https://learn.microsoft.com/dynamics365/supply-chain/production-control/reserve-same-batch-production-order; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-formula-copying-existing-formula

System process derived from the BOMTable form: validate a bill of materials.

Test cases:

- `40.20.080.400.300.100` Check the BOM — Test case: check the bom.

#### Create and maintain bulk item conversion in Dynamics 365 Supply Chain Management (40.20.080.400.510)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Bills of materials and formulas > Bulk item conversation
- Menu item: PmfBulkItemConv
- Functional area: Functional areas > Operations > Item management

Use the captured Bulk item conversion surface to maintain bulk item conversion configuration within Product information management. The profile confirms the menu route, visible command buttons, grid columns, and any captured tabs; steps stop where dialogs or confirmations were not inspected.

Test cases:

- `40.20.080.400.510.100` Create bulk item conversion — Prerequisite: open the cached Bulk item conversion profile evidence and use only the captured controls. Verify one concrete objective: create bulk item conversion; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.080.400.510.200` Update bulk item conversion — Prerequisite: open the cached Bulk item conversion profile evidence and use only the captured controls. Verify one concrete objective: update bulk item conversion; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.080.400.510.300` View bulk item conversion — Prerequisite: open the cached Bulk item conversion profile evidence and use only the captured controls. Verify one concrete objective: view bulk item conversion; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.080.400.510.400` Delete bulk item conversion — Prerequisite: open the cached Bulk item conversion profile evidence and use only the captured controls. Verify one concrete objective: delete bulk item conversion; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `40.20.080.400.510.500` Open calculator for units for bulk item conversion — Prerequisite: open the cached Bulk item conversion profile evidence and use only the captured controls. Verify one concrete objective: open calculator for units for bulk item conversion; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.

### Maintain single level BOM in Dynamics 365 Business Central (40.20.080.401)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Item management > Engineering

A single-level BOM represents one level of an assembly and does not include any lower-level subassemblies.

### Maintain site specific bills of materials in Dynamics 365 Supply Chain Management (40.20.080.500)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Bills of materials and formulas > Bills of materials
- Menu item: BOMTable
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/scrap-calculations; https://learn.microsoft.com/dynamics365/supply-chain/pim/dimension-based-product-configuration; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-bill-materials-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-configuration-rules; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/define-configuration-route; https://learn.microsoft.com/dynamics365/supply-chain/production-control/batch-balancing; https://learn.microsoft.com/dynamics365/supply-chain/production-control/bill-of-material-bom; https://learn.microsoft.com/dynamics365/supply-chain/production-control/consumption; https://learn.microsoft.com/dynamics365/supply-chain/production-control/reserve-same-batch-production-order; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-formula-copying-existing-formula

Site-specific BOMs allow organizations to tailor the components and structure of a BOM based on the manufacturing or assembly location, accommodating local variations in materials, processes, or regulations.

#### Maintain site specific bills of materials (40.20.080.500.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Bills of materials and formulas > Bills of materials
- Menu item: BOMTable
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/scrap-calculations; https://learn.microsoft.com/dynamics365/supply-chain/pim/dimension-based-product-configuration; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-bill-materials-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-configuration-rules; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/define-configuration-route; https://learn.microsoft.com/dynamics365/supply-chain/production-control/batch-balancing; https://learn.microsoft.com/dynamics365/supply-chain/production-control/bill-of-material-bom; https://learn.microsoft.com/dynamics365/supply-chain/production-control/consumption; https://learn.microsoft.com/dynamics365/supply-chain/production-control/reserve-same-batch-production-order; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-formula-copying-existing-formula

System process for maintain site specific bills of materials, grounded in the BOMTable form.

Test cases:

- `40.20.080.500.100.100` Create and configure the record — Test case: create and configure the record.
- `40.20.080.500.100.200` Use Designer — Test case: use designer.
- `40.20.080.500.100.300` Use Copy — Test case: use copy.
- `40.20.080.500.100.400` Delete the record — Test case: delete the record.

## Design formulas (40.20.090.000)

- Work item type: Process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 2.3.1.8.1 Design for manufacturing
- Functional area: Business process catalog > Design to retire

### Create formulas with by-products in Dynamics 365 Supply Chain Management (40.20.090.100)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Bills of materials and formulas > Formulas
- Menu item: PmfFormulaTable
- Functional area: Functional areas > Operations > Item management > Engineering

#### Create a formula with by-products (40.20.090.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Bills of materials and formulas > Formulas
- Menu item: PmfFormulaTable
- Functional area: Functional areas > Operations > Item management > Engineering

System process for create a formula with by-products, grounded in the PmfFormulaTable form.

Test cases:

- `40.20.090.100.100.100` Create a formula — Test case: create a formula.
- `40.20.090.100.100.200` Add by-product lines in the designer — Test case: add by-product lines in the designer.
- `40.20.090.100.100.300` Approve the formula — Test case: approve the formula.

### Create formulas with co-products in Dynamics 365 Supply Chain Management (40.20.090.200)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Bills of materials and formulas > Formulas
- Menu item: PmfFormulaTable
- Functional area: Functional areas > Operations > Item management > Engineering

#### Create a formula with co-products (40.20.090.200.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Bills of materials and formulas > Formulas
- Menu item: PmfFormulaTable
- Functional area: Functional areas > Operations > Item management > Engineering

System process for create a formula with co-products, grounded in the PmfFormulaTable form.

Test cases:

- `40.20.090.200.100.100` Create a formula — Test case: create a formula.
- `40.20.090.200.100.200` Add co-product lines in the designer — Test case: add co-product lines in the designer.
- `40.20.090.200.100.300` Check the formula — Test case: check the formula.

### Maintain multilevel formulas in Dynamics 365 Supply Chain Management (40.20.090.300)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Bills of materials and formulas > Formulas
- Menu item: PmfFormulaTable
- Functional area: Functional areas > Operations > Item management > Engineering

#### Maintain a multilevel formula (40.20.090.300.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Bills of materials and formulas > Formulas
- Menu item: PmfFormulaTable
- Functional area: Functional areas > Operations > Item management > Engineering

System process for maintain a multilevel formula, grounded in the PmfFormulaTable form.

Test cases:

- `40.20.090.300.100.100` Add a sub-formula component — Test case: add a sub-formula component.
- `40.20.090.300.100.200` Check the multilevel formula — Test case: check the multilevel formula.

### Maintain single level formulas in Dynamics 365 Supply Chain Management (40.20.090.400)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Bills of materials and formulas > Formulas
- Menu item: PmfFormulaTable
- Functional area: Functional areas > Operations > Item management > Engineering

#### Maintain a single-level formula (40.20.090.400.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Bills of materials and formulas > Formulas
- Menu item: PmfFormulaTable
- Functional area: Functional areas > Operations > Item management > Engineering

System process for maintain a single-level formula, grounded in the PmfFormulaTable form.

Test cases:

- `40.20.090.400.100.100` Add component lines in the designer — Test case: add component lines in the designer.
- `40.20.090.400.100.200` Check the formula — Test case: check the formula.

### Maintain site specific formulas in Dynamics 365 Supply Chain Management (40.20.090.500)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Bills of materials and formulas > Formulas
- Menu item: PmfFormulaTable
- Functional area: Functional areas > Operations > Item management > Engineering

#### Maintain a site-specific formula (40.20.090.500.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Bills of materials and formulas > Formulas
- Menu item: PmfFormulaTable
- Functional area: Functional areas > Operations > Item management > Engineering

System process for maintain a site-specific formula, grounded in the PmfFormulaTable form.

Test cases:

- `40.20.090.500.100.100` Create a site-specific formula — Test case: create a site-specific formula.
- `40.20.090.500.100.200` Copy a formula to another site — Test case: copy a formula to another site.

### Maintain work instructions on formula for batch production record in Dynamics 365 Supply Chain Management (40.20.090.600)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Bills of materials and formulas > Formulas
- Menu item: PmfFormulaTable
- Functional area: Functional areas > Operations > Production > Manufacturing quality

#### Maintain work instructions on a formula (40.20.090.600.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Bills of materials and formulas > Formulas
- Menu item: PmfFormulaTable
- Functional area: Functional areas > Operations > Production > Manufacturing quality

System process for maintain work instructions on a formula, grounded in the PmfFormulaTable form.

Test cases:

- `40.20.090.600.100.100` Add work instructions to the formula — Test case: add work instructions to the formula.

## Market test new products (40.20.110.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 2.3.2 Test market for new or revised products and services
- Functional area: Business process catalog > Design to retire

Market testing involves piloting new products with select customers or regions to gather feedback before full launch. Dynamics 365 finance and operations apps does not directly manage market testing but can track limited releases and feedback.

### Prepare for launch and distribution of new products in Dynamics 365 Supply Chain Management (40.20.110.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Item management

## Launch new products (40.20.115.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 2.3.3.5 Validate launch procedures
- Functional area: Business process catalog > Design to retire

Launching new products includes making them available for sale, updating catalogs, and communicating availability to stakeholders. Dynamics 365 finance and operations apps supports product release, catalog updates, and integration with sales and inventory.

### Create concept and sample products in Dynamics 365 Supply Chain Management (40.20.115.100)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

This scenario refers to the process of taking a prototype or sample product and converting it into a standard item within Dynamics 365, including assigning finalized product numbers, BOMs, and making it available for broader production or sale.

#### Create concept and sample products (40.20.115.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

System process for create concept and sample products, grounded in the EcoResProductListPage form.

Test cases:

- `40.20.115.100.100.100` Create and configure the record — Test case: create and configure the record.
- `40.20.115.100.100.200` Use Release products — Test case: use release products.
- `40.20.115.100.100.300` Use Product attributes — Test case: use product attributes.
- `40.20.115.100.100.400` Delete the record — Test case: delete the record.

### Convert prototype and sample products in Dynamics 365 Supply Chain Management (40.20.115.200)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

Routing new or modified product designs through an approval workflow, ensuring that engineering, quality, and management sign off before production begins.

#### Convert prototype and sample products (40.20.115.200.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

System process for convert prototype and sample products, grounded in the EcoResProductListPage form.

Test cases:

- `40.20.115.200.100.100` Create and configure the record — Test case: create and configure the record.
- `40.20.115.200.100.200` Use Release products — Test case: use release products.
- `40.20.115.200.100.300` Use Product attributes — Test case: use product attributes.
- `40.20.115.200.100.400` Delete the record — Test case: delete the record.

### Secure approval for manufacturing designs in Dynamics 365 Supply Chain Management (40.20.115.300)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Item management > Engineering

This scenario covers the formal review and approval of manufacturing process steps, such as routings, work instructions, and quality plans, before they are adopted for production in Dynamics 365.

### Secure approval for manufacturing processes in Dynamics 365 Supply Chain Management (40.20.115.400)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Item management > Engineering

### Release products to market in Dynamics 365 Supply Chain Management (40.20.115.500)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

This scenario involves setting up preliminary product records for prototypes or samples, allowing organizations to track early-stage designs, test configurations, and manage limited production runs before full release.

#### Release a product to market (40.20.115.500.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

System process derived from the EcoResProductListPage form: release a product to market.

Test cases:

- `40.20.115.500.100.100` Release the product to legal entities — Test case: release the product to legal entities.
- `40.20.115.500.100.200` Confirm released product setup — Test case: confirm released product setup.

#### Set the product lifecycle state to active (40.20.115.500.200)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > All products and product masters
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

System process derived from the EcoResProductListPage form: set the product lifecycle state to active.

Test cases:

- `40.20.115.500.200.100` Update the product lifecycle state — Test case: update the product lifecycle state.
