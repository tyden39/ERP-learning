# Manage service offerings (30.25.000.000)

End-to-end process: **Concept to market** (30.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Business process catalog > Concept to market

Oversee the delivery and quality of service offerings by coordinating resources, monitoring performance, and ensuring customer satisfaction through continuous improvement and effective management practices.


## Develop new services (30.25.100.000)

- Work item type: Process
- Type: Master data
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Business process catalog > Concept to market

### Create services in Dynamics 365 Field Service (30.25.100.100)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Item management

Identify and categorize service lines based on market demand and company capabilities

### Create service products in Dynamics 365 customer engagement apps (30.25.100.200)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Operations > Item management

Establish policies for service delivery, quality standards, and compliance requirements

### Create services for Service Management in Dynamics 365 Supply Chain Management (30.25.100.300)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Service management > Common > Service objects
- Menu item: SMAServiceObjectTable
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/service-management/attach-inventory-items-service-objects; https://learn.microsoft.com/dynamics365/supply-chain/service-management/attach-templates-service-objects; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-objects; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-objects

Specify various types of services offered, including their features and target customer segments

#### Set up service management services (Create services for Service Management in Dynamics 365 Supply Chain Management) (30.25.100.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Service management > Common > Service objects
- Menu item: SMAServiceObjectTable
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/service-management/attach-inventory-items-service-objects; https://learn.microsoft.com/dynamics365/supply-chain/service-management/attach-templates-service-objects; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-objects; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-objects

On the Service objects page, perform the work that backs "Create services for Service Management in Dynamics 365 Supply Chain Management".

Test cases:

- `30.25.100.300.100.100` Create a Service objects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `30.25.100.300.100.200` View a Service objects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `30.25.100.300.100.300` Update a Service objects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `30.25.100.300.100.400` Delete a Service objects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Create service products in Dynamics 365 Supply Chain Management (30.25.100.400)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Product information management > Products > Released products
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

Structure and document the services in a way that aligns with the strategic goals and operational capabilities

#### Create service products (Create service products in Dynamics 365 Supply Chain Management) (30.25.100.400.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Product information management > Products > Released products
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

On the Products page, perform the work that backs "Create service products in Dynamics 365 Supply Chain Management".

Test cases:

- `30.25.100.400.100.200` View a Products record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Create service items in Dynamics 365 Business Central (30.25.100.500)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Item management

Structure and document the services in a way that aligns with the strategic goals and operational capabilities

### Create items with a type of Service in Dynamics 365 Business Central (30.25.100.505)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Item management

### Copy services in Dynamics 365 Business Central (30.25.100.510)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Item management

## Manage service pricing (30.25.200.000)

- Work item type: Process
- Type: Master data
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Business process catalog > Concept to market

### Use price lists to manage service pricing in Dynamics 365 customer engagement apps (30.25.200.100)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

### Use trade agreements to manage service pricing in Microsoft Dynamics 365 Supply Chain Management (30.25.200.200)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Sales and marketing > Prices > Trade agreements
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

#### Maintain trade agreement price/discount journals (Use trade agreements to manage service pricing in Microsoft Dynamics 365 Supply Chain Management) (30.25.200.200.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Sales and marketing > Prices > Trade agreements
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

On the Trade agreement journals page, perform the work that backs "Use trade agreements to manage service pricing in Microsoft Dynamics 365 Supply Chain Management".

Test cases:

- `30.25.200.200.100.200` View a Trade agreement journals record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use purchase agreements to manage service pricing in Microsoft Dynamics 365 Supply Chain Management (30.25.200.300)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase agreements > Purchase agreements
- Menu item: PurchAgreementListPage
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates
- References: https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-commitments-public-sector; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-procurement-sourcing-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/accounts-payable-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/control-access-purchase-agreements-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/procurement/financial-tags-procurement; https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-agreements; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-purchase-agreement

#### Manage purchase agreements (Use purchase agreements to manage service pricing in Microsoft Dynamics 365 Supply Chain Management) (30.25.200.300.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase agreements > Purchase agreements
- Menu item: PurchAgreementListPage
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates
- References: https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-commitments-public-sector; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-procurement-sourcing-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/accounts-payable-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/control-access-purchase-agreements-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/procurement/financial-tags-procurement; https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-agreements; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-purchase-agreement

On the Purchase agreements page, perform the work that backs "Use purchase agreements to manage service pricing in Microsoft Dynamics 365 Supply Chain Management".

Test cases:

- `30.25.200.300.100.200` View a Purchase agreements record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use sales agreements to manage service pricing in Microsoft Dynamics 365 Supply Chain Management (30.25.200.400)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Sales and marketing > Prices > Trade agreements
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

#### Maintain trade agreement price/discount journals (Use sales agreements to manage service pricing in Microsoft Dynamics 365 Supply Chain Management) (30.25.200.400.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Sales and marketing > Prices > Trade agreements
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

On the Trade agreement journals page, perform the work that backs "Use sales agreements to manage service pricing in Microsoft Dynamics 365 Supply Chain Management".

Test cases:

- `30.25.200.400.100.200` View a Trade agreement journals record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure claim fee in Dynamics 365 Finance (30.25.200.400.610)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Pricing management
- Products: Supply Chain Management
- Menu path: Pricing management > During-sales pricing > Discount claims > Claim fee setup
- Menu item: GUPDiscountVendorClaimFee
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Use the captured Claim fee surface to create and configure claim fee in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `30.25.200.400.610.100` Create claim fee — Prerequisite: open the cached Claim fee page and perform one profile-supported objective: Create claim fee. Do not infer continuation beyond captured controls.
- `30.25.200.400.610.200` View claim fee — Prerequisite: open the cached Claim fee page and perform one profile-supported objective: View claim fee. Do not infer continuation beyond captured controls.
- `30.25.200.400.610.300` Delete claim fee — Prerequisite: open the cached Claim fee page and perform one profile-supported objective: Delete claim fee. Do not infer continuation beyond captured controls.

#### Create and configure margin component price adjustment in Dynamics 365 Finance (30.25.200.400.620)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Pricing management
- Products: Supply Chain Management
- Menu path: Pricing management > During-sales pricing > Price adjustments > Margin component price adjustments
- Menu item: GUPMarginComponentPriceAdjustments
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Use the captured Margin component price adjustments surface to create and configure margin component price adjustment in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `30.25.200.400.620.100` Create margin component price adjustment — Prerequisite: open the cached Margin component price adjustments page and perform one profile-supported objective: Create margin component price adjustment. Do not infer continuation beyond captured controls.
- `30.25.200.400.620.200` View margin component price adjustment — Prerequisite: open the cached Margin component price adjustments page and perform one profile-supported objective: View margin component price adjustment. Do not infer continuation beyond captured controls.
- `30.25.200.400.620.300` Price groups — Prerequisite: open the cached Margin component price adjustments page and perform one profile-supported objective: Price groups. Do not infer continuation beyond captured controls.
- `30.25.200.400.620.400` Validation logs — Prerequisite: open the cached Margin component price adjustments page and perform one profile-supported objective: Validation logs. Do not infer continuation beyond captured controls.
- `30.25.200.400.620.500` Copy — Prerequisite: open the cached Margin component price adjustments page and perform one profile-supported objective: Copy. Do not infer continuation beyond captured controls.

#### Create and configure all price group in Dynamics 365 Finance (30.25.200.400.630)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Pricing management
- Products: Supply Chain Management
- Menu path: Pricing management > During-sales pricing > Price groups > All price groups
- Menu item: GUPPriceGroupApplicability
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Use the captured All price groups surface to create and configure all price group in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `30.25.200.400.630.100` Create all price group — Prerequisite: open the cached All price groups page and perform one profile-supported objective: Create all price group. Do not infer continuation beyond captured controls.
- `30.25.200.400.630.200` View all price group — Prerequisite: open the cached All price groups page and perform one profile-supported objective: View all price group. Do not infer continuation beyond captured controls.
- `30.25.200.400.630.300` Delete all price group — Prerequisite: open the cached All price groups page and perform one profile-supported objective: Delete all price group. Do not infer continuation beyond captured controls.

#### Create and configure price simulator in Dynamics 365 Finance (30.25.200.400.640)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Pricing management
- Products: Supply Chain Management
- Menu path: Pricing management > During-sales pricing > Price simulator > Price simulator
- Menu item: GUPPricingSimulator
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Use the captured Price simulator surface to create and configure price simulator in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `30.25.200.400.640.100` Create price simulator — Prerequisite: open the cached Price simulator page and perform one profile-supported objective: Create price simulator. Do not infer continuation beyond captured controls.
- `30.25.200.400.640.200` View price simulator — Prerequisite: open the cached Price simulator page and perform one profile-supported objective: View price simulator. Do not infer continuation beyond captured controls.
- `30.25.200.400.640.300` Sales order attributes — Prerequisite: open the cached Price simulator page and perform one profile-supported objective: Sales order attributes. Do not infer continuation beyond captured controls.
- `30.25.200.400.640.400` Delete price simulator — Prerequisite: open the cached Price simulator page and perform one profile-supported objective: Delete price simulator. Do not infer continuation beyond captured controls.

#### Create and configure base price version in Dynamics 365 Finance (30.25.200.400.650)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Pricing management
- Products: Supply Chain Management
- Menu path: Pricing management > Pre-sales pricing > Base price versions
- Menu item: GUPBasePriceVersion
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Use the captured Base price version surface to create and configure base price version in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `30.25.200.400.650.100` Create base price version — Prerequisite: open the cached Base price version page and perform one profile-supported objective: Create base price version. Do not infer continuation beyond captured controls.
- `30.25.200.400.650.200` View base price version — Prerequisite: open the cached Base price version page and perform one profile-supported objective: View base price version. Do not infer continuation beyond captured controls.
- `30.25.200.400.650.300` Calculation — Prerequisite: open the cached Base price version page and perform one profile-supported objective: Calculation. Do not infer continuation beyond captured controls.
- `30.25.200.400.650.400` Copy — Prerequisite: open the cached Base price version page and perform one profile-supported objective: Copy. Do not infer continuation beyond captured controls.
- `30.25.200.400.650.500` Delete base price version — Prerequisite: open the cached Base price version page and perform one profile-supported objective: Delete base price version. Do not infer continuation beyond captured controls.

#### Create and configure vendor price term code in Dynamics 365 Finance (30.25.200.400.660)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Pricing management
- Products: Supply Chain Management
- Menu path: Pricing management > Pre-sales pricing > Vendor price term codes
- Menu item: GUPPriceTermTable
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Use the captured Vendor price term codes surface to create and configure vendor price term code in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `30.25.200.400.660.100` Create vendor price term code — Prerequisite: open the cached Vendor price term codes page and perform one profile-supported objective: Create vendor price term code. Do not infer continuation beyond captured controls.
- `30.25.200.400.660.200` View vendor price term code — Prerequisite: open the cached Vendor price term codes page and perform one profile-supported objective: View vendor price term code. Do not infer continuation beyond captured controls.
- `30.25.200.400.660.300` Delete vendor price term code — Prerequisite: open the cached Vendor price term codes page and perform one profile-supported objective: Delete vendor price term code. Do not infer continuation beyond captured controls.

### Use unified pricing engine to manage service pricing in Microsoft Dynamics 365 Supply Chain Management (30.25.200.500)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Sales and marketing > Prices > Trade agreements
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

#### Configure unified pricing via trade agreements (Use unified pricing engine to manage service pricing in Microsoft Dynamics 365 Supply Chain Management) (30.25.200.500.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Sales and marketing > Prices > Trade agreements
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

On the Trade agreement journals page, perform the work that backs "Use unified pricing engine to manage service pricing in Microsoft Dynamics 365 Supply Chain Management".

Test cases:

- `30.25.200.500.100.200` View a Trade agreement journals record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Maintain sales prices and discounts on service items in Dynamics 365 Business Central (30.25.200.600)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

### Create service item charges in Dynamics 365 Business Central (30.25.200.605)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

## Manage active services (30.25.300.000)

- Work item type: Process
- Type: Master data
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Business process catalog > Concept to market

### Maintain services in Dynamics 365 Field Service (30.25.300.100)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Item management

### Maintain service products in Dynamics 365 customer engagement apps (30.25.300.200)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Operations > Item management

### Maintain services for Service Management in Microsoft Dynamics 365 Supply Chain Management (30.25.300.300)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Service management > Common > Service objects
- Menu item: SMAServiceObjectTable
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/service-management/attach-inventory-items-service-objects; https://learn.microsoft.com/dynamics365/supply-chain/service-management/attach-templates-service-objects; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-objects; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-objects

#### Set up service management services (Maintain services for Service Management in Microsoft Dynamics 365 Supply Chain Management) (30.25.300.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Service management > Common > Service objects
- Menu item: SMAServiceObjectTable
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/service-management/attach-inventory-items-service-objects; https://learn.microsoft.com/dynamics365/supply-chain/service-management/attach-templates-service-objects; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-objects; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-objects

On the Service objects page, perform the work that backs "Maintain services for Service Management in Microsoft Dynamics 365 Supply Chain Management".

Test cases:

- `30.25.300.300.100.100` Create a Service objects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `30.25.300.300.100.200` View a Service objects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `30.25.300.300.100.300` Update a Service objects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `30.25.300.300.100.400` Delete a Service objects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Maintain service products in Microsoft Dynamics 365 Supply Chain Management (30.25.300.400)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Product information management > Products > Released products
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

#### Create service products (Maintain service products in Microsoft Dynamics 365 Supply Chain Management) (30.25.300.400.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Product information management > Products > Released products
- Menu item: EcoResProductListPage
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sales-marketing/prospect-to-cash; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-identifiers; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-predefined-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-product-number-nomenclature-product-variants_2016_11; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/release-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

On the Products page, perform the work that backs "Maintain service products in Microsoft Dynamics 365 Supply Chain Management".

Test cases:

- `30.25.300.400.100.200` View a Products record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Maintain services in Dynamics 365 Business Central (30.25.300.500)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Item management

## Retire services (30.25.400.000)

- Work item type: Process
- Type: Master data
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Business process catalog > Concept to market

Evaluate services to determine whether they should be retired, plan transition and communication

### Retire services in Dynamics 365 customer engagement apps (30.25.400.100)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Operations > Item management

### Retire services in Microsoft Dynamics 365 Finance apps (30.25.400.200)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Operations > Item management

### Block services in Dynamics 365 Business Central (30.25.400.300)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Item management
