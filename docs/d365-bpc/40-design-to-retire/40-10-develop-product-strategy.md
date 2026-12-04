# Develop product strategy (40.10.000.000)

End-to-end process: **Design to retire** (40.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Commerce; Microsoft 365 Copilot
- APQC: 2.1 Govern and manage product/service development program
- Functional area: Business process catalog > Design to retire
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/design-to-retire-define-product-catalog-strategy-overview

All organizations group and categorize or segment their products into logical grouping for various reasons. Dynamics 365 includes several capabilities that you can consider implementing together at the beginning of a project. The terms categorization, merchandising, and segmentation of products and services are all related concepts. Although all three terms are often used interchangeably, they do have distinct meanings and functions in the system as well. The following list outlines the differences:- Categorization refers to the process for grouping products or services based on shared characteristics.

- Segmentation refers to the process of dividing a market (of typically customers) into smaller groups (or segments) based on shared characteristics or interests.
- Merchandising refers to the process of presenting products or services in an appealing and attractive way to the customers.

It's important for an organization to consider carefully how it categorizes, segments, and merchandises the products and services it offers. During the implementation of a business solution, an organization often already has a way of doing this already. It's important to consider if the current mechanism for categorizing products and services meets all the business requirements, because the implementation of a new technology solution is often a good time to consider making a change. The organization might want to consider questions such as the following list:

- How do you drive downstream business processes and automation?
- How do you report and analyze your data including operational reporting and financial reporting?
- How has your business grown since the original mechanism of categorization, segmentation, or merchandising was developed?
- How do you anticipate your business will grow in the future?

The answers to these questions should help inform your process for defining the way you implement a technology solution to support the categorization of products and services. This business process area should always be considered early in a Dynamics 365 implementation project. Also consider the number of changes that might be happening to the data in this area as well. This can make integrations, data migration, and other aspects of your project more complex.

When an organization starts a Dynamics 365 implementation, it's important to carefully consider how you define the product lines in the system. This includes tasks like setting up item groups and product categories in Dynamics 365 Supply Chain Management and product families in Dynamics 365 Sales. The business process areas for categorizing either products or services also include the definition of product policies. We recommend that you group similar items together based on the expected behaviors they need in the system. This includes settings like item model groups, reservations, storage, and tracking dimensions, and more in Dynamics 365 Supply Chain Management.

Also, if your organization offers multiple types of products or services, you should define the rules and configurations for each type of product or service that you offer. For example, in the chemical or food and beverage industry, you might use catch weight items. In some industries, consigned inventory is common and requires more setup, configuration, and considerations. Similarly, the service industry has considerations to make for the services that they offer, including warranties, installation, and so on. Many organizations also charge extra fees or service charges for tangible items that are sold which might require more considerations. Dynamics 356 supports various flexible configurations to support many types of products, services, and extra fees and charges that might be charges to customers or imposed by suppliers.

Once you have a basic definition for organizing products or services, you can categorize and build hierarchical structures and catalogs or assortments for the downstream processes. Dynamics 365 Supply Chain Management and Commerce support multiple flexible hierarchies for procurement, sales, channel management, and more. In Dynamics 365 Sales, you can create hierarchies of products or services with product families. Dynamics 365 Commerce uses assortments to define product mix for a retail channel such as the call center, retail store, or online store. One or more assortments are then combined and assigned to a catalog for each retail channel. This process often uses product attributes that further describe the product. However, attributes can describe categories or retail channels as well, for example.

When you group common or similar items together into categories, you can more easily manage the attributes. Attributes serve an important function in merchandising and for customers to find products that meet their requirements. Attributes can be easily added at any time, but starting with a good baseline for your project to help you meet reporting requirements is critical to downstream analytics. With tools to mass update attribute values, you can easily manage the values at any time and adapt to the changing customer needs and supply chain.

With Dynamics 365 Customer Service, you can create and manage subjects to manage complex hierarchies that can represent products, brands, or types of issues that are reported by your customers, for example. With Dynamics 365 Customer Insights, segments help you organize customers into groups based on their buying habits and one common segment is typically related to the products customers purchase. However, organizations can define many segments based on many different attributes of the products that are purchased.


## Define product policies (40.10.010.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 2.1.1 Manage product and service portfolio
- Functional area: Business process catalog > Design to retire

### Define order entry cutoff policies in Dynamics 365 Supply Chain Management (40.10.010.010)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

Define order entry deadline groups and cutoff rules that govern when orders can be accepted for requested delivery dates in Dynamics 365 Supply Chain Management. This scenario treats order timing as a product policy rather than an inventory reservation rule.

#### Configure order entry deadlines by group and site in Dynamics 365 Supply Chain Management (40.10.010.010.010)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Distribution > Order entry deadline groups
- Menu item: &mi=Display:InventOrderEntryDeadlineTable
- Functional area: Functional areas > Customer experience > Sales execution > Order entry
- References: https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/order-entry-deadlines

Configure and maintain Inventory management > Setup > Distribution > Order entry deadline groups for the parent scenario.

Test cases:

- `40.10.010.010.010.100` Create an order entry deadline group — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `40.10.010.010.010.200` View an order entry deadline group — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `40.10.010.010.010.300` Delete an order entry deadline group — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Maintain order entry deadline group masters in Dynamics 365 Supply Chain Management (40.10.010.010.100)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Distribution > Order entry deadline groups
- Menu item: InventOrderEntryDeadlineGroup
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

Maintain reusable exact deadline-group identifiers and descriptions separately from site/weekday schedules and customer assignments. The retained profile establishes New and both fields, but not a Save/persistence interaction; durable creation remains a precise source hold. Review existing masters independently without using example identifiers or implicit company scope.

Test cases:

- `40.10.010.010.100.100` View an order entry deadline group master — Read only the exact existing deadline group master and its Description, independently of site/weekday schedules and customer assignments.
- `40.10.010.010.100.200` Enter a deadline group master up to the captured commit boundary — New and the two master fields are captured. Prepare only a genuinely new explicit group ID/Description; the captured profile has no Save. End before any guessed persistence command. This is not completed stored creation; required durable creation, schedules, customer assignments and before/after-cutoff business checks remain held.

#### Create and configure supplementary item - customer group in Dynamics 365 Finance (40.10.010.010.610)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Finance
- Menu path: Inventory and warehouse management> Setup> Supplementary item> Supplementary item - customer groups
- Menu item: SuppItemGroup_Cust
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

Use the captured Supplementary item - customer groups surface to create and configure supplementary item - customer group in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `40.10.010.010.610.100` Create supplementary item - customer group — Prerequisite: open the cached Supplementary item - customer groups page and perform one profile-supported objective: Create supplementary item - customer group. Do not infer continuation beyond captured controls.
- `40.10.010.010.610.200` View supplementary item - customer group — Prerequisite: open the cached Supplementary item - customer groups page and perform one profile-supported objective: View supplementary item - customer group. Do not infer continuation beyond captured controls.
- `40.10.010.010.610.300` Supplementary sales items — Prerequisite: open the cached Supplementary item - customer groups page and perform one profile-supported objective: Supplementary sales items. Do not infer continuation beyond captured controls.
- `40.10.010.010.610.400` Delete supplementary item - customer group — Prerequisite: open the cached Supplementary item - customer groups page and perform one profile-supported objective: Delete supplementary item - customer group. Do not infer continuation beyond captured controls.

#### Create and configure item charge group in Dynamics 365 Finance (40.10.010.010.620)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Finance
- Menu path: Inventory management > Setup > Charges > Item charge groups
- Menu item: MarkupGroup_Invent
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

Use the captured Item charge groups surface to create and configure item charge group in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `40.10.010.010.620.100` Create item charge group — Prerequisite: open the cached Item charge groups page and perform one profile-supported objective: Create item charge group. Do not infer continuation beyond captured controls.
- `40.10.010.010.620.200` View item charge group — Prerequisite: open the cached Item charge groups page and perform one profile-supported objective: View item charge group. Do not infer continuation beyond captured controls.
- `40.10.010.010.620.300` Delete item charge group — Prerequisite: open the cached Item charge groups page and perform one profile-supported objective: Delete item charge group. Do not infer continuation beyond captured controls.

#### Create and configure activate order entry deadline combination in Dynamics 365 Finance (40.10.010.010.630)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Distribution > Activate order entry deadline combinations
- Menu item: InventOrderEntryDeadlineParameters
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

Use the captured Activate order entry deadline combinations surface to create and configure activate order entry deadline combination in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `40.10.010.010.630.100` Update activate order entry deadline combination — Prerequisite: open the cached Activate order entry deadline combinations page and perform one profile-supported objective: Update activate order entry deadline combination. Do not infer continuation beyond captured controls.
- `40.10.010.010.630.200` View activate order entry deadline combination — Prerequisite: open the cached Activate order entry deadline combinations page and perform one profile-supported objective: View activate order entry deadline combination. Do not infer continuation beyond captured controls.

### Define product stocking policies in Dynamics 365 Supply Chain Management (40.10.010.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory > Item model groups
- Menu item: InventModelGroup
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fixed-receipt-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/include-physical-value; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-date-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/moving-average; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/running-average-cost-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-date; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quarantine-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/reserve-inventory-quantities; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/shelf-life; https://learn.microsoft.com/dynamics365/supply-chain/production-control/override-default-reservation-principle; https://learn.microsoft.com/dynamics365/supply-chain/production-control/reserve-same-batch-production-order; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/reserve-same-batch-sales-order; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-exchange-data

Devine how products, based upon type or group or other definable characteristics, that are stored in the warehouse in areas for processes such as receiving and shipping. Such example would include all liquid hazardous materials are stored on bottom two shelves only, in 2 definable hazmat zones label H and L, and only exist in warehouse 600.

#### Configure storage dimension groups for inventory costing in Dynamics 365 Supply Chain Management (40.10.010.100.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Inventory accounting policies setup > Storage dimension groups
- Menu item: &mi=Display:EcoResStorageDimensionGroup
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-statuses; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/master-plan-site-coverage-warehouse-mandatory; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/master-plan-site-coverage-warehouse-not-mandatory; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/master-plan-site-warehouse-coverage-warehouse-mandatory; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/master-plan-site-warehouse-coverage-warehouse-not-mandatory; https://learn.microsoft.com/dynamics365/supply-chain/production-control/mixed-mode-plan; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/reserve-same-batch-sales-order; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/unit-measure-stocking-policies; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-exchange-data

Configure and maintain Cost management > Inventory accounting policies setup > Storage dimension groups for the parent scenario.

Test cases:

- `40.10.010.100.010.100` Create a storage dimension group — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `40.10.010.100.010.200` View a storage dimension group — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `40.10.010.100.010.300` Update a storage dimension group — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `40.10.010.100.010.400` Delete a storage dimension group — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Create and name an item model group (40.10.010.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory > Item model groups
- Menu item: InventModelGroup
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fixed-receipt-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/include-physical-value; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-date-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/moving-average; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/running-average-cost-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-date; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quarantine-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/reserve-inventory-quantities; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/shelf-life; https://learn.microsoft.com/dynamics365/supply-chain/production-control/override-default-reservation-principle; https://learn.microsoft.com/dynamics365/supply-chain/production-control/reserve-same-batch-production-order; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/reserve-same-batch-sales-order; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-exchange-data

System process derived from the InventModelGroup form: create and name an item model group.

Test cases:

- `40.10.010.100.100.100` Create an item model group — Test case: create an item model group.
- `40.10.010.100.100.200` Delete an item model group — Test case: delete an item model group.

#### Configure stocked-product and inventory model policy (40.10.010.100.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory > Item model groups
- Menu item: InventModelGroup
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fixed-receipt-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/include-physical-value; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-date-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/moving-average; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/running-average-cost-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-date; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quarantine-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/reserve-inventory-quantities; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/shelf-life; https://learn.microsoft.com/dynamics365/supply-chain/production-control/override-default-reservation-principle; https://learn.microsoft.com/dynamics365/supply-chain/production-control/reserve-same-batch-production-order; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/reserve-same-batch-sales-order; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-exchange-data

System process derived from the InventModelGroup form: configure stocked-product and inventory model policy.

Test cases:

- `40.10.010.100.200.100` Set the stocked-product and inventory model — Test case: set the stocked-product and inventory model.

#### Maintain cost management released product details in Dynamics 365 Supply Chain Management (40.10.010.100.210)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Inventory accounting policies setup > Released products
- Menu item: CostProductDetailsList
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Use the cached Released product details surface to maintain cost management released product details in Dynamics 365 Supply Chain Management. Follow captured controls only.

Test cases:

- `40.10.010.100.210.100` View released product cost details — Starting from the Released product details page, perform the profile-supported operation: View released product cost details.
- `40.10.010.100.210.200` Update released product cost setup — Starting from the Released product details page, perform the profile-supported operation: Update released product cost setup.
- `40.10.010.100.210.300` Dimension groups — Starting from the Released product details page, perform the profile-supported operation: Dimension groups.
- `40.10.010.100.210.400` Counting reason code policy — Starting from the Released product details page, perform the profile-supported operation: Counting reason code policy.
- `40.10.010.100.210.500` Product media — Starting from the Released product details page, perform the profile-supported operation: Product media.
- `40.10.010.100.210.600` Item price — Starting from the Released product details page, perform the profile-supported operation: Item price.
- `40.10.010.100.210.700` Posting — Starting from the Released product details page, perform the profile-supported operation: Posting.

### Define how products are stored in the warehouse by location, zones, and so on in Dynamics 365 Business Central (40.10.010.101)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Update the Location card with warehouse functionality i.e. Bin Mandatory, put away setup, Zones and Bins to use in the transaction

### Define product tracing policies in Dynamics 365 Supply Chain Management (40.10.010.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Dimension and variant groups > Tracking dimension groups
- Menu item: EcoResTrackingDimensionGroup
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/consignment; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/register-serial-numbers-sales-process; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/reserve-same-batch-sales-order; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/serial-number-capturing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-exchange-data

Define how products are tracked in the warehouse by a batch number or a serial number, such as during receiving and shipping, including if tracing the product is necessary within Dynamics 365.

#### Configure batch details capture policies in Dynamics 365 Supply Chain Management (40.10.010.200.030)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Inventory > Batch details capture policies
- Menu item: &mi=Display:WhsBatchDetailsCapturePolicy
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Configure and maintain Warehouse management > Setup > Inventory > Batch details capture policies for the parent scenario.

Test cases:

- `40.10.010.200.030.100` Create a batch details capture policy — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `40.10.010.200.030.200` View a batch details capture policy — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `40.10.010.200.030.300` Update a batch details capture policy — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `40.10.010.200.030.400` Delete a batch details capture policy — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure batch number of days to mix in Dynamics 365 Supply Chain Management (40.10.010.200.040)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Product filters > Batch number of days to mix
- Menu item: &mi=Display:WHSFilterBatchNumDaysToMix
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Configure and maintain Warehouse management > Setup > Product filters > Batch number of days to mix for the parent scenario.

Test cases:

- `40.10.010.200.040.100` Create a batch mixing interval — ### Create a batch mixing interval  Compatibility selector: `create-a-batch-mixing-interval` Description: Use this operation when a new a batch mixing interval record is required.  Expected result: Save is invoked without a reported validation error and the requested displayed values match the supplied typed inputs. Independent persistence and downstream results are not assumed.  - 1. **Click Modules** From the Dynamics 365 home page, click Modules. - 2. **Expand Warehouse management** Expand Warehouse management in the Modules navigation list. - 3. **Expand Setup** Expand Setup in the Modules navigation list. - 4. **Expand Product filters** Expand Product filters in the Modules navigation list. - 5. **Click Batch number of days to mix** Click Batch number of days to mix. - 6. **Check the proposed identity** Compare existing displayed identities with Start date/time = `@startDateTime`; Item group = `@itemGroup`; Code 1 = `@code1` in the exact current company. Stop on a matching existing record or incomplete identity; do not overwrite or invent a new key. - 7. **Click New** Click New to start a new record. - 8. **Optionally enter Code 1** When this optional field is explicitly included in the requested change, set Code 1 (the exact field label specified by the catalog task; no New-entry selector is inferred from a list column) to `@code1`. Validate the supplied string before entry; do not invent a value. - 9. **Optionally enter Start date/time** When this optional field is explicitly included in the requested change, set Start date/time (the exact field label specified by the catalog task; no New-entry selector is inferred from a list column) to `@startDateTime`. Validate the supplied datetime before entry; do not invent a value. - 10. **Optionally enter Item group** When this optional field is explicitly included in the requested change, set Item group (the exact field label specified by the catalog task; no New-entry selector is inferred from a list column) to `@itemGroup`. Validate the supplied string before entry; do not invent a value. - 11. **Optionally enter Number of days to mix batches** When this optional field is explicitly included in the requested change, set Number of days to mix batches (the exact field label specified by the catalog task; no New-entry selector is inferred from a list column) to `@numberOfDaysToMixBatches`. Validate the supplied integer before entry; do not invent a value. - 12. **Click Save** Click the captured Save control only after all requested assignments and product-mandatory fields are satisfied. Stop on any validation error; do not claim independent persistence from invoking Save. - 13. **Compare the visible assigned values** For this exact selected record, compare Code 1 = `@code1`; Start date/time = `@startDateTime`; Item group = `@itemGroup`; Number of days to mix batches = `@numberOfDaysToMixBatches`. Compare an optional field only when explicitly supplied for this operation; otherwise retain and compare its before-image. Preserve typed zero, false and a supported explicit null. Record the actual values and stop on a difference or validation error; Save invocation alone is not independent persistence or a downstream business result.
- `40.10.010.200.040.200` View a batch mixing interval — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `40.10.010.200.040.300` Update a batch mixing interval — ### Update a batch mixing interval  Compatibility selector: `update-a-batch-mixing-interval` Description: Use this operation when the existing a batch mixing interval configuration must be changed.  Expected result: Save is invoked without a reported validation error and the requested displayed values match the supplied typed inputs. Independent persistence and downstream results are not assumed.  - 1. **Click Modules** From the Dynamics 365 home page, click Modules. - 2. **Expand Warehouse management** Expand Warehouse management in the Modules navigation list. - 3. **Expand Setup** Expand Setup in the Modules navigation list. - 4. **Expand Product filters** Expand Product filters in the Modules navigation list. - 5. **Click Batch number of days to mix** Click Batch number of days to mix. - 6. **Select the batch mixing interval** Select the exact existing record by Start date/time = `@startDateTime`; Item group = `@itemGroup`; Code 1 = `@code1`. Stop if absent or ambiguous; never select by Description alone or alter identity fields. - 7. **Change Number of days to mix batches** Set Number of days to mix batches (the exact field label specified by the catalog task; no New-entry selector is inferred from a list column) to `@numberOfDaysToMixBatches`. Validate the supplied integer before entry; do not invent a value. - 8. **Click Save** Click the captured Save control only after all requested assignments and product-mandatory fields are satisfied. Stop on any validation error; do not claim independent persistence from invoking Save. - 9. **Compare the visible assigned values** For this exact selected record, compare Number of days to mix batches = `@numberOfDaysToMixBatches`. Compare an optional field only when explicitly supplied for this operation; otherwise retain and compare its before-image. Preserve typed zero, false and a supported explicit null. Record the actual values and stop on a difference or validation error; Save invocation alone is not independent persistence or a downstream business result.
- `40.10.010.200.040.400` Delete a batch mixing interval — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure batches in Dynamics 365 Supply Chain Management (40.10.010.200.050)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Inventory > Batches
- Menu item: &mi=Display:InventBatch
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/batch-disposition-codes; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/reserve-same-batch-sales-order

Configure and maintain Warehouse management > Setup > Inventory > Batches for the parent scenario.

Test cases:

- `40.10.010.200.050.100` Create a batch — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `40.10.010.200.050.200` View a batch — ## Scoped inputs  Business identity strings are required and nonempty. Every other value assigned by an operation must be explicitly supplied in that operation's reviewed payload; descriptions are explicit strings (including an explicitly permitted empty value), references must already exist, and enum choices must be accepted by the exact target control. Read-only expected values are optional comparisons except the required record-selection key.  Exact field bindings for the operations above:  | Variable | Observed control or scoped visible label | Field | |---|---|---| | `@batch` | `Batch number` | Batch number | | `@itemNumber` | `Item number` | Item number | | `@batchDispositionCode` | `Batch disposition code` | Batch disposition code | | `@batchDispositionStatus` | `Batch disposition status` | Batch disposition status |  `@itemNumber` and `@batch` are required nonempty string identifiers; preserve leading zeroes and compare both within `@dataAreaId`. Optional expected `@batchDispositionCode` is a string and `@batchDispositionStatus` is an explicit displayed status token. These values do not authorize any Reset command.  ### View Batches  Expected result: The exact requested record and displayed values are returned for explicit comparison, or a missing/ambiguous/mismatching result is reported without mutation.  - 1. Open Display menu item `InventBatch` from `Warehouse management > Setup > Inventory > Batches`. Confirm the explicitly supplied legal entity `@dataAreaId`; the capture company is not a default. - 2. Read Batch disposition code and Batch disposition status on the exact Item number + Batch number row. Compare only explicitly supplied expected values; return the actual displayed values when expectations are omitted. Do not invoke View CAPA Cases or any Reset command under this View operation. - 3. Locate exactly `Batch number` (Batch number) equal to `@batch` and `Item number` (Item number) equal to `@itemNumber`. Stop on no match, duplicate match or unauthorized access; never choose a nearby row. - 4. Read `Batch number` (Batch number) against `@batch`, `Item number` (Item number) against `@itemNumber`, `Batch disposition code` (Batch disposition code) against `@batchDispositionCode`, `Batch disposition status` (Batch disposition status) against `@batchDispositionStatus` without editing the selected record. - 5. Return the exact record scope, displayed values and comparison with every explicitly supplied expected value. A visible column or an empty list is not proof of the requested record.
- `40.10.010.200.050.300` Update a batch — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `40.10.010.200.050.400` Delete a batch — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `40.10.010.200.050.500` Reset batch shelf life dates — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `40.10.010.200.050.600` Reset vendor batch details — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `40.10.010.200.050.700` Reset batch disposition code — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure a tracking dimension group (40.10.010.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Dimension and variant groups > Tracking dimension groups
- Menu item: EcoResTrackingDimensionGroup
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/consignment; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/register-serial-numbers-sales-process; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/reserve-same-batch-sales-order; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/serial-number-capturing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-exchange-data

System process derived from the EcoResTrackingDimensionGroup form: create and configure a tracking dimension group.

Test cases:

- `40.10.010.200.100.100` Create a tracking dimension group — Test case: create a tracking dimension group.
- `40.10.010.200.100.200` Delete a tracking dimension group — Test case: delete a tracking dimension group.

#### Set tracking dimension activation and control flags (40.10.010.200.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Dimension and variant groups > Tracking dimension groups
- Menu item: EcoResTrackingDimensionGroup
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/consignment; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/register-serial-numbers-sales-process; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/reserve-same-batch-sales-order; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/serial-number-capturing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-exchange-data

System process derived from the EcoResTrackingDimensionGroup form: set tracking dimension activation and control flags.

Test cases:

- `40.10.010.200.200.100` Activate batch number tracing — Test case: activate batch number tracing.
- `40.10.010.200.200.200` Activate serial number tracing — Test case: activate serial number tracing.

#### Configure and maintain product information management parameters in Dynamics 365 Supply Chain Management (40.10.010.200.410)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Product information management parameters
- Menu item: EcoResProductParameters
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Product information management parameters govern shared product behavior and product-data presentation across product creation, release, configuration, attributes, and integrations. Implementation teams configure them when the organization needs consistent handling of product numbers, translations, default-order-quantity validation, configuration-model version behavior, and product-attribute integration scope.

The behavior domains include general product-number display and quantity validation, language fallback for product information, constraint-based configuration-model controls, product and item number-sequence ownership, shared numbering, and product-attribute integration settings. Treat these as policy groups rather than independent conveniences because together they shape how products are created, identified, displayed, validated, and exchanged.

Before configuration, establish product-master ownership, supported languages, product and item numbering strategy, configuration technology, category hierarchies, and any legal entity used as the master source for product identifiers. Determine default precedence between shared definitions, legal-entity released-product data, category inheritance, and product-level overrides. Business owners for product data, supply chain, Commerce, and integrations should approve the policy.

The settings affect product and service creation, product-owner and attribute processes, catalog categories, product release, imports, variant configuration, and identifier export. Validate manual and imported product creation, numbering, translated display, default-order-quantity behavior, configuration versions, and attribute synchronization. Review changes cross-functionally and regression-test every affected domain because a parameter change can alter identifiers, user presentation, validations, and integration payloads. The local graph confirms this deliverable as a hard prerequisite for multiple product-management scenarios. Use the captured Product information management parameters page to maintain configuration within inspected controls. Captured controls include: Save. Captured tabs include: General, Constraint-Based product configuration models, Number sequences, Shared number sequences, Product attributes.

Test cases:

- `40.10.010.200.410.100` Update Product information management parameters — Prerequisite: open the committed Product information management parameters surface in USMF. Verify one objective: update product information management parameters and stop at the captured boundary; do not infer uninspected dialogs, confirmation, persistence, validation, or business outcomes.

#### Configure product filter groups in Dynamics 365 Supply Chain Management (40.10.010.200.710)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Product filters > Product filter groups
- Menu item: WHSFilterGroupTable
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Configure the captured Product filter groups setup surface for the owning scenario. Use only the cached profile controls for `WHSFilterGroupTable` and keep the task within configuration setup; transactional warehouse execution remains outside this system process.

Test cases:

- `40.10.010.200.710.100` Create product filter groups — Prerequisite: open the committed Product filter groups surface in USMF and use the captured `New` control. Verify one concrete objective: The captured New and Save controls are used to create a Product filter groups record; no uncaptured persistence outcome beyond Save is asserted.
- `40.10.010.200.710.200` Delete product filter groups — Prerequisite: open the committed Product filter groups surface in USMF and use the captured `Delete` control. Verify one concrete objective: The captured Delete control is invoked for a selected Product filter groups record; no uncaptured confirmation dialog or deletion outcome is asserted.
- `40.10.010.200.710.300` Update product filter groups — Prerequisite: open the committed Product filter groups surface in USMF and use the captured `Save` control. Verify one concrete objective: The captured Product filter groups fields are changed and the Save control is invoked; no uncaptured downstream outcome is asserted.

### Define how products are tracked with lot (batch) or serial number in Dynamics 365 Business Central (40.10.010.201)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

In the item card update the Item Tracking code, Lot Nos and Serial numbers of the item.

### Define costing behavior for products in Dynamics 365 Supply Chain Management (40.10.010.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory > Item model groups
- Menu item: InventModelGroup
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fixed-receipt-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/include-physical-value; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-date-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/moving-average; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/running-average-cost-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-date; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quarantine-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/reserve-inventory-quantities; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/shelf-life; https://learn.microsoft.com/dynamics365/supply-chain/production-control/override-default-reservation-principle; https://learn.microsoft.com/dynamics365/supply-chain/production-control/reserve-same-batch-production-order; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/reserve-same-batch-sales-order; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-exchange-data

Determine the costing methods used on products, and how they are costed at the structural level, such as by site or by warehouse. After determining the costing method by site and/or warehouse, the storage dimension will be set accordingly.

#### Configure costing method policy (40.10.010.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory > Item model groups
- Menu item: InventModelGroup
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fixed-receipt-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/include-physical-value; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-date-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/moving-average; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/running-average-cost-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-date; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quarantine-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/reserve-inventory-quantities; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/shelf-life; https://learn.microsoft.com/dynamics365/supply-chain/production-control/override-default-reservation-principle; https://learn.microsoft.com/dynamics365/supply-chain/production-control/reserve-same-batch-production-order; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/reserve-same-batch-sales-order; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-exchange-data

System process derived from the InventModelGroup form: configure costing method policy.

Test cases:

- `40.10.010.300.100.100` Set the costing method — Test case: set the costing method.

### Determine how inbound inventory is allocated from vendors or transfers in Dynamics 365 Supply Chain Management (40.10.010.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Inbound inventory can be immediately stored in warehouse (form Purchases or transfer orders) or can be reserved and set to a specific location while on-order.  The inbound inventory can also be allocated for cross-docking processes, such as outbound sales orders.

### Determine how inventory is allocated to customers in Dynamics 365 Supply Chain Management (40.10.010.500)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Either on-order or available physical inventory can be allocated to customers. Determine if both should occur, and how any type of hierarchy should be considered during an allocation process.

### Determine how inventory is allocated to retail stores in Dynamics 365 Commerce (40.10.010.510)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Commerce
- Functional area: Functional areas > Customer experience > Commerce > Store management

### Determine reservation policies in Dynamics 365 Supply Chain Management (40.10.010.600)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory > Item model groups
- Menu item: InventModelGroup
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fixed-receipt-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/include-physical-value; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-date-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/moving-average; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/running-average-cost-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-date; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quarantine-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/reserve-inventory-quantities; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/shelf-life; https://learn.microsoft.com/dynamics365/supply-chain/production-control/override-default-reservation-principle; https://learn.microsoft.com/dynamics365/supply-chain/production-control/reserve-same-batch-production-order; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/reserve-same-batch-sales-order; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-exchange-data

Various order documents such as sales order or production orders, can have inventory automatically or manually reserved in the warehouse.  For any of these documents where inventory is to be "Sold" by a transaction, determine if it should be allocated, and during what process.

#### Configure reservation policy (40.10.010.600.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory > Item model groups
- Menu item: InventModelGroup
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fixed-receipt-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/include-physical-value; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-date-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/moving-average; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/running-average-cost-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-date; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quarantine-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/reserve-inventory-quantities; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/shelf-life; https://learn.microsoft.com/dynamics365/supply-chain/production-control/override-default-reservation-principle; https://learn.microsoft.com/dynamics365/supply-chain/production-control/reserve-same-batch-production-order; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/reserve-same-batch-sales-order; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-exchange-data

System process derived from the InventModelGroup form: configure reservation policy.

Test cases:

- `40.10.010.600.100.100` Set the reservation policy — Test case: set the reservation policy.

### Define shelf life policies in Dynamics 365 Supply Chain Management (40.10.010.700)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > Released products
- Menu item: EcoResProductDetailsExtendedGrid
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/restrict-to-sales-unit

This scenario sets up shelf life tracking, expiration dates, and related controls for perishable inventory.

#### Define shelf life policies for a product (40.10.010.700.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > Released products
- Menu item: EcoResProductDetailsExtendedGrid
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/restrict-to-sales-unit

System process for define shelf life policies for a product, grounded in the EcoResProductDetailsExtendedGrid form.

Test cases:

- `40.10.010.700.100.100` Set the shelf life periods on the released product — Test case: set the shelf life periods on the released product.

### Automatically assign batch numbers in Dynamics 365 Supply Chain Management (40.10.010.710)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Dimensions > Tracking number groups
- Menu item: InventNumGroup
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

This scenario enables automatic batch number assignment for products requiring batch tracking.

#### Automatically assign batch numbers (40.10.010.710.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Dimensions > Tracking number groups
- Menu item: InventNumGroup
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

System process for automatically assign batch numbers, grounded in the InventNumGroup form.

Test cases:

- `40.10.010.710.100.100` Create a batch number group — Test case: create a batch number group.
- `40.10.010.710.100.200` Assign the batch number group to items — Test case: assign the batch number group to items.

### Automatically assign  serial numbers in Dynamics 365 Supply Chain Management (40.10.010.720)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Dimensions > Tracking number groups
- Menu item: InventNumGroup
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

This scenario enables automatic serial number assignment for serialized products.

#### Automatically assign serial numbers (40.10.010.720.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Dimensions > Tracking number groups
- Menu item: InventNumGroup
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

System process for automatically assign serial numbers, grounded in the InventNumGroup form.

Test cases:

- `40.10.010.720.100.100` Create a serial number group — Test case: create a serial number group.
- `40.10.010.720.100.200` Assign the serial number group to items — Test case: assign the serial number group to items.

### Define catch weight policies in Dynamics 365 Supply Chain Management (40.10.010.730)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > Released products
- Menu item: EcoResProductDetailsExtendedGrid
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/restrict-to-sales-unit

#### Define catch weight policies for a product (40.10.010.730.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > Released products
- Menu item: EcoResProductDetailsExtendedGrid
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/restrict-to-sales-unit

System process for define catch weight policies for a product, grounded in the EcoResProductDetailsExtendedGrid form.

Test cases:

- `40.10.010.730.100.100` Enable catch weight on the released product — Test case: enable catch weight on the released product.

### Determine batch attributes policies in Dynamics 365 Supply Chain Management (40.10.010.740)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Categories and attributes > Attributes
- Menu item: EcoResAttribute
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/commerce/category-management-product-creation; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-price-attributes-setup

This scenario configures which attributes are tracked for product batches (e.g., quality, grade).

#### Determine batch attributes policies (40.10.010.740.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Categories and attributes > Attributes
- Menu item: EcoResAttribute
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/commerce/category-management-product-creation; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-price-attributes-setup

System process for determine batch attributes policies, grounded in the EcoResAttribute form.

Test cases:

- `40.10.010.740.100.100` Create and configure the record — Test case: create and configure the record.
- `40.10.010.740.100.200` Use Translate — Test case: use translate.
- `40.10.010.740.100.300` Use Filter settings — Test case: use filter settings.
- `40.10.010.740.100.400` Delete the record — Test case: delete the record.

#### Create and configure a batch attribute in Dynamics 365 Supply Chain Management (40.10.010.740.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Categories and attributes > Batch attributes
- Menu item: PdsBatchAttrib
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Create the batch attribute definition, including its description and attribute type. Ask which batch characteristics must be controlled, how users distinguish similarly named attributes, and which downstream quality or certificate processes consume them. Listen for regulated measurements, inconsistent naming, and attributes that require bounded values.

Test cases:

- `40.10.010.740.200.100` Create a batch attribute — The existing definition Create remains. Before New resolve explicit @attributeType and typed inputs. Fraction creation sets Minimum/Maximum/Increment/Target before one Save and independent readback. Enumeration requests require their domain list before Target; because that editor is not captured, stop before New for that route and retain the required gap. Other type-dependent requests are not silently replaced by Fraction.
- `40.10.010.740.200.200` View a batch attribute — Prerequisite: @batchAttribute identifies an existing batch attribute. Open it and verify its description and attribute type.
- `40.10.010.740.200.300` Delete a batch attribute — Prerequisite: @batchAttribute identifies a disposable batch attribute that is approved for deletion. Select it and invoke the captured Delete action.

#### Maintain value limits for a batch attribute in Dynamics 365 Supply Chain Management (40.10.010.740.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Categories and attributes > Batch attributes
- Menu item: PdsBatchAttrib
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Maintain the minimum, maximum, increment, target, and tolerance action on the Values surface for a batch attribute. Ask how acceptable ranges are established, whether increments reflect instrument precision, and what response is required when a result exceeds tolerance. Listen for unit-dependent limits, regulatory thresholds, and escalation requirements.

Test cases:

- `40.10.010.740.300.100` Update batch attribute value limits — Prerequisite: @batchAttribute identifies an existing attribute and approved range values are supplied. Update each captured Values field and save.

#### Configure and maintain batch attribute groups in Dynamics 365 Supply Chain Management (40.10.010.740.410)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Categories and attributes > Batch attribute groups
- Menu item: PdsBatchAttribGroup
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Batch attribute groups collect related batch attributes so they can be assigned and maintained as a reusable set instead of one characteristic at a time. They are useful when the same quality, composition, or condition characteristics apply to multiple batch-controlled products or customer-specific product requirements.

Before configuration, define the individual batch attributes, including their value types and any supported ranges, targets, increments, or tolerance behavior. Establish a controlled group name and description, decide which attributes belong together, and confirm that the products that will receive the group use an active batch tracking dimension. Use the Where used inquiry before changing established groups so the impact on assigned products is understood.

The group is consumed when batch attributes are associated with products and subsequently populated on inventory batches; those values can then support batch searches and reservations. Validate a group by assigning it to a representative batch-controlled product, recording batch values, and confirming that the intended attributes are available during batch inquiry or reservation. Govern additions, removals, and reused group membership because changes can affect quality capture, customer-specific requirements, batch selection, and the interpretation of historical batch data. Use the captured Batch attribute groups page to maintain configuration within inspected controls. Captured controls include: New, Delete, Save, Group attributes, Where used.

Test cases:

- `40.10.010.740.410.100` Create Batch attribute groups — Prerequisite: open the committed Batch attribute groups surface in USMF. Verify one objective: create batch attribute groups and stop at the captured boundary; do not infer uninspected dialogs, confirmation, persistence, validation, or business outcomes.
- `40.10.010.740.410.200` Delete Batch attribute groups — Prerequisite: open the committed Batch attribute groups surface in USMF. Verify one objective: delete batch attribute groups and stop at the captured boundary; do not infer uninspected dialogs, confirmation, persistence, validation, or business outcomes.
- `40.10.010.740.410.300` Update Batch attribute groups — For explicit existing @attributeGroup, verify a fresh Description before-image and change Description only when explicitly requested. Preserve the group key and every membership. Save once only for a differing requested description and independently reselect/read; membership changes use the separate owned procedure.
- `40.10.010.740.410.400` Add existing attributes to a batch attribute group — For an exact existing group and explicit existing attributes, add only missing relationships through documented Group attributes/New/Attribute lookup/Save. Reopen the same group's membership and compare the complete intended set; header creation is not member persistence.

### Define product lifecycle states in Dynamics 365 Supply Chain Management (40.10.010.750)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Product lifecycle state
- Menu item: EcoResProductLifecycleState
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/engineering-scenarios; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-lifecycle

This scenario sets up lifecycle states (e.g., active, end-of-life, obsolete) to manage product status and transitions.

#### Create a product lifecycle state (40.10.010.750.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Product lifecycle state
- Menu item: EcoResProductLifecycleState
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/engineering-scenarios; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-lifecycle

System process derived from the EcoResProductLifecycleState form: create a product lifecycle state.

Test cases:

- `40.10.010.750.100.100` Create a product lifecycle state — Test case: create a product lifecycle state.
- `40.10.010.750.100.200` Delete a product lifecycle state — Test case: delete a product lifecycle state.

#### Configure lifecycle state planning and enabled processes (40.10.010.750.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Product lifecycle state
- Menu item: EcoResProductLifecycleState
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/engineering-scenarios; https://learn.microsoft.com/dynamics365/supply-chain/pim/product-lifecycle

System process derived from the EcoResProductLifecycleState form: configure lifecycle state planning and enabled processes.

Test cases:

- `40.10.010.750.200.100` Set the state active for planning — Test case: set the state active for planning.
- `40.10.010.750.200.200` Configure enabled business processes — Test case: configure enabled business processes.

#### Create and configure engineering change management parameter in Dynamics 365 Finance (40.10.010.750.810)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Setup > Engineering change management parameters
- Menu item: EngChgProductParameters
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Use the captured Engineering change management parameters surface to create and configure engineering change management parameter in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `40.10.010.750.810.100` Update engineering change management parameter — Prerequisite: open the cached Engineering change management parameters page and perform one profile-supported objective: Update engineering change management parameter. Do not infer continuation beyond captured controls.
- `40.10.010.750.810.200` View engineering change management parameter — Prerequisite: open the cached Engineering change management parameters page and perform one profile-supported objective: View engineering change management parameter. Do not infer continuation beyond captured controls.

### Maintain intra-class unit of measure conversions in Dynamics 365 Supply Chain Management (40.10.010.760)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

This scenario manages conversions within the same unit class (e.g., pounds to ounces).

#### Maintain a product-specific intra-class conversion in Dynamics 365 Supply Chain Management (40.10.010.760.100)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Supply Chain Management
- Menu item: &mi=Display:UnitOfMeasureConversion
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Maintain product-specific intra-class conversion rules using explicit source/target units, formula layout and rounding, and product identity for product-specific rules. Keep standard, intra-class and inter-class relationships distinct. The supported Simple procedures do not imply complete Advanced equation or transaction validation.

Test cases:

- `40.10.010.760.100.100` Create a Simple intra-class conversions rule — For explicit Simple formula layout, create the exact requested intra-class conversions relationship using supplied factor and rounding. Require explicit units and, for product-specific rules, exact product. Update preserves compound identity. Advanced class-dependent equation terms and transaction/variant policy remain outside this supported case, not defaulted to Simple.
- `40.10.010.760.100.200` Update a Simple intra-class conversions rule — For explicit Simple formula layout, update the exact requested intra-class conversions relationship using supplied factor and rounding. Require explicit units and, for product-specific rules, exact product. Update preserves compound identity. Advanced class-dependent equation terms and transaction/variant policy remain outside this supported case, not defaulted to Simple.

### Maintain inter-class unit of measure conversions in Dynamics 365 Supply Chain Management (40.10.010.770)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

#### Maintain a product-specific inter-class conversion in Dynamics 365 Supply Chain Management (40.10.010.770.100)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Supply Chain Management
- Menu item: &mi=Display:UnitOfMeasureConversion
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Maintain product-specific inter-class conversion rules using explicit source/target units, formula layout and rounding, and product identity for product-specific rules. Keep standard, intra-class and inter-class relationships distinct. The supported Simple procedures do not imply complete Advanced equation or transaction validation.

Test cases:

- `40.10.010.770.100.100` Create a Simple inter-class conversions rule — For explicit Simple formula layout, create the exact requested inter-class conversions relationship using supplied factor and rounding. Require explicit units and, for product-specific rules, exact product. Update preserves compound identity. Advanced class-dependent equation terms and transaction/variant policy remain outside this supported case, not defaulted to Simple.
- `40.10.010.770.100.200` Update a Simple inter-class conversions rule — For explicit Simple formula layout, update the exact requested inter-class conversions relationship using supplied factor and rounding. Require explicit units and, for product-specific rules, exact product. Update preserves compound identity. Advanced class-dependent equation terms and transaction/variant policy remain outside this supported case, not defaulted to Simple.

### Maintain standard unit of measure conversions in Dynamics 365 Supply Chain Management (40.10.010.780)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

This scenario manages standard conversions for products (e.g., each to case).

#### Maintain a standard unit conversion in Dynamics 365 Supply Chain Management (40.10.010.780.100)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Supply Chain Management
- Menu item: &mi=Display:UnitOfMeasureConversion
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Maintain standard unit conversion rules using explicit source/target units, formula layout and rounding, and product identity for product-specific rules. Keep standard, intra-class and inter-class relationships distinct. The supported Simple procedures do not imply complete Advanced equation or transaction validation.

Test cases:

- `40.10.010.780.100.100` Create a Simple standard conversions rule — For explicit Simple formula layout, create the exact requested standard conversions relationship using supplied factor and rounding. Require explicit units and, for product-specific rules, exact product. Update preserves compound identity. Advanced class-dependent equation terms and transaction/variant policy remain outside this supported case, not defaulted to Simple.
- `40.10.010.780.100.200` Update a Simple standard conversions rule — For explicit Simple formula layout, update the exact requested standard conversions relationship using supplied factor and rounding. Require explicit units and, for product-specific rules, exact product. Update preserves compound identity. Advanced class-dependent equation terms and transaction/variant policy remain outside this supported case, not defaulted to Simple.

### Maintain engineering organizations in Dynamics 365 Supply Chain Management (40.10.010.800)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Setup > Engineering organizations
- Menu item: EngChgEngineeringOrganization
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/engineering-org-data-ownership-rules; https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/engineering-scenarios

This scenario sets up engineering organizations for product data management and control.

#### Maintain engineering organizations (40.10.010.800.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Setup > Engineering organizations
- Menu item: EngChgEngineeringOrganization
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/engineering-org-data-ownership-rules; https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/engineering-scenarios

System process derived from the EngChgEngineeringOrganization form: maintain engineering organizations.

Test cases:

- `40.10.010.800.100.100` Create an engineering organization — Test case: create an engineering organization.
- `40.10.010.800.100.200` Delete an engineering organization — Test case: delete an engineering organization.

### Manage engineering product category for BOM production type in Dynamics 365 Supply Chain Management (40.10.010.810)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Engineering product category details
- Menu item: EngChgProductCategoryDetails
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/engineering-scenarios

This scenario configures engineering categories for BOM-based products.

#### Manage engineering product category for BOM production type (40.10.010.810.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Engineering product category details
- Menu item: EngChgProductCategoryDetails
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/engineering-scenarios

System process for manage engineering product category for bom production type, grounded in the EngChgProductCategoryDetails form.

Test cases:

- `40.10.010.810.100.100` Create and configure the record — Test case: create and configure the record.
- `40.10.010.810.100.200` Use Advanced filter or sort — Test case: use advanced filter or sort.
- `40.10.010.810.100.300` Use Record info — Test case: use record info.
- `40.10.010.810.100.400` Delete the record — Test case: delete the record.

### Manage engineering product category for Formula production type in Dynamics 365 Supply Chain Management (40.10.010.820)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Engineering product category details
- Menu item: EngChgProductCategoryDetails
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/engineering-scenarios

This scenario configures engineering categories for formula-based products.

#### Manage engineering product category for Formula production type (40.10.010.820.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Engineering product category details
- Menu item: EngChgProductCategoryDetails
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/engineering-scenarios

System process for manage engineering product category for formula production type, grounded in the EngChgProductCategoryDetails form.

Test cases:

- `40.10.010.820.100.100` Create and configure the record — Test case: create and configure the record.
- `40.10.010.820.100.200` Use Advanced filter or sort — Test case: use advanced filter or sort.
- `40.10.010.820.100.300` Use Record info — Test case: use record info.
- `40.10.010.820.100.400` Delete the record — Test case: delete the record.

### Manage engineering product category using product dimensions in Dynamics 365 Supply Chain Management (40.10.010.830)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Engineering product category details
- Menu item: EngChgProductCategoryDetails
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/engineering-scenarios

This scenario manages engineering categories based on product dimensions.

#### Manage engineering product category using product dimensions (40.10.010.830.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Engineering product category details
- Menu item: EngChgProductCategoryDetails
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/engineering-scenarios

System process for manage engineering product category using product dimensions, grounded in the EngChgProductCategoryDetails form.

Test cases:

- `40.10.010.830.100.100` Create and configure the record — Test case: create and configure the record.
- `40.10.010.830.100.200` Use Advanced filter or sort — Test case: use advanced filter or sort.
- `40.10.010.830.100.300` Use Record info — Test case: use record info.
- `40.10.010.830.100.400` Delete the record — Test case: delete the record.

### Manage product owners in Dynamics 365 Supply Chain Management (40.10.010.840)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Setup > Product owners
- Menu item: EngChgProductOwner
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/product-owner

This scenario assigns product ownership roles for governance and control.

#### Maintain product owners (40.10.010.840.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Setup > Product owners
- Menu item: EngChgProductOwner
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/product-owner

System process derived from the EngChgProductOwner form: maintain product owners.

Test cases:

- `40.10.010.840.100.100` Create a product owner — Test case: create a product owner.
- `40.10.010.840.100.200` Delete a product owner — Test case: delete a product owner.

### Manage product release Policy for BOM production type in Dynamics 365 Supply Chain Management (40.10.010.850)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Setup > Product release policies
- Menu item: EngChgProductReleasePolicy
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/engineering-scenarios; https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/release-product-structure

This scenario configures release policies for BOM-based products.

#### Create a product release policy for BOM production type (40.10.010.850.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Setup > Product release policies
- Menu item: EngChgProductReleasePolicy
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/engineering-scenarios; https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/release-product-structure

System process derived from the EngChgProductReleasePolicy form: create a product release policy for bom production type.

Test cases:

- `40.10.010.850.100.100` Create a product release policy — Test case: create a product release policy.

#### Configure legal entity release rules (40.10.010.850.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Setup > Product release policies
- Menu item: EngChgProductReleasePolicy
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/engineering-scenarios; https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/release-product-structure

System process derived from the EngChgProductReleasePolicy form: configure legal entity release rules.

Test cases:

- `40.10.010.850.200.100` Add a legal entity release rule — Test case: add a legal entity release rule.

### Manage product release Policy for Formula production type in Dynamics 365 Supply Chain Management (40.10.010.860)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Setup > Product release policies
- Menu item: EngChgProductReleasePolicy
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/engineering-scenarios; https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/release-product-structure

This scenario configures release policies for formula-based products.

#### Create a product release policy for Formula production type (40.10.010.860.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Setup > Product release policies
- Menu item: EngChgProductReleasePolicy
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/engineering-scenarios; https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/release-product-structure

System process derived from the EngChgProductReleasePolicy form: create a product release policy for formula production type.

Test cases:

- `40.10.010.860.100.100` Create a product release policy — Test case: create a product release policy.

#### Configure legal entity release rules (40.10.010.860.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Setup > Product release policies
- Menu item: EngChgProductReleasePolicy
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/engineering-scenarios; https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/release-product-structure

System process derived from the EngChgProductReleasePolicy form: configure legal entity release rules.

Test cases:

- `40.10.010.860.200.100` Add a legal entity release rule — Test case: add a legal entity release rule.

### Track versions in transactions in Dynamics 365 Supply Chain Management (40.10.010.870)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Item management > Engineering

This scenario enables version tracking for products and transactions.

### Define continuity and subscription product policies in Dynamics 365 Commerce (40.10.010.900)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Service operations > Service planning

Define continuity-program scheduling and subscription-product behavior used when repeatedly supplying products through Dynamics 365 Commerce.

#### Configure and maintain Continuity programs in Dynamics 365 Supply Chain Management (40.10.010.900.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Supply Chain Management
- Menu path: Retail and Commerce > Continuity > Continuity programs
- Menu item: &mi=Display:MCRContinuitySchedule
- Functional area: Functional areas > Operations > Service operations > Service planning

Use Continuity programs to perform the observed configuration task. Questions to ask include which business conditions determine Bill upfront, who owns exceptions affecting Schedule ID, and how changes affect downstream operations or reporting.

Test cases:

- `40.10.010.900.010.100` Create Continuity programs — Prerequisites/setup: use an authorized user and representative Continuity programs data. Validate the observed create behavior on Continuity programs; the page must complete the action without unexpected validation or data loss.
- `40.10.010.900.010.200` View Continuity programs — Prerequisites/setup: use an authorized user and representative Continuity programs data. Validate the observed view behavior on Continuity programs; the page must complete the action without unexpected validation or data loss.
- `40.10.010.900.010.300` Update Continuity programs — Prerequisites/setup: use an authorized user and representative Continuity programs data. Validate the observed update behavior on Continuity programs; the page must complete the action without unexpected validation or data loss.
- `40.10.010.900.010.400` Delete Continuity programs — Prerequisites/setup: use an authorized user and representative Continuity programs data. Validate the observed delete behavior on Continuity programs; the page must complete the action without unexpected validation or data loss.

### Define engineering change management policies in Dynamics 365 Supply Chain Management (40.10.010.950)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Item management > Engineering

Define engineering change management policies in Dynamics 365 Supply Chain Management groups setup activities for this policy area.

#### Create and configure engineering change management parameter in Dynamics 365 Supply Chain Management (40.10.010.950.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Setup > Engineering change management parameters
- Menu item: EngChgProductParameters
- Functional area: Functional areas > Operations > Item management > Engineering

Use the captured Engineering change management parameters setup surface to configure setup data for Define engineering change management policies in Dynamics 365 Supply Chain Management.

Test cases:

- `40.10.010.950.310.100` View engineering change management parameter — Validate view engineering change management parameter using the profiled setup surface.

## Develop product portfolio (40.10.015.000)

- Work item type: Process
- Type: Setup
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Microsoft 365 Copilot
- APQC: 2.1.1 Manage product and service portfolio
- Functional area: Business process catalog > Design to retire

### Generate product ideas with Microsoft Copilot (40.10.015.100)

- Work item type: Scenario
- Type: Setup
- Status: 30 - Updated
- Products: Other; Microsoft 365 Copilot
- Functional area: Functional areas > Operations > Item management
- References: https://support.microsoft.com/microsoft-365-copilot/create-content-using-microsoft-365-copilot-chat

### Use Microsoft Projects to generate and plan product portfolios (40.10.015.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Operations > Item management

### Generate and plan product portfolios with projects in Dynamics 365 Project Operations (40.10.015.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Project management and accounting
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjProjectsListPage
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/finance/localizations/malaysia/my-00011-02-customer-debit-note-project-sales-2016-11; https://learn.microsoft.com/dynamics365/finance/localizations/malaysia/my-00011-03-customer-credit-note-project-sales; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

#### Plan a product portfolio with a project (40.10.015.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Project management and accounting
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjProjectsListPage
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/finance/localizations/malaysia/my-00011-02-customer-debit-note-project-sales-2016-11; https://learn.microsoft.com/dynamics365/finance/localizations/malaysia/my-00011-03-customer-credit-note-project-sales; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

System process for plan a product portfolio with a project, grounded in the ProjProjectsListPage form.

Test cases:

- `40.10.015.300.100.100` Create a project for portfolio planning — Test case: create a project for portfolio planning.
- `40.10.015.300.100.200` Build the portfolio work breakdown structure — Test case: build the portfolio work breakdown structure.

### Analyze and perform what-if analysis for the development of the product portfolio with Power BI (40.10.015.400)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Functional area: Functional areas > Operations > Item management

### Generate and plan product portfolios with Azure DevOps (40.10.015.500)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Operations > Item management

### Collaborate, plan, and manage the product portfolio development with Microsoft 365 (40.10.015.600)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Operations > Item management

Potential: * Collaboration & Planning: Dynamics 365 finance and operations apps integrates with Microsoft 365 tools (such as Teams, SharePoint, and Outlook) to enable cross-functional collaboration on product portfolio development. Teams can share documents, track discussions, and manage tasks related to product setup, changes, and retirement using shared workspaces and communication channels. 1 * Product Setup: Product data, specifications, and related documents can be stored in SharePoint and linked to product records in Dynamics 365 finance and operations apps. Teams can use Excel for bulk product data management and import/export with Dynamics 365 finance and operations apps, while approvals and workflows can be managed through Power Automate and Outlook notifications. 2 * Product Use: Ongoing product management, updates, and issue tracking can be coordinated using Teams for meetings and chat, SharePoint for document management, and Planner for task assignments. Integration with Dynamics 365 finance and operations apps ensures that product changes are reflected in the ERP and communicated to stakeholders. 3 * Product Retirement: Retirement decisions and documentation can be managed collaboratively in Teams and SharePoint, with workflows in Power Automate to update product lifecycle states in Dynamics 365 finance and operations apps and notify relevant teams. 4 * Base Tools Used: Microsoft Teams, SharePoint, Outlook, Excel, Power Automate, Planner, and Dynamics 365 finance and operations apps product management modules.

## Develop product roadmap (40.10.018.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 2.1.1 Manage product and service portfolio
- Functional area: Business process catalog > Design to retire

### Plan the product roadmap and rollout plan with Azure DevOps (40.10.018.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Operations > Item management

### Plan and schedule the product roadmap and rollout plan with Microsoft Project (40.10.018.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Operations > Item management

### Plan the product roadmap and rollout plan with projects in Dynamics 365 Project Operations (40.10.018.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Project management and accounting
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjProjectsListPage
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/finance/localizations/malaysia/my-00011-02-customer-debit-note-project-sales-2016-11; https://learn.microsoft.com/dynamics365/finance/localizations/malaysia/my-00011-03-customer-credit-note-project-sales; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

#### Plan the product roadmap with a project (40.10.018.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Project management and accounting
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjProjectsListPage
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/finance/localizations/malaysia/my-00011-02-customer-debit-note-project-sales-2016-11; https://learn.microsoft.com/dynamics365/finance/localizations/malaysia/my-00011-03-customer-credit-note-project-sales; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

System process for plan the product roadmap with a project, grounded in the ProjProjectsListPage form.

Test cases:

- `40.10.018.300.100.100` Create a project for roadmap planning — Test case: create a project for roadmap planning.
- `40.10.018.300.100.200` Build the roadmap work breakdown structure — Test case: build the roadmap work breakdown structure.

### Plan and track the product roadmap with Microsoft 365 (40.10.018.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Operations > Item management

## Define product categories (40.10.020.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 2.1.1 Manage product and service portfolio
- Functional area: Business process catalog > Design to retire

### Define policies for catch weight (dual unit) products in Dynamics 365 Supply Chain Management (40.10.020.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > Released products
- Menu item: EcoResProductDetailsExtendedGrid
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/restrict-to-sales-unit

#### Define policies for catch weight (dual unit) products (40.10.020.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > Released products
- Menu item: EcoResProductDetailsExtendedGrid
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/restrict-to-sales-unit

System process for define policies for catch weight (dual unit) products, grounded in the EcoResProductDetailsExtendedGrid form.

Test cases:

- `40.10.020.100.100.100` Configure a catch weight (dual unit) product — Test case: configure a catch weight (dual unit) product.

#### Configure and maintain dual use certificates in Dynamics 365 Supply Chain Management (40.10.020.100.410)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Dual use products > Dual use certificates
- Menu item: DualUseCerts
- Functional area: Functional areas > Operations > Item management > Product information management

Dual-use certificates record the authorization that applies to a dual-use released item for a destination country or region during a defined validity period. They support export-control review and can provide certificate numbers for sales orders, packing slips, and invoices.

Configure dual-use categories, mark the relevant released products as dual use, and define which destination countries require certificates before creating records. For each certificate, select the item and country or region, maintain the certificate number and effective and expiration dates, and choose the documents on which the number should print. Assign ownership for renewal and evidence retention. This setup is part of the simpler dual-use feature and is superseded where advanced export management jurisdictions are enabled.

Certificates are checked when users confirm a sales order containing a dual-use product for a destination that requires certification. If no valid certificate covers the confirmed ship date, the system warns the user. Validate a certificate with in-period, expired, and missing-certificate order confirmations and review the selected document outputs. Monitor expiry and update records when products, destinations, regulations, or certificate terms change so export warnings and printed information remain accurate. Use the captured Dual Use Certificates page to maintain configuration within inspected controls. Captured controls include: New, Delete, Save.

Test cases:

- `40.10.020.100.410.100` Create Dual Use Certificates — Prerequisite: open the committed Dual Use Certificates surface in USMF. Verify one objective: create dual use certificates and stop at the captured boundary; do not infer uninspected dialogs, confirmation, persistence, validation, or business outcomes.
- `40.10.020.100.410.200` Delete Dual Use Certificates — Prerequisite: open the committed Dual Use Certificates surface in USMF. Verify one objective: delete dual use certificates and stop at the captured boundary; do not infer uninspected dialogs, confirmation, persistence, validation, or business outcomes.
- `40.10.020.100.410.300` Update Dual Use Certificates — Prerequisite: open the committed Dual Use Certificates surface in USMF. Verify one objective: update dual use certificates and stop at the captured boundary; do not infer uninspected dialogs, confirmation, persistence, validation, or business outcomes.

### Define policies for products that are consigned in your facilities for external parties  in Dynamics 365 Supply Chain Management (40.10.020.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory > Item model groups
- Menu item: InventModelGroup
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fixed-receipt-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/include-physical-value; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-date-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/moving-average; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/running-average-cost-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-date; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quarantine-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/reserve-inventory-quantities; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/shelf-life; https://learn.microsoft.com/dynamics365/supply-chain/production-control/override-default-reservation-principle; https://learn.microsoft.com/dynamics365/supply-chain/production-control/reserve-same-batch-production-order; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/reserve-same-batch-sales-order; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-exchange-data

In Dynamics 365 finance and operations apps, this scenario involves setting up and managing inventory that is owned by external vendors but physically stored in your own warehouses. The system tracks consigned stock, manages ownership, and supports processes for consumption, replenishment, and reporting.

#### Define policies for products that are consigned in your facilities for external parties (40.10.020.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory > Item model groups
- Menu item: InventModelGroup
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fixed-receipt-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/include-physical-value; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-date-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/moving-average; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/running-average-cost-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-date; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quarantine-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/reserve-inventory-quantities; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/shelf-life; https://learn.microsoft.com/dynamics365/supply-chain/production-control/override-default-reservation-principle; https://learn.microsoft.com/dynamics365/supply-chain/production-control/reserve-same-batch-production-order; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/reserve-same-batch-sales-order; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-exchange-data

System process for define policies for products that are consigned in your facilities for external parties, grounded in the InventModelGroup form.

Test cases:

- `40.10.020.200.100.100` Create and configure the record — Test case: create and configure the record.
- `40.10.020.200.100.200` Use Related items — Test case: use related items.
- `40.10.020.200.100.300` Delete the record — Test case: delete the record.

### Define policies for products that are consigned with an external party in Dynamics 365 Supply Chain Management (40.10.020.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory > Item model groups
- Menu item: InventModelGroup
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fixed-receipt-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/include-physical-value; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-date-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/moving-average; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/running-average-cost-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-date; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quarantine-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/reserve-inventory-quantities; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/shelf-life; https://learn.microsoft.com/dynamics365/supply-chain/production-control/override-default-reservation-principle; https://learn.microsoft.com/dynamics365/supply-chain/production-control/reserve-same-batch-production-order; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/reserve-same-batch-sales-order; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-exchange-data

This scenario covers inventory that your organization owns but is stored at a third-party location. Dynamics 365 finance and operations apps supports tracking such inventory, managing transfers, and ensuring accurate financial and operational reporting.

#### Define policies for products that are consigned with an external party (40.10.020.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory > Item model groups
- Menu item: InventModelGroup
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fixed-receipt-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/include-physical-value; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-date-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/moving-average; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/running-average-cost-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-date; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quarantine-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/reserve-inventory-quantities; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/shelf-life; https://learn.microsoft.com/dynamics365/supply-chain/production-control/override-default-reservation-principle; https://learn.microsoft.com/dynamics365/supply-chain/production-control/reserve-same-batch-production-order; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/reserve-same-batch-sales-order; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-exchange-data

System process for define policies for products that are consigned with an external party, grounded in the InventModelGroup form.

Test cases:

- `40.10.020.300.100.100` Create and configure the record — Test case: create and configure the record.
- `40.10.020.300.100.200` Use Related items — Test case: use related items.
- `40.10.020.300.100.300` Delete the record — Test case: delete the record.

### Define policies for products that are not stocked in Dynamics 365 Supply Chain Management (40.10.020.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory > Item model groups
- Menu item: InventModelGroup
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fixed-receipt-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/include-physical-value; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-date-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/moving-average; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/running-average-cost-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-date; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quarantine-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/reserve-inventory-quantities; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/shelf-life; https://learn.microsoft.com/dynamics365/supply-chain/production-control/override-default-reservation-principle; https://learn.microsoft.com/dynamics365/supply-chain/production-control/reserve-same-batch-production-order; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/reserve-same-batch-sales-order; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-exchange-data

This scenario refers to items that are managed in the system but not physically held in inventory, such as non-stocked items, direct shipments, or services. Dynamics 365 finance and operations apps allows for the creation and management of non-stocked items, including procurement and sales processes.

#### Define policies for products that are not stocked (40.10.020.400.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory > Item model groups
- Menu item: InventModelGroup
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fixed-receipt-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/include-physical-value; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-date-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/moving-average; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/running-average-cost-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-date; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quarantine-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/reserve-inventory-quantities; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/shelf-life; https://learn.microsoft.com/dynamics365/supply-chain/production-control/override-default-reservation-principle; https://learn.microsoft.com/dynamics365/supply-chain/production-control/reserve-same-batch-production-order; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/reserve-same-batch-sales-order; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-exchange-data

System process for define policies for products that are not stocked, grounded in the InventModelGroup form.

Test cases:

- `40.10.020.400.100.100` Create and configure the record — Test case: create and configure the record.
- `40.10.020.400.100.200` Use Related items — Test case: use related items.
- `40.10.020.400.100.300` Delete the record — Test case: delete the record.

### Define policies for products that are stocked in Dynamics 365 Supply Chain Management (40.10.020.500)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory > Item model groups
- Menu item: InventModelGroup
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fixed-receipt-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/include-physical-value; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-date-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/moving-average; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/running-average-cost-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-date; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quarantine-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/reserve-inventory-quantities; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/shelf-life; https://learn.microsoft.com/dynamics365/supply-chain/production-control/override-default-reservation-principle; https://learn.microsoft.com/dynamics365/supply-chain/production-control/reserve-same-batch-production-order; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/reserve-same-batch-sales-order; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-exchange-data

This scenario involves standard inventory management for items physically held in company warehouses. Dynamics 365 finance and operations apps provides robust tools for tracking, replenishing, and reporting on stocked items, including inventory valuation and movement.

#### Define policies for products that are stocked (40.10.020.500.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory > Item model groups
- Menu item: InventModelGroup
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fixed-receipt-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/include-physical-value; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-date-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/moving-average; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/running-average-cost-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-date; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quarantine-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/reserve-inventory-quantities; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/shelf-life; https://learn.microsoft.com/dynamics365/supply-chain/production-control/override-default-reservation-principle; https://learn.microsoft.com/dynamics365/supply-chain/production-control/reserve-same-batch-production-order; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/reserve-same-batch-sales-order; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-exchange-data

System process for define policies for products that are stocked, grounded in the InventModelGroup form.

Test cases:

- `40.10.020.500.100.100` Create and configure the record — Test case: create and configure the record.
- `40.10.020.500.100.200` Use Related items — Test case: use related items.
- `40.10.020.500.100.300` Delete the record — Test case: delete the record.

### Define item groups in Dynamics 365 Supply Chain Management (40.10.020.600)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory > Item groups
- Menu item: InventItemGroup
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/inventory-posting; https://learn.microsoft.com/dynamics365/finance/general-ledger/production-posting; https://learn.microsoft.com/dynamics365/finance/general-ledger/recommended-practices-pstg-prfles; https://learn.microsoft.com/dynamics365/finance/general-ledger/sales-order-posting; https://learn.microsoft.com/dynamics365/finance/general-ledger/standard-cost-variance-posting; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fixed-receipt-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/post-to-charge-account-accounting-principle; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/production-posting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-exchange-data

Item groups are used to classify products for financial posting, reporting, and operational management. Dynamics 365 finance and operations apps allows for flexible item group setup, linking products to financial accounts and operational processes.

#### Create an item group (40.10.020.600.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory > Item groups
- Menu item: InventItemGroup
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/inventory-posting; https://learn.microsoft.com/dynamics365/finance/general-ledger/production-posting; https://learn.microsoft.com/dynamics365/finance/general-ledger/recommended-practices-pstg-prfles; https://learn.microsoft.com/dynamics365/finance/general-ledger/sales-order-posting; https://learn.microsoft.com/dynamics365/finance/general-ledger/standard-cost-variance-posting; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fixed-receipt-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/post-to-charge-account-accounting-principle; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/production-posting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-exchange-data

System process derived from the InventItemGroup form: create an item group.

Test cases:

- `40.10.020.600.100.100` Create an item group — Test case: create an item group.
- `40.10.020.600.100.200` Delete an item group — Test case: delete an item group.

#### Configure item group ledger posting (40.10.020.600.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory > Item groups
- Menu item: InventItemGroup
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/inventory-posting; https://learn.microsoft.com/dynamics365/finance/general-ledger/production-posting; https://learn.microsoft.com/dynamics365/finance/general-ledger/recommended-practices-pstg-prfles; https://learn.microsoft.com/dynamics365/finance/general-ledger/sales-order-posting; https://learn.microsoft.com/dynamics365/finance/general-ledger/standard-cost-variance-posting; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fixed-receipt-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/post-to-charge-account-accounting-principle; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/production-posting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-exchange-data

System process derived from the InventItemGroup form: configure item group ledger posting.

Test cases:

- `40.10.020.600.200.100` Set up ledger posting for the item group — Test case: set up ledger posting for the item group.

#### Create and maintain external item description groups in Dynamics 365 Supply Chain Management (40.10.020.600.300)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Items > External item description
- Menu item: $mi=Display:CustItemGroup
- Functional area: Functional areas > Operations > Item management

Create and maintain the groups used to organize customer-facing external item descriptions. Ask which partners use alternate item terminology, who owns group naming, and how duplicate or obsolete groups are governed. Listen for customer item references held outside the system, inconsistent names, failed order searches, and integration mappings that depend on a stable group.

Test cases:

- `40.10.020.600.300.100` Create an external item description group — Execute the profile-grounded create procedure.
- `40.10.020.600.300.200` View an external item description group — Execute the profile-grounded read procedure.
- `40.10.020.600.300.300` Delete an external item description group — Execute the profile-grounded delete procedure.
- `40.10.020.600.300.400` Open External item description — Execute the profile-grounded named action procedure.

#### Create and configure item quality group in Dynamics 365 Finance (40.10.020.600.610)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality control > Item quality groups
- Menu item: InventTestItemQualityGroup
- Functional area: Functional areas > Operations > Item management

Use the captured Item quality groups surface to create and configure item quality group in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `40.10.020.600.610.100` Create item quality group — Prerequisite: open the cached Item quality groups page and perform one profile-supported objective: Create item quality group. Do not infer continuation beyond captured controls.
- `40.10.020.600.610.200` View item quality group — Prerequisite: open the cached Item quality groups page and perform one profile-supported objective: View item quality group. Do not infer continuation beyond captured controls.
- `40.10.020.600.610.300` Delete item quality group — Prerequisite: open the cached Item quality groups page and perform one profile-supported objective: Delete item quality group. Do not infer continuation beyond captured controls.

#### Create and configure price component code group in Dynamics 365 Finance (40.10.020.600.620)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Pricing management
- Products: Supply Chain Management
- Menu path: Pricing management > Setup > Price component codes > Price component code groups
- Menu item: GUPPriceComponentCodeGroup
- Functional area: Functional areas > Operations > Item management

Use the captured Price component code groups surface to create and configure price component code group in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `40.10.020.600.620.100` Create price component code group — Prerequisite: open the cached Price component code groups page and perform one profile-supported objective: Create price component code group. Do not infer continuation beyond captured controls.
- `40.10.020.600.620.200` View price component code group — Prerequisite: open the cached Price component code groups page and perform one profile-supported objective: View price component code group. Do not infer continuation beyond captured controls.
- `40.10.020.600.620.300` Delete price component code group — Prerequisite: open the cached Price component code groups page and perform one profile-supported objective: Delete price component code group. Do not infer continuation beyond captured controls.

#### Create and configure external item description group in Dynamics 365 Finance (40.10.020.600.910)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > External item description group
- Menu item: VendItemGroup
- Functional area: Functional areas > Operations > Item management

Create and configure external item description group in Dynamics 365 Finance is performed by the administrators responsible for External item description group when the business needs to review or maintain this surface. Open Procurement and sourcing > Setup > External item description group from the home page. Relevant captured information includes External item description group, Name. Use the supported operations recorded in the child test cases; do not assume that an empty page or an uninspected dialog supports editing. Review the applicable record or page context before invoking a named action. Stop at the captured boundary when a continuation is not documented, and hand unresolved questions to the responsible owner. Questions to ask include how ownership of External item description group, Name is established, what exceptions require review, and which teams depend on this information. Listen for indicators such as inconsistent External item description group, Name values, unresolved ownership, and downstream reconciliation needs.

Test cases:

- `40.10.020.600.910.100` Create external item description group — Start at the Dynamics 365 home page with access to Procurement and sourcing > Setup > External item description group. Use an authorized test context and project-supplied values when a record is required. Objective: Create external item description group. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.
- `40.10.020.600.910.200` View external item description group — Start at the Dynamics 365 home page with access to Procurement and sourcing > Setup > External item description group. Use an authorized test context and project-supplied values when a record is required. Objective: View external item description group. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.
- `40.10.020.600.910.300` External item description — Start at the Dynamics 365 home page with access to Procurement and sourcing > Setup > External item description group. Use an authorized test context and project-supplied values when a record is required. Objective: External item description. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.
- `40.10.020.600.910.400` Delete external item description group — Start at the Dynamics 365 home page with access to Procurement and sourcing > Setup > External item description group. Use an authorized test context and project-supplied values when a record is required. Objective: Delete external item description group. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.

### Define product categories in Dynamics 365 Supply Chain Management (40.10.020.700)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Categories and attributes > Category hierarchies
- Menu item: EcoResCategoryHierarchyListPage
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/europe/transfer-transactions-intrastat; https://learn.microsoft.com/dynamics365/finance/public-sector/derived-financial-hierarchies-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/set-up-derived-financial-hierarchy-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/classify-product-category-hierarchies; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-hierarchy-product-classification

Product categories organize items for procurement, sales, and reporting. Dynamics 365 finance and operations apps supports category hierarchies, attributes, and category-based policies.

#### Create and configure a category hierarchy (40.10.020.700.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Categories and attributes > Category hierarchies
- Menu item: EcoResCategoryHierarchyListPage
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/europe/transfer-transactions-intrastat; https://learn.microsoft.com/dynamics365/finance/public-sector/derived-financial-hierarchies-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/set-up-derived-financial-hierarchy-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/classify-product-category-hierarchies; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-hierarchy-product-classification

System process derived from the EcoResCategoryHierarchyListPage form: create and configure a category hierarchy.

Test cases:

- `40.10.020.700.100.100` Create a category hierarchy — Test case: create a category hierarchy.
- `40.10.020.700.100.200` Associate a category hierarchy type — Test case: associate a category hierarchy type.
- `40.10.020.700.100.300` Delete a category hierarchy — Test case: delete a category hierarchy.

#### Maintain category nodes (40.10.020.700.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Categories and attributes > Category hierarchies
- Menu item: EcoResCategoryHierarchyListPage
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/europe/transfer-transactions-intrastat; https://learn.microsoft.com/dynamics365/finance/public-sector/derived-financial-hierarchies-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/set-up-derived-financial-hierarchy-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/classify-product-category-hierarchies; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-hierarchy-product-classification

System process derived from the EcoResCategoryHierarchyListPage form: maintain category nodes.

Test cases:

- `40.10.020.700.200.100` Add a category node — Test case: add a category node.
- `40.10.020.700.200.200` Add a subcategory node — Test case: add a subcategory node.

#### Maintain category hierarchy translations (40.10.020.700.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Categories and attributes > Category hierarchies
- Menu item: EcoResCategoryHierarchyListPage
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/europe/transfer-transactions-intrastat; https://learn.microsoft.com/dynamics365/finance/public-sector/derived-financial-hierarchies-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/set-up-derived-financial-hierarchy-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/classify-product-category-hierarchies; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-hierarchy-product-classification

System process derived from the EcoResCategoryHierarchyListPage form: maintain category hierarchy translations.

Test cases:

- `40.10.020.700.300.100` Add a category hierarchy translation — Test case: add a category hierarchy translation.

#### Configure and maintain category hierarchy role associations in Dynamics 365 Supply Chain Management (40.10.020.700.410)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product Information Management > Setup > Categories and Attributes > Category Hierarchy Role Associations
- Menu item: EcoResCategoryHierarchyRole
- Functional area: Functional areas > Operations > Item management

Category hierarchy role associations designate which shared category hierarchy fulfills a recognized business purpose. The association distinguishes a product, procurement, sales, retail, or other hierarchy role from the hierarchy's node structure itself and lets consuming processes find the correct category tree.

Create the category hierarchy and its category nodes before assigning a role. For each association, select the category hierarchy type and the hierarchy that should serve it, and confirm that the hierarchy's design matches the intended process. Treat the association as shared governance: avoid assigning a hierarchy merely because its labels look similar, and coordinate role changes with product-data, procurement, sales, commerce, and reporting owners that depend on category semantics.

Role associations are consumed when processes resolve the hierarchy for product categorization, category attributes, procurement categories, or category-based views and policies. Validate an association in its intended process by confirming that users see the expected hierarchy and can select the correct category node for a representative product or transaction. Review changes when hierarchy ownership or category strategy changes because redirecting a role can expose a different tree and alter downstream assignments and reporting. Use the captured Category hierarchy role associations page to maintain configuration within inspected controls. Captured controls include: New, Delete, Save.

Test cases:

- `40.10.020.700.410.100` Create Category hierarchy role associations — Prerequisite: open the committed Category hierarchy role associations surface in USMF. Verify one objective: create category hierarchy role associations and stop at the captured boundary; do not infer uninspected dialogs, confirmation, persistence, validation, or business outcomes.
- `40.10.020.700.410.200` Delete Category hierarchy role associations — Prerequisite: open the committed Category hierarchy role associations surface in USMF. Verify one objective: delete category hierarchy role associations and stop at the captured boundary; do not infer uninspected dialogs, confirmation, persistence, validation, or business outcomes.
- `40.10.020.700.410.300` Update Category hierarchy role associations — Prerequisite: open the committed Category hierarchy role associations surface in USMF. Verify one objective: update category hierarchy role associations and stop at the captured boundary; do not infer uninspected dialogs, confirmation, persistence, validation, or business outcomes.

### Define supplementary product hierarchies in Dynamics 365 Commerce (40.10.020.710)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Commerce
- Menu path: Product information management > Setup > Categories and attributes > Category hierarchies
- Menu item: EcoResCategoryHierarchyListPage
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/europe/transfer-transactions-intrastat; https://learn.microsoft.com/dynamics365/finance/public-sector/derived-financial-hierarchies-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/set-up-derived-financial-hierarchy-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/classify-product-category-hierarchies; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-hierarchy-product-classification

#### Define supplementary product hierarchies (40.10.020.710.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Commerce
- Menu path: Product information management > Setup > Categories and attributes > Category hierarchies
- Menu item: EcoResCategoryHierarchyListPage
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/europe/transfer-transactions-intrastat; https://learn.microsoft.com/dynamics365/finance/public-sector/derived-financial-hierarchies-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/set-up-derived-financial-hierarchy-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/classify-product-category-hierarchies; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-hierarchy-product-classification

System process for define supplementary product hierarchies, grounded in the EcoResCategoryHierarchyListPage form.

Test cases:

- `40.10.020.710.100.100` Create and configure the record — Test case: create and configure the record.
- `40.10.020.710.100.200` Use Associate hierarchy type — Test case: use associate hierarchy type.
- `40.10.020.710.100.300` Use Translations — Test case: use translations.
- `40.10.020.710.100.400` Delete the record — Test case: delete the record.

### Define a channel navigation hierarchy in Dynamics 365 Commerce (40.10.020.720)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Channel setup > Channel navigation categories
- Menu item: RetailNavigationHierarchyManagement
- Functional area: Functional areas > Operations > Item management

#### Define a channel navigation hierarchy (40.10.020.720.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Channel setup > Channel navigation categories
- Menu item: RetailNavigationHierarchyManagement
- Functional area: Functional areas > Operations > Item management

System process for define a channel navigation hierarchy, grounded in the RetailNavigationHierarchyManagement form.

Test cases:

- `40.10.020.720.100.100` Create a channel navigation category hierarchy — Test case: create a channel navigation category hierarchy.
- `40.10.020.720.100.200` Add category nodes to the hierarchy — Test case: add category nodes to the hierarchy.

#### Create and maintain charge code in Dynamics 365 Supply Chain Management (40.10.020.720.210)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Supply Chain Management
- Menu path: Retail and Commerce > Channel setup > Charges > Charge codes
- Menu item: MarkupTable_Cust
- Functional area: Functional areas > Operations > Item management

Use the cached Charges codes page to create, review, and maintain charge code setup for Supply Chain Management. Ask which business policy owns this setup, which values users must standardize, who can approve changes, and how downstream channels or transactions consume the configured value. Listen for duplicate manual lists, unclear ownership, inconsistent descriptions, missing tax or posting context, or values that are changed directly in production without review.

Test cases:

- `40.10.020.720.210.100` Create charge code — Prerequisite: open Charges codes from the captured menu path and use one concrete objective: Create charge code. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.10.020.720.210.200` View charge code — Prerequisite: open Charges codes from the captured menu path and use one concrete objective: View charge code. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.10.020.720.210.300` Update charge code — Prerequisite: open Charges codes from the captured menu path and use one concrete objective: Update charge code. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.10.020.720.210.400` Translations — Prerequisite: open Charges codes from the captured menu path and use one concrete objective: Translations. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.10.020.720.210.500` External codes — Prerequisite: open Charges codes from the captured menu path and use one concrete objective: External codes. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `40.10.020.720.210.600` Delete charge code — Prerequisite: open Charges codes from the captured menu path and use one concrete objective: Delete charge code. Stay within cached profile controls and stop at any uninspected dialog boundary.

### Define product families in Dynamics 365 Sales (40.10.020.800)

- Work item type: Scenario
- Type: Setup
- Status: 30 - Updated
- Module: Product information management
- Products: Sales
- Menu path: Sales Hub > Sales > Collateral > Products
- Menu item: &pagetype=entitylist&etn=product&viewid=44aeb57e-840f-4026-b898-24b261493c3c&viewType=1039
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/en-us/dynamics365/sales/create-product-family

Organize related offerings into root and child product families in Dynamics 365 Sales. Use Sales Hub to create a Draft family with its Name and Product ID, select an existing Parent for a child family, review the relationship through Parent and Hierarchy Path, and maintain the name of a Draft family. Product and bundle maintenance, product-property definitions, reparenting and publication are separate activities.

#### Define product families (40.10.020.800.100)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Product information management
- Products: Sales
- Menu path: Sales Hub > Sales > Collateral > Products
- Menu item: &pagetype=entitylist&etn=product&viewid=44aeb57e-840f-4026-b898-24b261493c3c&viewType=1039
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/en-us/dynamics365/sales/create-product-family

Organize sales offerings into parent and child product families before related products and bundles are maintained. An authorized product catalog administrator performs this when an assortment is introduced or its naming needs correction. In Sales Hub, open Products under Sales and Collateral. Use Add Family to enter the required Name and Product ID in the quick-create dialog. Select an existing Parent only when the new family belongs beneath another family. Review the saved relationship through the list Hierarchy Path and the Product main form Parent field. Maintain the Name of a Draft family while preserving its Product ID and Parent. Product-property definitions and publication are separate activities. Questions to ask include how teams decide which offerings belong together, who approves a new parent-child grouping, and which downstream teams need notice when a family name changes. Listen for indicators such as overlapping assortment ownership, inconsistent names across sales channels, and requests to change a parent rather than correct a name.

Test cases:

- `40.10.020.800.100.010` Create a root product family in Dynamics 365 Sales — Prerequisites: Use an authorized Sales role or equivalent operation-specific Product permissions. Read and Create access; start with no family row selected. Bind fresh approved Name and Product ID values of at most 100 characters, check collisions, and obtain execution approval; retained fixture approval is consumed. No parent family, Unit Group, Default Unit or Price List is required for this evidenced root-family variant.
- `40.10.020.800.100.020` Create a child product family in Dynamics 365 Sales — Prerequisites: Use an authorized Sales role or equivalent operation-specific Product permissions. Read, Create and appropriate Product lookup-association access. An approved existing Draft parent @rootFamilyName with Product ID @rootFamilyProductId. Bind fresh approved Name and Product ID values of at most 100 characters, check collisions, and obtain execution approval; retained fixture approval is consumed. The parent is conditional input for this child case, not a prerequisite to creating a root family.
- `40.10.020.800.100.030` View a product family hierarchy in Dynamics 365 Sales — Prerequisites: Use an authorized Sales role or equivalent operation-specific Product permissions. Read access and an approved existing Draft child with known Name, Product ID, Parent and expected Hierarchy Path. Bind @childFamilyName, @childFamilyProductId and @rootFamilyName to that fixture. Do not edit or save during this case.
- `40.10.020.800.100.040` Update a draft product family name in Dynamics 365 Sales — Prerequisites: Use an authorized Sales role or equivalent operation-specific Product permissions. Read and Write access. An approved Draft child with known before-images and a different approved @updatedFamilyName of at most 100 characters. Obtain fresh execution approval and check the new name for collisions. Preserve Product ID and Parent; reparenting, active-family revision and publication are outside this case.
- `40.10.020.800.100.100` Create and configure the record — Test case: create and configure the record.
- `40.10.020.800.100.200` Use Associate hierarchy type — Test case: use associate hierarchy type.
- `40.10.020.800.100.300` Use Translations — Test case: use translations.
- `40.10.020.800.100.400` Delete the record — Test case: delete the record.

## Define product attributes (40.10.040.000)

- Work item type: Process
- Type: Master data
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 2.1.1 Manage product and service portfolio
- Functional area: Business process catalog > Design to retire

### Create attribute types in Dynamics 365 Supply Chain Management (40.10.040.100)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Categories and attributes > Attribute types
- Menu item: EcoResAttributeType
- Functional area: Functional areas > Operations > Item management

An attribute type identifies the type of data that can be entered for a specific attribute, such as a monitory currency, decimal, text, or a yes/no selection.

#### Create a product attribute type (40.10.040.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Categories and attributes > Attribute types
- Menu item: EcoResAttributeType
- Functional area: Functional areas > Operations > Item management

System process derived from the EcoResAttributeType form: create a product attribute type.

Test cases:

- `40.10.040.100.100.100` Create an attribute type — Test case: create an attribute type.
- `40.10.040.100.100.200` Delete an attribute type — Test case: delete an attribute type.

#### Define fixed-list values for an attribute type (40.10.040.100.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Categories and attributes > Attribute types
- Menu item: EcoResAttributeType
- Functional area: Functional areas > Operations > Item management

System process derived from the EcoResAttributeType form: define fixed-list values for an attribute type.

Test cases:

- `40.10.040.100.200.100` Add enumeration values — Test case: add enumeration values.
- `40.10.040.100.200.200` Reorder enumeration values — Test case: reorder enumeration values.

#### Translate an attribute type (40.10.040.100.300)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Categories and attributes > Attribute types
- Menu item: EcoResAttributeType
- Functional area: Functional areas > Operations > Item management

System process derived from the EcoResAttributeType form: translate an attribute type.

Test cases:

- `40.10.040.100.300.100` Add an attribute type translation — Test case: add an attribute type translation.

### Create Attribute Types in Dynamics 365 Business Central (40.10.040.101)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Item management

Search for Item attributes and create a new. Update the Name, type and values of the item attributes and close to save the attribute

### Create attributes in Dynamics 365 Supply Chain Management (40.10.040.200)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Categories and attributes > Attributes
- Menu item: EcoResAttribute
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/commerce/category-management-product-creation; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-price-attributes-setup

Attributes provide a way to describe products and their characteristics through user-defined fields. Examples include memory size, hard disk capacity, and Energy Star compliance.

#### Create and configure a product attribute (40.10.040.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Categories and attributes > Attributes
- Menu item: EcoResAttribute
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/commerce/category-management-product-creation; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-price-attributes-setup

System process derived from the EcoResAttribute form: create and configure a product attribute.

Test cases:

- `40.10.040.200.100.100` Create a product attribute — Test case: create a product attribute.
- `40.10.040.200.100.200` Delete a product attribute — Test case: delete a product attribute.

#### Define attribute types (40.10.040.200.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Categories and attributes > Attributes
- Menu item: EcoResAttribute
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/commerce/category-management-product-creation; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-price-attributes-setup

System process derived from the EcoResAttribute form: define attribute types.

Test cases:

- `40.10.040.200.200.100` Create an attribute type — Test case: create an attribute type.

#### Maintain attribute translations (40.10.040.200.300)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Categories and attributes > Attributes
- Menu item: EcoResAttribute
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/commerce/category-management-product-creation; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-price-attributes-setup

System process derived from the EcoResAttribute form: maintain attribute translations.

Test cases:

- `40.10.040.200.300.100` Add an attribute translation — Test case: add an attribute translation.

### Create Attributes in Dynamics 365 Business Central (40.10.040.201)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Item management

Add new item attributes, by searching for item attributes page. Then assign the attributes in Item card.

### Set attribute groups in Dynamics 365 Commerce (40.10.040.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Commerce
- Menu path: Attribute groups
- Menu item: EcoResAttributeGroup
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/commerce/tasks/define-channel-attributes; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-price-attributes-setup

An attribute group is used to group the individual attributes of a component or subcomponent in a product configuration model. An attribute can be included in more than one attribute group. Attribute groups can help users configure products, because the various selections are arranged in a specific context. Attribute groups can be assigned to categories or channels. You can also set default values for attributes in an attribute group.

#### Set attribute groups (40.10.040.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Commerce
- Menu path: Attribute groups
- Menu item: EcoResAttributeGroup
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/commerce/tasks/define-channel-attributes; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-price-attributes-setup

System process for set attribute groups, grounded in the EcoResAttributeGroup form.

Test cases:

- `40.10.040.300.100.100` Create and configure the record — Test case: create and configure the record.
- `40.10.040.300.100.200` Use Translate — Test case: use translate.
- `40.10.040.300.100.300` Delete the record — Test case: delete the record.

#### Create and configure an attribute group in Dynamics 365 Supply Chain Management (40.10.040.300.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Categories and attributes > Attribute groups
- Menu item: EcoResAttributeGroup
- Functional area: Functional areas > Operations > Item management

Create an attribute group and maintain its user-facing description, friendly name, and help text. Ask which attributes belong together, which users or channels consume the group, and which terminology must be localized. Listen for overlapping groups, unclear ownership, inconsistent user guidance, and downstream experiences that depend on stable group membership.

Test cases:

- `40.10.040.300.200.100` Create an attribute group — Prerequisite: provide approved values for @name and required @friendlyName; optionally provide @description and @helpText. Create and save one attribute group.
- `40.10.040.300.200.200` Delete an attribute group — Prerequisite: @name identifies a disposable attribute group and deletion is explicitly approved. Select it and invoke the captured Delete action.
- `40.10.040.300.200.300` Open translations for an attribute group — For exact existing @name, use Translate and the documented Text translation fields. Change only explicitly requested text on an exactly identified existing language; preserve other languages/fields. Missing language selector, new-language insertion and commit bindings remain exact holds. Reopening/comparing is required, not evidence that a guessed Save completed.
- `40.10.040.300.200.400` Attempt to create an attribute group without a friendly name — Prerequisite: provide @name and intentionally omit the profile-confirmed required Friendly name. Attempt to save the new attribute group.
- `40.10.040.300.200.500` Prepare requested attribute group members — Use the documented Attributes/Add and typed Default value scope for exact existing group/attributes. The selection/confirmation and child persistence contract remains held; this prefix does not certify saved membership or satisfy channel publishing.

### Assign product attributes to procurement categories in Dynamics 365 Supply Chain Management (40.10.040.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Categories and attributes > Attributes
- Menu item: EcoResAttribute
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/commerce/category-management-product-creation; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-price-attributes-setup

This scenario involves linking attributes to procurement categories to support purchasing processes and reporting. Dynamics 365 finance and operations apps enables assignment of relevant attributes to categories for better classification.

#### Assign product attributes to procurement categories (40.10.040.400.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Categories and attributes > Attributes
- Menu item: EcoResAttribute
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/commerce/category-management-product-creation; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-price-attributes-setup

System process for assign product attributes to procurement categories, grounded in the EcoResAttribute form.

Test cases:

- `40.10.040.400.100.100` Create and configure the record — Test case: create and configure the record.
- `40.10.040.400.100.200` Use Translate — Test case: use translate.
- `40.10.040.400.100.300` Use Filter settings — Test case: use filter settings.
- `40.10.040.400.100.400` Delete the record — Test case: delete the record.

#### Configure and maintain product entity attribute table field associations in Dynamics 365 Supply Chain Management (40.10.040.400.410)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Categories and attributes > Product entity attribute table field associations
- Menu item: EcoResProductEntityAttributeTableFieldAssociation
- Functional area: Functional areas > Operations > Item management

Product entity attribute table field associations map supported product-related application fields to product attributes and attribute types. The configuration provides a controlled bridge between structured product data and the attribute model so product information can be generated or populated consistently for supported downstream uses.

Before configuration, define the relevant attributes and attribute types and confirm the product-data scope that the association is intended to expose. Review the available table and field choices and agree on semantic equivalence between the source field and target attribute; similar names alone are not sufficient. Treat generation and value creation as governed data operations, and establish ownership for reruns, reconciliation, and handling changes to the source field or attribute definition.

The associations are consumed by the form's Generate and Create values operations to establish mappings and populate product attribute values. Validate a small representative mapping first, compare generated values with the source product records, and confirm that no duplicate or misleading attributes are created. Review changes with product-data and integration owners because an incorrect association can propagate inconsistent values across products, exports, classifications, or any channel and pricing processes that consume those attributes. Use the captured Product entity attribute table field associations page to maintain configuration within inspected controls. Captured controls include: Save, Delete, Generate, Create values.

Test cases:

- `40.10.040.400.410.100` Delete Product entity attribute table field associations — Prerequisite: open the committed Product entity attribute table field associations surface in USMF. Verify one objective: delete product entity attribute table field associations and stop at the captured boundary; do not infer uninspected dialogs, confirmation, persistence, validation, or business outcomes.
- `40.10.040.400.410.200` Update Product entity attribute table field associations — Retain the association maintenance requirement but do not rename the Table name/Field name identity. Named Generate/Create values still need actual selection/arguments/commit/output evidence; read-only observations do not satisfy them. This generic Update route must stop before any mutation or Save.

### Assign product attribute to product variants in Dynamics 365 Supply Chain Management (40.10.040.500)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Categories and attributes > Attributes
- Menu item: EcoResAttribute
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/commerce/category-management-product-creation; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-price-attributes-setup

Product variants (e.g., size, color) can be differentiated by attributes. Dynamics 365 finance and operations apps supports assigning attributes to variants for detailed tracking and reporting.

#### Assign product attribute to product variants (40.10.040.500.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Categories and attributes > Attributes
- Menu item: EcoResAttribute
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/commerce/category-management-product-creation; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-price-attributes-setup

System process for assign product attribute to product variants, grounded in the EcoResAttribute form.

Test cases:

- `40.10.040.500.100.100` Create and configure the record — Test case: create and configure the record.
- `40.10.040.500.100.200` Use Translate — Test case: use translate.
- `40.10.040.500.100.300` Use Filter settings — Test case: use filter settings.
- `40.10.040.500.100.400` Delete the record — Test case: delete the record.

### Assign product attribute to product category in Dynamics 365 Supply Chain Management or Dynamics 365 Commerce (40.10.040.600)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Categories and attributes > Attributes
- Menu item: EcoResAttribute
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/commerce/category-management-product-creation; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-price-attributes-setup

#### Assign product attribute to product category (40.10.040.600.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Categories and attributes > Attributes
- Menu item: EcoResAttribute
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/commerce/category-management-product-creation; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-price-attributes-setup

System process for assign product attribute to product category, grounded in the EcoResAttribute form.

Test cases:

- `40.10.040.600.100.100` Create and configure the record — Test case: create and configure the record.
- `40.10.040.600.100.200` Use Translate — Test case: use translate.
- `40.10.040.600.100.300` Use Filter settings — Test case: use filter settings.
- `40.10.040.600.100.400` Delete the record — Test case: delete the record.

### Assign product attributes to retail channels in Dynamics 365 Commerce (40.10.040.650)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Commerce
- Menu path: Product information management > Setup > Categories and attributes > Attributes
- Menu item: EcoResAttribute
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/commerce/category-management-product-creation; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-price-attributes-setup

#### Assign product attributes to retail channels (40.10.040.650.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Commerce
- Menu path: Product information management > Setup > Categories and attributes > Attributes
- Menu item: EcoResAttribute
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/commerce/category-management-product-creation; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-price-attributes-setup

System process for assign product attributes to retail channels, grounded in the EcoResAttribute form.

Test cases:

- `40.10.040.650.100.100` Create and configure the record — Test case: create and configure the record.
- `40.10.040.650.100.200` Use Translate — Test case: use translate.
- `40.10.040.650.100.300` Use Filter settings — Test case: use filter settings.
- `40.10.040.650.100.400` Delete the record — Test case: delete the record.

### Assign product attributes to released product in Dynamics 365 Supply Chain Management (40.10.040.700)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Categories and attributes > Attributes
- Menu item: EcoResAttribute
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/commerce/category-management-product-creation; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-price-attributes-setup

Attributes can be assigned to products that are released and available for use or sale. Dynamics 365 finance and operations apps supports this for detailed product management.

#### Assign product attributes to released product (40.10.040.700.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Categories and attributes > Attributes
- Menu item: EcoResAttribute
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/commerce/category-management-product-creation; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-price-attributes-setup

System process for assign product attributes to released product, grounded in the EcoResAttribute form.

Test cases:

- `40.10.040.700.100.100` Create and configure the record — Test case: create and configure the record.
- `40.10.040.700.100.200` Use Translate — Test case: use translate.
- `40.10.040.700.100.300` Use Filter settings — Test case: use filter settings.
- `40.10.040.700.100.400` Delete the record — Test case: delete the record.

### Maintain engineering attributes in Dynamics 365 Supply Chain Management (40.10.040.800)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Engineering attributes
- Menu item: EngChgAttribute
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/engineering-attributes-and-search

Engineering attributes are technical specifications used in manufacturing and product design. Dynamics 365 finance and operations apps allows for maintaining and updating these attributes for accurate product records.

#### Maintain engineering attributes (40.10.040.800.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Engineering attributes
- Menu item: EngChgAttribute
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/engineering-attributes-and-search

System process for maintain engineering attributes, grounded in the EngChgAttribute form.

Test cases:

- `40.10.040.800.100.100` Create and configure the record — Test case: create and configure the record.
- `40.10.040.800.100.200` Use Translate — Test case: use translate.
- `40.10.040.800.100.300` Delete the record — Test case: delete the record.

### Update product attribute values in Dynamics 365 Supply Chain Management (40.10.040.900)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Categories and attributes > Attributes
- Menu item: EcoResAttribute
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/commerce/category-management-product-creation; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-price-attributes-setup

This scenario covers changing attribute values for products as specifications or requirements change. Dynamics 365 finance and operations apps supports updating attribute values for accurate product data.

#### Update product attribute values (40.10.040.900.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Categories and attributes > Attributes
- Menu item: EcoResAttribute
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/commerce/category-management-product-creation; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-price-attributes-setup

System process for update product attribute values, grounded in the EcoResAttribute form.

Test cases:

- `40.10.040.900.100.100` Create and configure the record — Test case: create and configure the record.
- `40.10.040.900.100.200` Use Translate — Test case: use translate.
- `40.10.040.900.100.300` Use Filter settings — Test case: use filter settings.
- `40.10.040.900.100.400` Delete the record — Test case: delete the record.

### Remove product attribute values in Dynamics 365 Supply Chain Management (40.10.040.950)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Categories and attributes > Attributes
- Menu item: EcoResAttribute
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/commerce/category-management-product-creation; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-price-attributes-setup

This involves deleting or clearing attribute values when they are no longer relevant. Dynamics 365 finance and operations apps allows for removal of attribute values to keep product data current.

#### Remove product attribute values (40.10.040.950.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Categories and attributes > Attributes
- Menu item: EcoResAttribute
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/commerce/category-management-product-creation; https://learn.microsoft.com/dynamics365/supply-chain/unified-pricing-management/upm-price-attributes-setup

System process for remove product attribute values, grounded in the EcoResAttribute form.

Test cases:

- `40.10.040.950.100.100` Create and configure the record — Test case: create and configure the record.
- `40.10.040.950.100.200` Use Translate — Test case: use translate.
- `40.10.040.950.100.300` Use Filter settings — Test case: use filter settings.
- `40.10.040.950.100.400` Delete the record — Test case: delete the record.

## Develop product catalogs (40.10.070.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- APQC: 2.1.1 Manage product and service portfolio
- Functional area: Business process catalog > Design to retire

### Define a product hierarchy to organize products for promotions in Dynamics 365 Commerce (40.10.070.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Commerce
- Menu path: Product information management > Setup > Categories and attributes > Category hierarchies
- Menu item: EcoResCategoryHierarchyListPage
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/europe/transfer-transactions-intrastat; https://learn.microsoft.com/dynamics365/finance/public-sector/derived-financial-hierarchies-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/set-up-derived-financial-hierarchy-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/classify-product-category-hierarchies; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-hierarchy-product-classification

#### Define a product hierarchy to organize products for promotions (40.10.070.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Commerce
- Menu path: Product information management > Setup > Categories and attributes > Category hierarchies
- Menu item: EcoResCategoryHierarchyListPage
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/europe/transfer-transactions-intrastat; https://learn.microsoft.com/dynamics365/finance/public-sector/derived-financial-hierarchies-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/set-up-derived-financial-hierarchy-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/classify-product-category-hierarchies; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-hierarchy-product-classification

System process for define a product hierarchy to organize products for promotions, grounded in the EcoResCategoryHierarchyListPage form.

Test cases:

- `40.10.070.100.100.100` Create and configure the record — Test case: create and configure the record.
- `40.10.070.100.100.200` Use Associate hierarchy type — Test case: use associate hierarchy type.
- `40.10.070.100.100.300` Use Translations — Test case: use translations.
- `40.10.070.100.100.400` Delete the record — Test case: delete the record.

### Define a product hierarchy to organize products for sales orders in Dynamics 365 Supply Chain Management (40.10.070.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Categories and attributes > Category hierarchies
- Menu item: EcoResCategoryHierarchyListPage
- Functional area: Functional areas > Customer experience > Sales execution > Order entry
- References: https://learn.microsoft.com/dynamics365/finance/localizations/europe/transfer-transactions-intrastat; https://learn.microsoft.com/dynamics365/finance/public-sector/derived-financial-hierarchies-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/set-up-derived-financial-hierarchy-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/classify-product-category-hierarchies; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-hierarchy-product-classification

This scenario involves creating and maintaining a structured product hierarchy (such as category trees) to organize products for sales processes. In Dynamics 365 finance and operations apps, product hierarchies enable efficient product selection, pricing, reporting, and management within sales orders. Hierarchies can be used to group products by type, function, or other logical structures, supporting streamlined order entry and analytics.

#### Define a product hierarchy to organize products for sales orders (40.10.070.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Categories and attributes > Category hierarchies
- Menu item: EcoResCategoryHierarchyListPage
- Functional area: Functional areas > Customer experience > Sales execution > Order entry
- References: https://learn.microsoft.com/dynamics365/finance/localizations/europe/transfer-transactions-intrastat; https://learn.microsoft.com/dynamics365/finance/public-sector/derived-financial-hierarchies-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/set-up-derived-financial-hierarchy-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/classify-product-category-hierarchies; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-hierarchy-product-classification

System process for define a product hierarchy to organize products for sales orders, grounded in the EcoResCategoryHierarchyListPage form.

Test cases:

- `40.10.070.200.100.100` Create and configure the record — Test case: create and configure the record.
- `40.10.070.200.100.200` Use Associate hierarchy type — Test case: use associate hierarchy type.
- `40.10.070.200.100.300` Use Translations — Test case: use translations.
- `40.10.070.200.100.400` Delete the record — Test case: delete the record.

### Define a product hierarchy to organize products on an eCommerce site in Dynamics 365 Commerce (40.10.070.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Commerce
- Menu path: Product information management > Setup > Categories and attributes > Category hierarchies
- Menu item: EcoResCategoryHierarchyListPage
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/europe/transfer-transactions-intrastat; https://learn.microsoft.com/dynamics365/finance/public-sector/derived-financial-hierarchies-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/set-up-derived-financial-hierarchy-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/classify-product-category-hierarchies; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-hierarchy-product-classification

#### Define a product hierarchy to organize products on an eCommerce site (40.10.070.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Commerce
- Menu path: Product information management > Setup > Categories and attributes > Category hierarchies
- Menu item: EcoResCategoryHierarchyListPage
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/europe/transfer-transactions-intrastat; https://learn.microsoft.com/dynamics365/finance/public-sector/derived-financial-hierarchies-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/set-up-derived-financial-hierarchy-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/classify-product-category-hierarchies; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-hierarchy-product-classification

System process for define a product hierarchy to organize products on an ecommerce site, grounded in the EcoResCategoryHierarchyListPage form.

Test cases:

- `40.10.070.300.100.100` Create and configure the record — Test case: create and configure the record.
- `40.10.070.300.100.200` Use Associate hierarchy type — Test case: use associate hierarchy type.
- `40.10.070.300.100.300` Use Translations — Test case: use translations.
- `40.10.070.300.100.400` Delete the record — Test case: delete the record.

### Determine how products are organized for procurement in Dynamics 365 Supply Chain Management (40.10.070.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Categories > Procurement categories
- Menu item: ProcCategoryHierarchyManagement
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/gb-00002-item-sales-tax-groups-reverse-charge-vat; https://learn.microsoft.com/dynamics365/finance/public-sector/procurement-sourcing-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/approve-vendors-specific-procurement-categories; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-procurement-catalog

This scenario covers the setup and management of procurement categories and catalog structures to support purchasing processes. In Dynamics 365 finance and operations apps, procurement categories help classify products for sourcing, approval workflows, and spend analysis. Proper organization ensures efficient procurement, compliance, and reporting.

#### Organize products into a procurement category hierarchy (40.10.070.400.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Categories > Procurement categories
- Menu item: ProcCategoryHierarchyManagement
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/gb-00002-item-sales-tax-groups-reverse-charge-vat; https://learn.microsoft.com/dynamics365/finance/public-sector/procurement-sourcing-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/approve-vendors-specific-procurement-categories; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-procurement-catalog

System process for organize products into a procurement category hierarchy, grounded in the ProcCategoryHierarchyManagement form.

Test cases:

- `40.10.070.400.100.100` Maintain the procurement category hierarchy — Test case: maintain the procurement category hierarchy.

#### Create and configure solicitation type in Dynamics 365 Finance and Operations (40.10.070.400.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Request for quotation > Solicitation type
- Menu item: PurchRFQSolicitationType
- Functional area: Functional areas > Operations > Item management

Use the cached Solicitation type surface to create and configure solicitation type in Dynamics 365 Finance and Operations. Stay within profile-confirmed controls and stop at uncaptured dialog boundaries.

Test cases:

- `40.10.070.400.310.100` Create solicitation type — Perform the profile-supported objective: Create solicitation type. Do not infer any continuation beyond controls captured in the cached profile.
- `40.10.070.400.310.200` View solicitation type — Perform the profile-supported objective: View solicitation type. Do not infer any continuation beyond controls captured in the cached profile.
- `40.10.070.400.310.300` Delete solicitation type — Perform the profile-supported objective: Delete solicitation type. Do not infer any continuation beyond controls captured in the cached profile.

### Design product store layout (Planogram) with an integration to a third party system in Dynamics 365 Commerce (40.10.070.500)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Commerce
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

### Determine site navigation for an ecommerce site in Dynamics 365 Supply Chain Management (40.10.070.600)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Commerce

### Add or remove products from catalog in Dynamics 365 Commerce (40.10.070.700)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Catalogs and assortments > All catalogs
- Menu item: RetailCatalogs
- Functional area: Functional areas > Operations > Item management

#### Add or remove products from a catalog (40.10.070.700.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Catalogs and assortments > All catalogs
- Menu item: RetailCatalogs
- Functional area: Functional areas > Operations > Item management

System process for add or remove products from a catalog, grounded in the RetailCatalogs form.

Test cases:

- `40.10.070.700.100.100` Add products to the catalog — Test case: add products to the catalog.
- `40.10.070.700.100.200` Remove products from the catalog — Test case: remove products from the catalog.

#### Inspect Retail and Commerce > Products and categories > Vendor catalog import > Vendor's product numbers (40.10.070.700.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Commerce
- Menu path: Retail and Commerce > Products and categories > Vendor catalog import > Vendor's product numbers
- Menu item: &mi=Display:RetailCustVendExternalItem_Vend
- Functional area: Functional areas > Operations > Item management

Read-only inspection of Retail and Commerce > Products and categories > Vendor catalog import > Vendor's product numbers through &mi=Display:RetailCustVendExternalItem_Vend. Commerce vendor/item external product identifier definition supporting catalog products; no vendor/item creation. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `40.10.070.700.110.100` Read Retail and Commerce > Products and categories > Vendor catalog import > Vendor's product numbers — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Use Grid/CustVendExternalItem_ExternalItemId, CustVendExternalItem_ItemId and CustVendExternalItem_CustVendRelation to resolve caller company/vendor/item/external-number identity. ItemName and ModuleRelationName are display comparisons. - 3. Compare ExternalDescription_ExternalItemId, ExternalDescription_ExternalItemTxt multiline text, Description_Description and Description_ABCCategory distinctly. ABC actual mapping is None0/A1/B2/C3; None is an observation, not policy. - 4. Thirteen inventory dimensions are shown only as Links: configuration, size, color, style, version, site, warehouse, batch, location, serial, status, license plate and owner. No value/setter/lookup is exposed for those links in these responses. - 5. Return actual values and complete matched scope, or exact missing/ambiguous/different identity; leave configuration unchanged without New, reference application, Save, OK, generation or activation.
- `40.10.070.700.110.110` Prepare: Named header and supported entry source — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-vendor-s-product-numbers version: "2.0-pilot" description: "Use when configuring, maintaining, or verifying Vendor's product numbers in Commerce." metadata: kind: "deliverable-skill" schemaVersion: "2.0-pilot" effectiveId: "d6689987c58260v0" microsoftId: "d6689987c58260v0" deliverableType: "Configuration" executionStatus: "blocked-evidence" publicationReadiness: "draft" statusReasonCodes: [] products: ["Commerce"] sourceEnvironment: "https://finance.sandbox.operations.dynamics.com" sourceProductVersion: "10.0.48 (10.0.2645.111)" sourcePlatformVersion: "Update72 (7.0.7996.102)" sourceVersionObservedAt: "2026-09-30T04:06:30Z" aliases: ["d6689987c58260v0", "Retail and Commerce > Products and categories > Vendor catalog import > Vendor's product numbers"] ---  # Retail and Commerce > Products and categories > Vendor catalog import > Vendor's product numbers  ## Description  Vendor's product numbers defines reusable Retail and Commerce values or rules that users select when completing related setup and business processes. Organizations configure vendor's product numbers when standardized choices are needed for consistent processing, classification, control, or reporting.  Before configuration, agree the naming convention, ownership, allowed scope, and criteria for creating, changing, or retiring entries. Confirm prerequisite records and localization or feature applicability where relevant. Keep the list concise and unambiguous so users can distinguish active choices and avoid duplicate or obsolete values that fragment reporting or produce inconsistent transaction behavior.  Validate vendor's product numbers by creating or reviewing a representative entry, reopening it to confirm the saved values, and testing that it can be selected in an appropriate Retail and Commerce scenario. Confirm that the resulting transaction, document, calculation, inquiry, or report reflects the intended choice without changing production data solely for testing. Review the configuration when policies, organizational structures, regulatory requirements, channels, or downstream processes change.  ## Used by business processes  ## Source qualification  Detailed context-scoped source is supplied below. Existing execution/readiness gates remain unchanged; wider intent and unresolved requested branches retain their own precise boundaries.  ## Execution contract  Menu path: `Retail and Commerce > Products and categories > Vendor catalog import > Vendor's product numbers` Menu item: `&mi=Display:RetailCustVendExternalItem_Vend`  ## Grounded source scope  Require caller-approved `@company`, the named operation, complete existing-record or requested new-definition identity and only its explicit inputs. Preserve omission versus intentional blank, false and zero. Accepted catalog Description and retained richer/fallback business copy are distinct; neither is rewritten. Keep existing metadata execution/readiness authority and all target configuration/localization/feature gates. Source authoring is not execution permission or an approved owning graph.  Read uses the exact accepted menu/context and freshly resolved unique full identity, including actual parent, period, report/design, module/reference or company discriminators. Missing or ambiguous identities remain explicit discrepancies, not a first-row choice or a new fixture. Filtering clears marks; specify the intended marking and inspect actual returned state rather than assume an Unmarked request was honored. Read/inspection does not commit, generate, apply references or trigger business effects.  Readonly ReferenceGroup wrappers and child display inputs/Links are not raw setters. HasLookup does not establish editability or compatibility. Resolve exact approved reference through its actual context-specific lookup and descriptive identity, fresh pagination/row resolution and actual parent application; unresolved application stays a precise requested-branch hold. Null/omitted editability is unknown. A named positive New header remains positive source even without historical Save; empty buffers/zeroes/current policy values are not defaults or persistence. Child entry, selected-record lifecycle, owner, domain and application gaps do not erase basic header source.  The candidate procedures below describe bounded source-supported preparation, not a write/replay recipe. Future mutation requires separate authorization for the exact target/payload, current editable required controls, genuine commit control and independently reselected full-identity/all-requested-value comparison plus omitted-field before-images. Client options use actual OK, task dialogs their actual Ok, image content has no supported upload contract, and parameter/number mappings do not acquire a generic Save guarantee. Preserve warnings/errors/uncertain effects and stop without retry, silent field removal, policy default, reference substitution or transport switch.  ## Retained target gates  - Products MS BPC: `Commerce` - Configuration keys MS BPC: `Retail`  ## Explicit inputs  | Input | Type/scope | Binding | | --- | --- | --- | | `@company` | explicit authorized scope | Observed CCUS is not a default; preserve any wider actual setting scope. | | `@vendorItemIdentity` | required full scope object | Company/vendor/item/external-number and actual dimension discriminators if applicable; no assumed external-number uniqueness. | | `@item` | required existing reference | Item_ItemId actual required lookup, not opened here. | | `@vendor` | required existing reference | CustVendRelation_CustVendRelation actual required lookup; accepted _Vend menu is vendor context only. | | `@externalNumber` | explicit optional string | ExternalDescription_ExternalItemId is not marked required by current UI source. | | `@externalText` | optional multiline string | ExternalDescription_ExternalItemTxt distinct from Description_Description. | | `@description` | optional string | Description_Description, not accepted business-copy rewrite. | | `@abcCategory` | explicit enum / optional | Description_ABCCategory None0/A1/B2/C3; thirteen inventory-dimension Links are not inputs. |  ## Specific source boundaries  Vendor _Vend menu, two REQUIRED references and distinct optional external number/text/Description/ABC. Thirteen dimensions are Links only; no raw dimension setters, customer alias or invented external-number requirement/uniqueness.  ### Exact context-scoped Read  Operation key: `source:d6689987c58260v0:read`  Expected result: An exact vendor/item external reference with separate external number/text, description and ABC classification. Do not report changed product master names, customer references or vendor catalog processing.  - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Use Grid/CustVendExternalItem_ExternalItemId, CustVendExternalItem_ItemId and CustVendExternalItem_CustVendRelation to resolve caller company/vendor/item/external-number identity. ItemName and ModuleRelationName are display comparisons. - 3. Compare ExternalDescription_ExternalItemId, ExternalDescription_ExternalItemTxt multiline text, Description_Description and Description_ABCCategory distinctly. ABC actual mapping is None0/A1/B2/C3; None is an observation, not policy. - 4. Thirteen inventory dimensions are shown only as Links: configuration, size, color, style, version, site, warehouse, batch, location, serial, status, license plate and owner. No value/setter/lookup is exposed for those links in these responses. - 5. Return actual values and complete matched scope, or exact missing/ambiguous/different identity; leave configuration unchanged without New, reference application, Save, OK, generation or activation.  ### Named header and supported entry source  Operation key: `source:d6689987c58260v0:createcandidate`  Expected result: An exact vendor/item external reference with separate external number/text, description and ABC classification. Do not report changed product master names, customer references or vendor catalog processing.  - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Actual New exposes REQUIRED Item_ItemId AND CustVendRelation_CustVendRelation, both HasLookup=true. ExternalDescription_ExternalItemId is an input but not marked required by this source; do not invent that UI requirement. - 3. Use caller-authorized vendor/item references through actual lookup contracts when available. They were not opened/applied here. The exact _Vend menu establishes vendor context, not a customer alias.

### Sync product catalogs with retail stores in Dynamics 365 Commerce (40.10.070.800)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Commerce
- Functional area: Functional areas > Operations > Item management

## Develop merchandise and assortment plans (40.10.080.000)

- Work item type: Process
- Type: Master data
- Status: 30 - Updated
- Products: Commerce
- APQC: 2.1.1 Manage product and service portfolio
- Functional area: Business process catalog > Design to retire

Allowing organizations to plan which products are offered in specific stores or channels, manage assortments, and optimize inventory for sales and promotions. Dynamics 365 Commerce provides tools for assortment planning, product grouping, and merchandising strategies to support retail operations.

### Create assortments in Dynamics 365 Commerce (40.10.080.100)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Catalogs and assortments > Assortments
- Menu item: RetailAssortmentGridView
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

#### Create an assortment (40.10.080.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Catalogs and assortments > Assortments
- Menu item: RetailAssortmentGridView
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

System process for create an assortment, grounded in the RetailAssortmentGridView form.

Test cases:

- `40.10.080.100.100.100` Create an assortment — Test case: create an assortment.
- `40.10.080.100.100.110` Typed Read: Read the exact typed definition — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. Use the exact identity, fields and negative boundaries below; a source capture is not a certification of a future runtime result.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-assortments version: 2.0-pilot description: Use to inspect the source-only typed definition for RetailAssortments; not a verified UI or execution route. metadata: kind: deliverable-skill schemaVersion: 2.0-pilot effectiveId: d6689987c132740v0 microsoftId: d6689987c132740v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Commerce entryVerified: false acceptedDescription: Assortments define which products are available for sale through selected Commerce channels during an effective period. Commerce merchandising administrators create an assortment when stores, call centers, or online channels need a governed product selection, then add products or categories and assign the intended channels. The record moves through a Draft and Published lifecycle; processing the assortment makes the resolved product availability available to channel operations, while editing a published assortment returns it to Draft for controlled republishing. Effective and expiration dates should align with catalog, seasonal, and channel plans. Administrators can copy a suitable assortment to accelerate setup and can review the resolved products before publication. Validate included and excluded products, channel assignments, dates, and publication results before operational use. Questions to ask include how product eligibility differs by channel or season, who approves assortment publication, and how emergency additions or removals are handled. Listen for indicators such as products visible in the wrong channel, expired ranges still offered, many duplicated assortments, unpublished changes, or unclear ownership between merchandising and channel teams. configurationKeys: '' countryRegionCodes: '' featureManagementKeys: '' ---  # Retail and Commerce > Catalogs and assortments > Assortments  ## Description  Assortments define which products are available for sale through selected Commerce channels during an effective period. Commerce merchandising administrators create an assortment when stores, call centers, or online channels need a governed product selection, then add products or categories and assign the intended channels. The record moves through a Draft and Published lifecycle; processing the assortment makes the resolved product availability available to channel operations, while editing a published assortment returns it to Draft for controlled republishing. Effective and expiration dates should align with catalog, seasonal, and channel plans. Administrators can copy a suitable assortment to accelerate setup and can review the resolved products before publication. Validate included and excluded products, channel assignments, dates, and publication results before operational use. Questions to ask include how product eligibility differs by channel or season, who approves assortment publication, and how emergency additions or removals are handled. Listen for indicators such as products visible in the wrong channel, expired ranges still offered, many duplicated assortments, unpublished changes, or unclear ownership between merchandising and channel teams.  ## Execution contract  Menu path: `Retail and Commerce > Catalogs and assortments > Assortments` Menu item: `RetailAssortmentGridView`  ## Typed SOURCE scope  This grounded typed SOURCE draft is nonexecutable, entryVerified=false, not an enabled Create or verified UI/transport route. The verbatim accepted Description above remains business context, not proof of executable operations. Preserve exact accepted untyped menu `RetailAssortmentGridView` WITHOUT inserting Display or normalizing the token. Configuration ``, country `` and feature `` remain original declarations, not enablement proof. No country/default gate is injected.  Literal Name `RetailAssortment`, AOT `RetailAssortmentEntity`, discovered entity set `RetailAssortments`.  Full primary key in declared order: `AssortmentID`.  | Exact field | Declared LIVE constraints | |---|---| | `AssortmentID` | {"Type": "String", "Label": "Assortment ID", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 10} | | `Name` | {"Type": "String", "Label": "Assortment name", "MaxLength": 60} | | `Status` | {"Type": "Enum", "Label": "Status", "EnumType": "RetailAssortmentStatusType", "EnumNamespace": "Microsoft.Dynamics.DataEntities"} | | `PublishedDateTime` | {"Type": "DateTime", "Label": "Submitted date"} | | `ValidTo` | {"Type": "DateTime", "Label": "Expiration date"} | | `ValidFrom` | {"Type": "DateTime", "Label": "Effective date"} |  Exact returned enum domains:  - `RetailAssortmentStatusType`: `{"Draft": 0, "Published": 1, "InProgress": 2, "Expired": 3, "UnPublishing": 4, "Publishing": 5}`  ## Global assortment header typed contract  GLOBAL FULL key ONLY AssortmentID, literal uppercase ID, REQUIRED String10, readonly-existing AND explicitly editable-on-create. Name String60 is NOT marked required. No company/dataAreaId, extra product/channel key or Description field is supplied.  Status exact enum Draft0/Published1/InProgress2/Expired3/UnPublishing4/Publishing5 has NO returned IsReadOnly marker: do NOT call it metadata-readonly. A writable-looking Status is NOT authorization for assignment, Publish/Unpublish or lifecycle completion. Header input source includes key/name ONLY; status/date assignment stays held for actual lifecycle evidence.  PublishedDateTime is labeled Submitted date, NOT publish-success time. ValidFrom/ValidTo are DateTime with NO returned required/readonly/default/timezone/ordering declarations. Preserve raw read projection only, not a claim that metadata declares these fields readonly. No date conversion, period defaults, schedule ordering or date/status writes are invented. Empty Relationships do not prove member/channel absence, resolution, availability or publication readiness.  ### Read the exact typed definition  Operation key: `source:d6689987c132740v0:read-typed-definition`  Expected result: Under a separately verified authorized read transport, return at most one exact complete key and bounded declared projection, or explicitly report missing, ambiguous or denied access. No record query or public read transport was executed or proved by this source authoring.  - 1. Require caller @assortmentIdentity with exact AssortmentID String max10, preserving literal uppercase ID. Do not add company, product/channel keys or an invented Description field. - 2. Check explicit presence of every key component, not truthiness; omission is not blank, null, default or wildcard. Preserve strings, intentional blanks and zero separately without inventing null/type acceptance or nonblank rules absent from metadata. - 3. Bind ONLY independently supported `RetailAssortments` / `RetailAssortmentEntity` read transport under separate authority. Select ONLY AssortmentID, Name, Status, PublishedDateTime, ValidFrom and ValidTo for the exact global key. - 4. Match every returned key exactly. Zero matches is missing, more than one ambiguous, denied access explicit; do not select a substitute or claim exhaustive absence from a page. Report literal scalar/DateTime values and explicit expected-value mismatches without inferring unreturned business state. - 5. Empty Relationships are not reference/member/channel resolution proof. No status forcing/date writes, Publish/Unpublish, assortment processing, product/category/channel assignment, distribution, deployment, resolved-product availability claim or parent-owner/alias/UI-route promotion.  ### Prepare omission-aware typed header inputs  Operation key: `source:d6689987c132740v0:prepare-typed-inputs`  Expected result: Retain only explicitly supplied scoped typed SOURCE values and report unresolved/out-of-scope requests. Omission remains distinct from blank, null, false and zero. This is not an enabled Create, public transport, UI setter or business operation.  - 1. Accept caller @assortmentHeaderInputs for ONLY AssortmentID String max10 and supplied Name String max60. Require AssortmentID, the only field marked IsRequired; Name is NOT marked required, with no supplied default. Report requested Status, PublishedDateTime, ValidFrom or ValidTo assignments as held/outside this header-input scope; do not silently discard them or force lifecycle state. - 2. Validate supplied string lengths and field-specific exact enum domains above. Keep all omitted values omitted; do not generate IDs, infer defaults or copy captured company/sample values. Reject invalid/unknown inputs explicitly, not by silent removal or coercion. - 3. Preserve returned readonly-existing AND editable-on-create key constraints, without enabling ordinary key Update. Absence of a flag is not a write authorization, requiredness policy or Create ban. - 4. Retain the full candidate plus explicit holds for independent exact route/reference/owner/transport/persistence review. No Save/Create/Update/Delete, action invocation, business-record query or settings change is dispatched. - 5. No status forcing/date writes, Publish/Unpublish, assortment processing, product/category/channel assignment, distribution, deployment, resolved-product availability claim or parent-owner/alias/UI-route promotion.  Use the fresh exact identity/key/company/projection contract and field validation in case 40.10.080.100.100.120 before constructing a typed Read. The pinned futureQueryShape is illustrative, not runnable parameter syntax; do not execute it unchanged or infer absent metadata flags.
- `40.10.080.100.100.120` Prepare: Prepare omission-aware typed header inputs — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-assortments version: 2.0-pilot description: Use to inspect the source-only typed definition for RetailAssortments; not a verified UI or execution route. metadata: kind: deliverable-skill schemaVersion: 2.0-pilot effectiveId: d6689987c132740v0 microsoftId: d6689987c132740v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Commerce entryVerified: false acceptedDescription: Assortments define which products are available for sale through selected Commerce channels during an effective period. Commerce merchandising administrators create an assortment when stores, call centers, or online channels need a governed product selection, then add products or categories and assign the intended channels. The record moves through a Draft and Published lifecycle; processing the assortment makes the resolved product availability available to channel operations, while editing a published assortment returns it to Draft for controlled republishing. Effective and expiration dates should align with catalog, seasonal, and channel plans. Administrators can copy a suitable assortment to accelerate setup and can review the resolved products before publication. Validate included and excluded products, channel assignments, dates, and publication results before operational use. Questions to ask include how product eligibility differs by channel or season, who approves assortment publication, and how emergency additions or removals are handled. Listen for indicators such as products visible in the wrong channel, expired ranges still offered, many duplicated assortments, unpublished changes, or unclear ownership between merchandising and channel teams. configurationKeys: '' countryRegionCodes: '' featureManagementKeys: '' ---  # Retail and Commerce > Catalogs and assortments > Assortments  ## Description  Assortments define which products are available for sale through selected Commerce channels during an effective period. Commerce merchandising administrators create an assortment when stores, call centers, or online channels need a governed product selection, then add products or categories and assign the intended channels. The record moves through a Draft and Published lifecycle; processing the assortment makes the resolved product availability available to channel operations, while editing a published assortment returns it to Draft for controlled republishing. Effective and expiration dates should align with catalog, seasonal, and channel plans. Administrators can copy a suitable assortment to accelerate setup and can review the resolved products before publication. Validate included and excluded products, channel assignments, dates, and publication results before operational use. Questions to ask include how product eligibility differs by channel or season, who approves assortment publication, and how emergency additions or removals are handled. Listen for indicators such as products visible in the wrong channel, expired ranges still offered, many duplicated assortments, unpublished changes, or unclear ownership between merchandising and channel teams.  ## Execution contract  Menu path: `Retail and Commerce > Catalogs and assortments > Assortments` Menu item: `RetailAssortmentGridView`  ## Typed SOURCE scope  This grounded typed SOURCE draft is nonexecutable, entryVerified=false, not an enabled Create or verified UI/transport route. The verbatim accepted Description above remains business context, not proof of executable operations. Preserve exact accepted untyped menu `RetailAssortmentGridView` WITHOUT inserting Display or normalizing the token. Configuration ``, country `` and feature `` remain original declarations, not enablement proof. No country/default gate is injected.  Literal Name `RetailAssortment`, AOT `RetailAssortmentEntity`, discovered entity set `RetailAssortments`.  Full primary key in declared order: `AssortmentID`.  | Exact field | Declared LIVE constraints | |---|---| | `AssortmentID` | {"Type": "String", "Label": "Assortment ID", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 10} | | `Name` | {"Type": "String", "Label": "Assortment name", "MaxLength": 60} | | `Status` | {"Type": "Enum", "Label": "Status", "EnumType": "RetailAssortmentStatusType", "EnumNamespace": "Microsoft.Dynamics.DataEntities"} | | `PublishedDateTime` | {"Type": "DateTime", "Label": "Submitted date"} | | `ValidTo` | {"Type": "DateTime", "Label": "Expiration date"} | | `ValidFrom` | {"Type": "DateTime", "Label": "Effective date"} |  Exact returned enum domains:  - `RetailAssortmentStatusType`: `{"Draft": 0, "Published": 1, "InProgress": 2, "Expired": 3, "UnPublishing": 4, "Publishing": 5}`  ## Global assortment header typed contract  GLOBAL FULL key ONLY AssortmentID, literal uppercase ID, REQUIRED String10, readonly-existing AND explicitly editable-on-create. Name String60 is NOT marked required. No company/dataAreaId, extra product/channel key or Description field is supplied.  Status exact enum Draft0/Published1/InProgress2/Expired3/UnPublishing4/Publishing5 has NO returned IsReadOnly marker: do NOT call it metadata-readonly. A writable-looking Status is NOT authorization for assignment, Publish/Unpublish or lifecycle completion. Header input source includes key/name ONLY; status/date assignment stays held for actual lifecycle evidence.  PublishedDateTime is labeled Submitted date, NOT publish-success time. ValidFrom/ValidTo are DateTime with NO returned required/readonly/default/timezone/ordering declarations. Preserve raw read projection only, not a claim that metadata declares these fields readonly. No date conversion, period defaults, schedule ordering or date/status writes are invented. Empty Relationships do not prove member/channel absence, resolution, availability or publication readiness.  ### Read the exact typed definition  Operation key: `source:d6689987c132740v0:read-typed-definition`  Expected result: Under a separately verified authorized read transport, return at most one exact complete key and bounded declared projection, or explicitly report missing, ambiguous or denied access. No record query or public read transport was executed or proved by this source authoring.  - 1. Require caller @assortmentIdentity with exact AssortmentID String max10, preserving literal uppercase ID. Do not add company, product/channel keys or an invented Description field. - 2. Check explicit presence of every key component, not truthiness; omission is not blank, null, default or wildcard. Preserve strings, intentional blanks and zero separately without inventing null/type acceptance or nonblank rules absent from metadata. - 3. Bind ONLY independently supported `RetailAssortments` / `RetailAssortmentEntity` read transport under separate authority. Select ONLY AssortmentID, Name, Status, PublishedDateTime, ValidFrom and ValidTo for the exact global key. - 4. Match every returned key exactly. Zero matches is missing, more than one ambiguous, denied access explicit; do not select a substitute or claim exhaustive absence from a page. Report literal scalar/DateTime values and explicit expected-value mismatches without inferring unreturned business state. - 5. Empty Relationships are not reference/member/channel resolution proof. No status forcing/date writes, Publish/Unpublish, assortment processing, product/category/channel assignment, distribution, deployment, resolved-product availability claim or parent-owner/alias/UI-route promotion.  ### Prepare omission-aware typed header inputs  Operation key: `source:d6689987c132740v0:prepare-typed-inputs`  Expected result: Retain only explicitly supplied scoped typed SOURCE values and report unresolved/out-of-scope requests. Omission remains distinct from blank, null, false and zero. This is not an enabled Create, public transport, UI setter or business operation.  - 1. Accept caller @assortmentHeaderInputs for ONLY AssortmentID String max10 and supplied Name String max60. Require AssortmentID, the only field marked IsRequired; Name is NOT marked required, with no supplied default. Report requested Status, PublishedDateTime, ValidFrom or ValidTo assignments as held/outside this header-input scope; do not silently discard them or force lifecycle state. - 2. Validate supplied string lengths and field-specific exact enum domains above. Keep all omitted values omitted; do not generate IDs, infer defaults or copy captured company/sample values. Reject invalid/unknown inputs explicitly, not by silent removal or coercion. - 3. Preserve returned readonly-existing AND editable-on-create key constraints, without enabling ordinary key Update. Absence of a flag is not a write authorization, requiredness policy or Create ban. - 4. Retain the full candidate plus explicit holds for independent exact route/reference/owner/transport/persistence review. No Save/Create/Update/Delete, action invocation, business-record query or settings change is dispatched. - 5. No status forcing/date writes, Publish/Unpublish, assortment processing, product/category/channel assignment, distribution, deployment, resolved-product availability claim or parent-owner/alias/UI-route promotion.  Fresh exact metadata and typed Read shape (supersedes only older field observations, never grants execution authority): { "scope": { "entitySetName": "RetailAssortments", "entityName": "RetailAssortment", "aotName": "RetailAssortmentEntity", "rootTableIsGlobal": true, "rootTableIdIsNotBusinessIdentity": 19055, "observedCompany": "CCUS", "requiredFields": [ "AssortmentID" ], "missingEnumDomains": [], "interpretation": "Absent flags are unknown, not false. MaxLength 0/2147483647 are literal observed metadata, not approved payload sizes. No returned domain is invented. RootTableId is never a reference resolver. Public inherited write acceptance was not fetched." }, "readCandidate": { "kind": "read-candidate", "enabled": false, "executed": false, "actualExplicitKeyFields": [ "AssortmentID" ], "keyTypes": { "AssortmentID": { "Type": "String", "Label": "Assortment ID", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 10 } }, "exactIdentityBindings": { "companyIdParameterFromInput": null, "nonCompanyPredicates": [ { "field": "AssortmentID", "input": "@AssortmentID", "constraintSource": "fieldContract.fields.AssortmentID.observed" } ], "everyKeyComponentRequiredForIdentity": true }, "projection": [ "AssortmentID", "Name", "Status", "PublishedDateTime", "ValidTo", "ValidFrom" ], "excludedSecretFields": [], "futureQueryTool": "CXGFOMCP-data_find_entities_sql", "queryInvoked": false, "futureQueryShape": "SELECT TOP 2 e.AssortmentID AS [AssortmentID], e.Name AS [Name], e.Status AS [Status], e.PublishedDateTime AS [PublishedDateTime], e.ValidTo AS [ValidTo], e.ValidFrom AS [ValidFrom] FROM RetailAssortments e WHERE e.AssortmentID = @AssortmentID", "futureQueryShapeIsExecutable": false, "placeholderPolicy": "Illustrative typed input markers only, not a parameter API or runnable SQL. Construct literal syntax only after separate authorization and current contract validation. Company-specific dataAreaId is bound through companyId; do not silently omit other keys. For Cross-company only, SELECT dataAreaId and filter its exact value. String/date/guid/enum literals require transport-specific validation.", "companyContext": "Global identity: no synthetic dataAreaId key; captured CCUS is metadata-session context only.", "resultHandling": "No match, denied access, multiple matches or incomplete identity remain explicit; never pick a first row or broaden the scope.", "gates": "Separate read authority, native access and verified source binding required. No business records were read for this research." }, "mutationResearch": { "candidateOnly": true, "enabled": false, "essentialMissingInputs": [ "Explicit global AssortmentID, requested Name/ValidFrom/ValidTo and approved date policy.", "Independent header-only write contract/source binding and native Commerce authority.", "Status and PublishedDateTime are not inferred setters or permission to publish/unpublish/distribute; product/channel membership is absent." ], "independentlyVerifiedPublicWriteContract": false, "mandatoryFieldsFromFreshMetadata": [ "AssortmentID" ], "fullKeyFieldsRequiredEvenWithoutIsRequiredFlag": [ "AssortmentID" ], "note": "Metadata-backed source/input drafting is not approval, dispatch, persistence evidence, readiness, native authority or a supported CRUD implementation." } }
- `40.10.080.100.100.200` Add products and categories to the assortment — Test case: add products and categories to the assortment.
- `40.10.080.100.100.300` Publish the assortment — Test case: publish the assortment.

### Create catalog product categories in Dynamics 365 Supply Chain Management (40.10.080.200)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Categories and attributes > Category hierarchies
- Menu item: EcoResCategoryHierarchyListPage
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/europe/transfer-transactions-intrastat; https://learn.microsoft.com/dynamics365/finance/public-sector/derived-financial-hierarchies-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/set-up-derived-financial-hierarchy-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/classify-product-category-hierarchies; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-hierarchy-product-classification

#### Create catalog product categories (40.10.080.200.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Categories and attributes > Category hierarchies
- Menu item: EcoResCategoryHierarchyListPage
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/europe/transfer-transactions-intrastat; https://learn.microsoft.com/dynamics365/finance/public-sector/derived-financial-hierarchies-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/set-up-derived-financial-hierarchy-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/classify-product-category-hierarchies; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-hierarchy-product-classification

System process for create catalog product categories, grounded in the EcoResCategoryHierarchyListPage form.

Test cases:

- `40.10.080.200.100.100` Create and configure the record — Test case: create and configure the record.
- `40.10.080.200.100.200` Use Associate hierarchy type — Test case: use associate hierarchy type.
- `40.10.080.200.100.300` Use Translations — Test case: use translations.
- `40.10.080.200.100.400` Delete the record — Test case: delete the record.

### Create catalogs in Dynamics 365 Supply Chain Management (40.10.080.300)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Catalogs > Procurement catalogs
- Menu item: CatProcureCatalogListPage
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-catalogs; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-sourcing-overview; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-procurement-catalog

#### Create a procurement catalog (40.10.080.300.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Catalogs > Procurement catalogs
- Menu item: CatProcureCatalogListPage
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-catalogs; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-sourcing-overview; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-procurement-catalog

System process for create a procurement catalog, grounded in the CatProcureCatalogListPage form.

Test cases:

- `40.10.080.300.100.100` Create a procurement catalog — Test case: create a procurement catalog.
- `40.10.080.300.100.200` Publish the procurement catalog — Test case: publish the procurement catalog.

### Create retail product categories in Dynamics 365 Commerce (40.10.080.400)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Commerce
- Menu path: Product information management > Setup > Categories and attributes > Category hierarchies
- Menu item: EcoResCategoryHierarchyListPage
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/europe/transfer-transactions-intrastat; https://learn.microsoft.com/dynamics365/finance/public-sector/derived-financial-hierarchies-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/set-up-derived-financial-hierarchy-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/classify-product-category-hierarchies; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-hierarchy-product-classification

#### Create retail product categories (40.10.080.400.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Commerce
- Menu path: Product information management > Setup > Categories and attributes > Category hierarchies
- Menu item: EcoResCategoryHierarchyListPage
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/europe/transfer-transactions-intrastat; https://learn.microsoft.com/dynamics365/finance/public-sector/derived-financial-hierarchies-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/set-up-derived-financial-hierarchy-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/classify-product-category-hierarchies; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-hierarchy-product-classification

System process for create retail product categories, grounded in the EcoResCategoryHierarchyListPage form.

Test cases:

- `40.10.080.400.100.100` Create and configure the record — Test case: create and configure the record.
- `40.10.080.400.100.200` Use Associate hierarchy type — Test case: use associate hierarchy type.
- `40.10.080.400.100.300` Use Translations — Test case: use translations.
- `40.10.080.400.100.400` Delete the record — Test case: delete the record.

### Assign catalogs to channels or customers in Dynamics 365 Commerce (40.10.080.500)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Catalogs and assortments > All catalogs
- Menu item: RetailCatalogs
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

#### Assign catalogs to channels or customers (40.10.080.500.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Catalogs and assortments > All catalogs
- Menu item: RetailCatalogs
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

System process for assign catalogs to channels or customers, grounded in the RetailCatalogs form.

Test cases:

- `40.10.080.500.100.100` Assign a catalog to channels or customers — Test case: assign a catalog to channels or customers.

### Assign products hierarchies in Dynamics 365 Commerce (40.10.080.600)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Channel setup > Channel navigation categories
- Menu item: RetailNavigationHierarchyManagement
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

#### Assign products to a navigation hierarchy (40.10.080.600.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Channel setup > Channel navigation categories
- Menu item: RetailNavigationHierarchyManagement
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

System process for assign products to a navigation hierarchy, grounded in the RetailNavigationHierarchyManagement form.

Test cases:

- `40.10.080.600.100.100` Assign products to navigation categories — Test case: assign products to navigation categories.

### Review channel merchandising configuration using Copilot in Dynamics 365 Commerce (40.10.080.700)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Commerce
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management
- References: https://learn.microsoft.com/dynamics365/commerce/copilot-based-merch-insights

Merchandising managers use Copilot in Dynamics 365 Commerce headquarters to summarize the merchandising configuration of a channel, including categories and product attributes, and highlight gaps and risks. They can correct issues before they affect what customers see in the channel.
