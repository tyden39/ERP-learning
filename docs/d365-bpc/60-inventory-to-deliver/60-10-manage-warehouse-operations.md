# Manage warehouse operations (60.10.000.000)

End-to-end process: **Inventory to deliver** (60.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.4 Manage logistics and warehousing
- Functional area: Business process catalog > Inventory to deliver
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/inventory-to-deliver-define-manage-warehouse-operations-overview


## Define warehouse processes (60.10.010.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.4.3 Operate warehousing
- Functional area: Business process catalog > Inventory to deliver

Defining warehouse processes in Dynamics 365 finance and operations apps involves establishing the operational procedures for receiving, put-away, picking, packing, shipping, inventory movements, and cycle counting. This includes configuring work templates, location directives, and process flows that dictate how goods move through the warehouse, ensuring efficiency and compliance with business requirements.

### Configure warehouse inventory adjustments in Dynamics 365 Supply Chain Management (60.10.010.010)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Functional areas > Operations > Service operations > Service delivery

Configure the adjustment types and related system controls used to classify and process warehouse inventory adjustments independently of location-to-location inventory movement flows.

#### Configure adjustment types in Dynamics 365 Supply Chain Management (60.10.010.010.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Inventory > Adjustment types
- Menu item: &mi=Display:WHSAdjustmentType
- Functional area: Functional areas > Operations > Service operations > Service delivery

Configure and maintain Warehouse management > Setup > Inventory > Adjustment types for the parent scenario.

Test cases:

- `60.10.010.010.010.010` Create inventory adjustment type — Verify the Create action for inventory adjustment type on Warehouse management > Setup > Inventory > Adjustment types.
- `60.10.010.010.010.020` View inventory adjustment type — Verify the View action for inventory adjustment type on Warehouse management > Setup > Inventory > Adjustment types.
- `60.10.010.010.010.030` Update inventory adjustment type — Verify the Update action for inventory adjustment type on Warehouse management > Setup > Inventory > Adjustment types.
- `60.10.010.010.010.040` Delete inventory adjustment type — Verify the Delete action for inventory adjustment type on Warehouse management > Setup > Inventory > Adjustment types.
- `60.10.010.010.010.050` Attempt to create inventory adjustment type without name — Verify the Negative action for inventory adjustment type on Warehouse management > Setup > Inventory > Adjustment types.

#### Configure physical dimension groups in Dynamics 365 Supply Chain Management (60.10.010.010.710)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Inventory > Physical dimension groups
- Menu item: WHSPhysDimGroup
- Functional area: Functional areas > Operations > Service operations > Service delivery

Configure the captured Physical dimension groups setup surface for the owning scenario. Use only the cached profile controls for `WHSPhysDimGroup` and keep the task within configuration setup; transactional warehouse execution remains outside this system process.

Test cases:

- `60.10.010.010.710.100` Create physical dimension groups — Prerequisite: open the committed Physical dimension groups surface in USMF and use the captured `New` control. Verify one concrete objective: The captured New and Save controls are used to create a Physical dimension groups record; no uncaptured persistence outcome beyond Save is asserted.
- `60.10.010.010.710.200` Delete physical dimension groups — Prerequisite: open the committed Physical dimension groups surface in USMF and use the captured `Delete` control. Verify one concrete objective: The captured Delete control is invoked for a selected Physical dimension groups record; no uncaptured confirmation dialog or deletion outcome is asserted.
- `60.10.010.010.710.300` Update physical dimension groups — Prerequisite: open the committed Physical dimension groups surface in USMF and use the captured `Save` control. Verify one concrete objective: The captured Physical dimension groups fields are changed and the Save control is invoked; no uncaptured downstream outcome is asserted.

#### Configure reservation hierarchy in Dynamics 365 Supply Chain Management (60.10.010.010.720)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Inventory > Reservation hierarchy
- Menu item: WHSReservationHierarchy
- Functional area: Functional areas > Operations > Service operations > Service delivery

Configure the captured Reservation hierarchy setup surface for the owning scenario. Use only the cached profile controls for `WHSReservationHierarchy` and keep the task within configuration setup; transactional warehouse execution remains outside this system process.

Test cases:

- `60.10.010.010.720.100` Create reservation hierarchy — Prerequisite: open the committed Reservation hierarchy surface in USMF and use the captured `New` control. Verify one concrete objective: The captured New and Save controls are used to create a Reservation hierarchy record; no uncaptured persistence outcome beyond Save is asserted.
- `60.10.010.010.720.200` Delete reservation hierarchy — Prerequisite: open the committed Reservation hierarchy surface in USMF and use the captured `Delete` control. Verify one concrete objective: The captured Delete control is invoked for a selected Reservation hierarchy record; no uncaptured confirmation dialog or deletion outcome is asserted.
- `60.10.010.010.720.300` Update reservation hierarchy — Prerequisite: open the committed Reservation hierarchy surface in USMF and use the captured `Save` control. Verify one concrete objective: The captured Reservation hierarchy fields are changed and the Save control is invoked; no uncaptured downstream outcome is asserted.

### Configure warehouse material movement process analysis in Dynamics 365 Supply Chain Management (60.10.010.020)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Functional areas > Operations > Service operations > Service delivery

Configure the process-analysis definitions used to examine warehouse material movement and identify opportunities to improve operational warehouse flows.

#### Configure warehouse material movement process configuration in Dynamics 365 Supply Chain Management (60.10.010.020.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Process mining > Warehouse material movement process configuration
- Menu item: &mi=Display:WHSProcessAdvisorWarehouseMaterialFlowProcessTemplate
- Functional area: Functional areas > Operations > Service operations > Service delivery

Configure and maintain Warehouse management > Setup > Process mining > Warehouse material movement process configuration for the parent scenario.

Test cases:

- `60.10.010.020.010.010` View warehouse material movement process configuration — Verify the View action for warehouse material movement process configuration on Warehouse management > Setup > Process mining > Warehouse material movement process configuration.
- `60.10.010.020.010.020` Update warehouse material movement process configuration — Verify the Update action for warehouse material movement process configuration on Warehouse management > Setup > Process mining > Warehouse material movement process configuration.

### Define forward picking replenishment flow in Dynamics 365 Supply Chain Management (60.10.010.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Location directives; Warehouse management > Setup > Work > Work templates
- Menu item: WHSLocDirTable; WHSWorkTemplateTable
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/in-transit-processing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/change-work-pool-on-work; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/confirm-and-transfer; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/control-warehouse-location-directives; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/create-location-directive; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/immediate-replenishment; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-acceptance-tests; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-license-plate-positioning; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/partial-location-cycle-counting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/pick-line-grouping; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/planned-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/put-to-wall-put-to-store; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/quality-check; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/release-to-warehouse-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/system-directed-work-sequencing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/define-partial-location-cycle-counting-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/license-plate-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-min-max-replenishment-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-work-template-purchase-orders; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-slotting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/zone-threshold-replenishment

In Dynamics 365, forward picking replenishment is a process that moves inventory from bulk storage to forward pick locations to ensure there are sufficient quantities available for picking orders. This process is often tied to picking waves and is crucial for optimizing the flow of goods in a warehouse, especially in high-throughput environments.

#### Configure request types in Dynamics 365 Supply Chain Management (60.10.010.100.040)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Replenishment > Request types
- Menu item: &mi=Display:WHSRequestType
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/replenishment; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/zone-threshold-replenishment

Configure and maintain Warehouse management > Setup > Replenishment > Request types for the parent scenario.

Test cases:

- `60.10.010.100.040.010` Create request type — Verify the Create action for request type on Warehouse management > Setup > Replenishment > Request types.
- `60.10.010.100.040.020` View request type — Verify the View action for request type on Warehouse management > Setup > Replenishment > Request types.
- `60.10.010.100.040.030` Update request type — Verify the Update action for request type on Warehouse management > Setup > Replenishment > Request types.
- `60.10.010.100.040.040` Delete request type — Verify the Delete action for request type on Warehouse management > Setup > Replenishment > Request types.

#### Configure slotting templates in Dynamics 365 Supply Chain Management (60.10.010.100.050)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Replenishment > Slotting templates
- Menu item: &mi=Display:WHSSlotTemplate
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-slotting

Configure and maintain Warehouse management > Setup > Replenishment > Slotting templates for the parent scenario.

Test cases:

- `60.10.010.100.050.010` Create slotting template — Verify the Create action for slotting template on Warehouse management > Setup > Replenishment > Slotting templates.
- `60.10.010.100.050.020` View slotting template — Verify the View action for slotting template on Warehouse management > Setup > Replenishment > Slotting templates.
- `60.10.010.100.050.030` Update slotting template — Verify the Update action for slotting template on Warehouse management > Setup > Replenishment > Slotting templates.
- `60.10.010.100.050.040` Delete slotting template — Verify the Delete action for slotting template on Warehouse management > Setup > Replenishment > Slotting templates.
- `60.10.010.100.050.050` Attempt to create slotting template without assign slot criteria — Verify the Negative action for slotting template on Warehouse management > Setup > Replenishment > Slotting templates.
- `60.10.010.100.050.060` Edit slotting template query — Verify the Update action for slotting template on Warehouse management > Setup > Replenishment > Slotting templates.
- `60.10.010.100.050.070` Move down slotting template detail — Verify the Update action for slotting template on Warehouse management > Setup > Replenishment > Slotting templates.
- `60.10.010.100.050.080` Select slot locations for slotting template — Verify the Update action for slotting template on Warehouse management > Setup > Replenishment > Slotting templates.

#### Configure slotting unit of measure tiers in Dynamics 365 Supply Chain Management (60.10.010.100.060)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Replenishment > Slotting unit of measure tiers
- Menu item: &mi=Display:WHSSlotUOMTier
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-slotting

Configure and maintain Warehouse management > Setup > Replenishment > Slotting unit of measure tiers for the parent scenario.

Test cases:

- `60.10.010.100.060.010` Create slotting unit of measure tier — Verify the Create action for slotting unit of measure tier on Warehouse management > Setup > Replenishment > Slotting unit of measure tiers.
- `60.10.010.100.060.020` View slotting unit of measure tier — Verify the View action for slotting unit of measure tier on Warehouse management > Setup > Replenishment > Slotting unit of measure tiers.
- `60.10.010.100.060.030` Update slotting unit of measure tier — Verify the Update action for slotting unit of measure tier on Warehouse management > Setup > Replenishment > Slotting unit of measure tiers.
- `60.10.010.100.060.040` Delete slotting unit of measure tier — Verify the Delete action for slotting unit of measure tier on Warehouse management > Setup > Replenishment > Slotting unit of measure tiers.

#### Configure the work template for the forward picking replenishment flow in Dynamics 365 Supply Chain Management (60.10.010.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Work > Work templates
- Menu item: WHSWorkTemplateTable
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/in-transit-processing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/change-work-pool-on-work; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/confirm-and-transfer; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/control-warehouse-location-directives; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/partial-location-cycle-counting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/pick-line-grouping; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/planned-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/put-to-wall-put-to-store; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/quality-check; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/release-to-warehouse-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/define-partial-location-cycle-counting-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/license-plate-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-min-max-replenishment-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-work-template-purchase-orders; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration

On the Work templates page, create and validate the work template that drives the forward picking replenishment flow. Set the work order type to Replenishment, give the template a code, mark it valid, and define the work lines. Questions to ask include how work should be grouped and prioritized for this flow, and which warehouse the template applies to. Listen for indicators such as manual versus automatic work processing, cluster or batch picking needs, and work pool routing.

Test cases:

- `60.10.010.100.100.100` Create the work template for the forward picking replenishment flow — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.010.100.100.200` Copy an existing work template for the forward picking replenishment flow — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.010.100.100.300` Edit the work template query for the forward picking replenishment flow — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Configure the location directive for the forward picking replenishment flow in Dynamics 365 Supply Chain Management (60.10.010.100.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Location directives
- Menu item: WHSLocDirTable
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/in-transit-processing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/control-warehouse-location-directives; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/create-location-directive; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/immediate-replenishment; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-acceptance-tests; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-license-plate-positioning; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/planned-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/put-to-wall-put-to-store; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/quality-check; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/release-to-warehouse-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/system-directed-work-sequencing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-min-max-replenishment-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-slotting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/zone-threshold-replenishment

On the Location directives page, create the location directive that tells warehouse work where to pick from or put to for the forward picking replenishment flow. Set the work order type to Replenishment, name the directive, choose the scope, and define directive lines and actions. Questions to ask include which locations should be used first and whether picking is by single or multiple items. Listen for indicators such as fixed versus non-fixed locations, batch-enabled locations, and splitting or rounding rules.

Test cases:

- `60.10.010.100.200.100` Create the location directive for the forward picking replenishment flow — ## Scoped inputs  Business identity strings are required and nonempty. Every other value assigned by an operation must be explicitly supplied in that operation's reviewed payload; descriptions are explicit strings (including an explicitly permitted empty value), references must already exist, and enum choices must be accepted by the exact target control. Read-only expected values are optional comparisons except the required record-selection key.  Required integer `@lineSequenceNumber` and `@actionSequenceNumber` distinguish the two Sequence number grids. Legacy `@sequenceNumber` is accepted only with an explicit line-versus-action scope; never apply it to both implicitly.  Comparison inputs retain `@fromQuantity` and `@toQuantity` as finite decimals with From <= To; `@allowNegativeInventory`, `@allowSplit`, `@batchEnabled`, `@restrictByUnit`, `@roundUpToUnit`, `@locatePackingQuantity` as booleans; `@scope` as Single item or Multiple items; `@fixedLocationUsage`, `@locateQuantity`, `@strategy`, `@workOrderType`, `@workType` as explicit accepted enum tokens; `@unit`, `@directiveCode`, `@immediateReplenishmentTemplate` as existing identifiers. These are customer choices, not source gaps.  Exact field bindings for the operations above:  | Variable | Observed control or scoped visible label | Field | |---|---|---| | `@name` | `WHSLocDirTable_LocDirNameDetails` | Name | | `@warehouse` | `InventLocationId` | Warehouse | | `@workOrderType` | `WorkTransType` | Work order type | | `@scope` | `WHSLocDirTable_ScopeDisplayMethod` | Scope |  Create returns integer `@createdLineSequenceNumber` from the newly inserted line and integer `@createdActionSequenceNumber` from its newly inserted action. These observed outputs are distinct from the existing View inputs `@lineSequenceNumber` and `@actionSequenceNumber`; never reuse one sequence across the two grids or manufacture a sequence value.  ### Create the location directive for the forward picking replenishment flow  Expected result: The source-defined flow has one same-key directive with the requested new line and action, whose supplied header, quantity-range and strategy values are read back; query filtering and warehouse execution are not implied.  - 1. Open Display menu item `WHSLocDirTable` from `Warehouse management > Setup > Location directives`. Confirm the explicitly supplied legal entity `@dataAreaId`; the capture company is not a default. - 2. Require `@workOrderType` to equal the source-defined `Replenishment` for this flow; do not silently substitute another flow. Check the exact Warehouse + Work order type + Name scope for collisions and capture the surrounding directive order. - 3. Select the observed header New command. Set `WorkTransType` to the validated `@workOrderType`, `WHSLocDirTable_LocDirNameDetails` to `@name`, `InventLocationId` to `@warehouse`, and `WHSLocDirTable_ScopeDisplayMethod` to the explicit `@scope`. - 4. Open `GroupLinesPage` (Lines) and select the source-described New command in that FastTab, not header New. In the new `LinesGrid` row enter the reviewed decimal `@fromQuantity` in From quantity and `@toQuantity` in To quantity. Capture that row's displayed integer Sequence number as output `@createdLineSequenceNumber` for parent-line identity; do not infer sequence editability. - 5. Open `LocationDirectiveActionsPage` (Location Directive Actions) and select the source-described New command in that FastTab, not Lines New. In the new `LocationDirectiveActionsGrid` row select the explicitly reviewed `@strategy` in Strategy. Capture its displayed integer Sequence number as output `@createdActionSequenceNumber` within the newly created parent line. - 6. Select the observed **Save** command once. Retain any validation error without substituting values or replaying the write. - 7. Leave and reopen this same page/company. Select the same Warehouse + Work order type + Name, then line Sequence number `@createdLineSequenceNumber` and its child action Sequence number `@createdActionSequenceNumber`. Compare Name, Warehouse, Work order type, Scope, From quantity, To quantity and Strategy against every reviewed input. Report missing/duplicate/mismatching header, line or action without another write.
- `60.10.010.100.200.200` Edit the location directive query for the forward picking replenishment flow — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Define forward picking replenishment flow in Dynamics 365 Business Central (60.10.010.101)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Configure forward picking and replenishment in Dynamics 365 Business Central so that fast-moving items are replenished from bulk storage to fixed pick locations. Set up bins, bin ranking, and replenishment templates that move inventory into picking locations to keep order fulfillment efficient.

### Define inventory counting policy in Dynamics 365 Supply Chain Management (60.10.010.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Location directives; Warehouse management > Setup > Work > Work templates
- Menu item: WHSLocDirTable; WHSWorkTemplateTable
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/in-transit-processing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/change-work-pool-on-work; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/confirm-and-transfer; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/control-warehouse-location-directives; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/create-location-directive; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/immediate-replenishment; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-acceptance-tests; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-license-plate-positioning; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/partial-location-cycle-counting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/pick-line-grouping; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/planned-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/put-to-wall-put-to-store; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/quality-check; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/release-to-warehouse-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/system-directed-work-sequencing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/define-partial-location-cycle-counting-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/license-plate-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-min-max-replenishment-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-work-template-purchase-orders; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-slotting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/zone-threshold-replenishment

In Microsoft Dynamics 365 , the inventory counting policy, or cycle counting policy, is a method to regularly check inventory levels and reconcile them with the system's records. This process helps improve accuracy and prevent errors, particularly when compared to a full inventory count that is done less frequently.

#### Configure counting reason code groups in Dynamics 365 Supply Chain Management (60.10.010.200.020)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory > Counting reason code groups
- Menu item: &mi=Display:InventCountingReasonCodeGroup
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Configure and maintain Inventory management > Setup > Inventory > Counting reason code groups for the parent scenario.

Test cases:

- `60.10.010.200.020.010` View counting reason code group — Verify the View action for counting reason code group on Inventory management > Setup > Inventory > Counting reason code groups.

#### Configure the work template for the inventory counting flow in Dynamics 365 Supply Chain Management (60.10.010.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Work > Work templates
- Menu item: WHSWorkTemplateTable
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/in-transit-processing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/change-work-pool-on-work; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/confirm-and-transfer; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/control-warehouse-location-directives; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/partial-location-cycle-counting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/pick-line-grouping; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/planned-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/put-to-wall-put-to-store; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/quality-check; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/release-to-warehouse-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/define-partial-location-cycle-counting-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/license-plate-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-min-max-replenishment-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-work-template-purchase-orders; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration

On the Work templates page, create and validate the work template that drives the inventory counting flow. Set the work order type to Cycle counting, give the template a code, mark it valid, and define the work lines. Questions to ask include how work should be grouped and prioritized for this flow, and which warehouse the template applies to. Listen for indicators such as manual versus automatic work processing, cluster or batch picking needs, and work pool routing.

Test cases:

- `60.10.010.200.100.100` Create the work template for the inventory counting flow — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.010.200.100.200` Copy an existing work template for the inventory counting flow — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.010.200.100.300` Edit the work template query for the inventory counting flow — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Configure the location directive for the inventory counting flow in Dynamics 365 Supply Chain Management (60.10.010.200.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Location directives
- Menu item: WHSLocDirTable
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/in-transit-processing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/control-warehouse-location-directives; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/create-location-directive; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/immediate-replenishment; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-acceptance-tests; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-license-plate-positioning; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/planned-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/put-to-wall-put-to-store; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/quality-check; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/release-to-warehouse-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/system-directed-work-sequencing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-min-max-replenishment-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-slotting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/zone-threshold-replenishment

On the Location directives page, create the location directive that tells warehouse work where to pick from or put to for the inventory counting flow. Set the work order type to Cycle counting, name the directive, choose the scope, and define directive lines and actions. Questions to ask include which locations should be used first and whether picking is by single or multiple items. Listen for indicators such as fixed versus non-fixed locations, batch-enabled locations, and splitting or rounding rules.

Test cases:

- `60.10.010.200.200.100` Create the location directive for the inventory counting flow — ## Scoped inputs  Business identity strings are required and nonempty. Every other value assigned by an operation must be explicitly supplied in that operation's reviewed payload; descriptions are explicit strings (including an explicitly permitted empty value), references must already exist, and enum choices must be accepted by the exact target control. Read-only expected values are optional comparisons except the required record-selection key.  Required integer `@lineSequenceNumber` and `@actionSequenceNumber` distinguish the two Sequence number grids. Legacy `@sequenceNumber` is accepted only with an explicit line-versus-action scope; never apply it to both implicitly.  Comparison inputs retain `@fromQuantity` and `@toQuantity` as finite decimals with From <= To; `@allowNegativeInventory`, `@allowSplit`, `@batchEnabled`, `@restrictByUnit`, `@roundUpToUnit`, `@locatePackingQuantity` as booleans; `@scope` as Single item or Multiple items; `@fixedLocationUsage`, `@locateQuantity`, `@strategy`, `@workOrderType`, `@workType` as explicit accepted enum tokens; `@unit`, `@directiveCode`, `@immediateReplenishmentTemplate` as existing identifiers. These are customer choices, not source gaps.  Exact field bindings for the operations above:  | Variable | Observed control or scoped visible label | Field | |---|---|---| | `@name` | `WHSLocDirTable_LocDirNameDetails` | Name | | `@warehouse` | `InventLocationId` | Warehouse | | `@workOrderType` | `WorkTransType` | Work order type | | `@scope` | `WHSLocDirTable_ScopeDisplayMethod` | Scope |  Create returns integer `@createdLineSequenceNumber` from the newly inserted line and integer `@createdActionSequenceNumber` from its newly inserted action. These observed outputs are distinct from the existing View inputs `@lineSequenceNumber` and `@actionSequenceNumber`; never reuse one sequence across the two grids or manufacture a sequence value.  ### Create the location directive for the inventory counting flow  Expected result: The source-defined flow has one same-key directive with the requested new line and action, whose supplied header, quantity-range and strategy values are read back; query filtering and warehouse execution are not implied.  - 1. Open Display menu item `WHSLocDirTable` from `Warehouse management > Setup > Location directives`. Confirm the explicitly supplied legal entity `@dataAreaId`; the capture company is not a default. - 2. Require `@workOrderType` to equal the source-defined `Cycle counting` for this flow; do not silently substitute another flow. Check the exact Warehouse + Work order type + Name scope for collisions and capture the surrounding directive order. - 3. Select the observed header New command. Set `WorkTransType` to the validated `@workOrderType`, `WHSLocDirTable_LocDirNameDetails` to `@name`, `InventLocationId` to `@warehouse`, and `WHSLocDirTable_ScopeDisplayMethod` to the explicit `@scope`. - 4. Open `GroupLinesPage` (Lines) and select the source-described New command in that FastTab, not header New. In the new `LinesGrid` row enter the reviewed decimal `@fromQuantity` in From quantity and `@toQuantity` in To quantity. Capture that row's displayed integer Sequence number as output `@createdLineSequenceNumber` for parent-line identity; do not infer sequence editability. - 5. Open `LocationDirectiveActionsPage` (Location Directive Actions) and select the source-described New command in that FastTab, not Lines New. In the new `LocationDirectiveActionsGrid` row select the explicitly reviewed `@strategy` in Strategy. Capture its displayed integer Sequence number as output `@createdActionSequenceNumber` within the newly created parent line. - 6. Select the observed **Save** command once. Retain any validation error without substituting values or replaying the write. - 7. Leave and reopen this same page/company. Select the same Warehouse + Work order type + Name, then line Sequence number `@createdLineSequenceNumber` and its child action Sequence number `@createdActionSequenceNumber`. Compare Name, Warehouse, Work order type, Scope, From quantity, To quantity and Strategy against every reviewed input. Report missing/duplicate/mismatching header, line or action without another write.
- `60.10.010.200.200.200` Edit the location directive query for the inventory counting flow — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure cycle count thresholds in Dynamics 365 Supply Chain Management (60.10.010.200.300)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Cycle counting > Cycle count thresholds
- Menu item: $mi=Display:WHSCycleCountThreshold
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

A warehouse manager configures cycle count thresholds when the counting policy should respond to inventory conditions rather than rely only on a recurring count plan. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > Cycle counting > Cycle count thresholds. This setup belongs to the Warehouse management counting solution: the items and warehouse must use warehouse management processes, and the relevant location profiles must allow cycle counting. Threshold policies express quantity or percentage limits used to initiate counting work; for example, a location depleted by picking can be a useful counting opportunity. Review the Cycle counting threshold ID, Description and Cycle counting threshold type with the business owner, then consider Process cycle counting immediately and Work pool ID in relation to how the warehouse organizes counting work. Review the intended coverage of the Select items and Select locations criteria without treating item selection as a promise to count only those items. Ordinary counting work covers the whole location; queries select the locations for work, while partial-location counting is a separate process. The threshold prepares a trigger for counting work, not the worker's count result or the approval of a difference. Coordinate the policy with the people responsible for counting capacity and follow-up review instead of assuming that creating a threshold completes an inventory audit. Questions to ask include which inventory events make a count useful, how teams avoid generating more counting work than they can handle, and who reviews the scope of item and location criteria. Listen for indicators such as threshold policies used as a substitute for counting follow-up or an expectation that item filters limit every resulting count to one product. Define threshold identity, type, immediate-processing behavior, and work-pool routing for cycle counting. Ask what inventory conditions should trigger counting, whether counts should start immediately, and which work pool owns resulting work; listen for item- and location-specific exceptions.

Test cases:

- `60.10.010.200.300.100` Create a cycle count threshold — Create a cycle count threshold using the captured fields.
- `60.10.010.200.300.200` Delete a cycle count threshold — Invoke Delete for the selected threshold.
- `60.10.010.200.300.300` Select items for a cycle count threshold — Invoke the exact Select items action for the selected threshold.
- `60.10.010.200.300.400` Select locations for a cycle count threshold — Invoke the exact Select locations action for the selected threshold.

#### Create and configure counting reason code in Dynamics 365 Supply Chain Management (60.10.010.200.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory > Counting reason codes
- Menu item: InventCountingReasonCode
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Use the captured Counting reason codes setup surface to configure setup data for Define inventory counting policy in Dynamics 365 Supply Chain Management.

Test cases:

- `60.10.010.200.310.100` Create counting reason code — Validate create counting reason code using the profiled setup surface.
- `60.10.010.200.310.200` View counting reason code — Validate view counting reason code using the profiled setup surface.
- `60.10.010.200.310.300` Delete counting reason code — Validate delete counting reason code using the profiled setup surface.

#### Create and configure counting reason code policies in Dynamics 365 Supply Chain Management (60.10.010.200.510)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory > Counting reason code policies
- Menu item: InventCountingReasonCodePolicy
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Define counting reason code policy records that control when inventory counting reason codes are presented or required. Use the captured Counting reason code policies page to create and maintain the policy name and counting reason code type so warehouse counting processes follow the approved reason-capture strategy.

Test cases:

- `60.10.010.200.510.100` Create counting reason code policy — Create a counting reason code policy by using the captured New, Name, Counting reason code type, and Save controls on the Counting reason code policies page.
- `60.10.010.200.510.200` View counting reason code policy — Open the Counting reason code policies page and review an existing policy without changing it.
- `60.10.010.200.510.300` Update counting reason code policy — Change the captured Counting reason code type field for an existing counting reason code policy and save the update.
- `60.10.010.200.510.400` Delete counting reason code policy — Select an existing counting reason code policy and invoke the captured Delete action, stopping at the unobserved confirmation boundary.
- `60.10.010.200.510.500` Attempt to create counting reason code policy without Name — Verify that the required Name field must be supplied when creating a counting reason code policy.

#### Create and configure counting reason code in Dynamics 365 Supply Chain Management (60.10.010.200.910)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory > Counting reason codes
- Menu item: InventCountingReasonCode
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Use the cached Counting reason codes profile to maintain the counting reason code setup or verification surface. Use only captured controls, fields, tabs, and stop boundaries from the profile.

Test cases:

- `60.10.010.200.910.100` Create counting reason code — Perform the profile-supported operation 'Create counting reason code' for Counting reason codes. Do not infer continuation beyond captured controls.
- `60.10.010.200.910.200` View counting reason code — Perform the profile-supported operation 'View counting reason code' for Counting reason codes. Do not infer continuation beyond captured controls.
- `60.10.010.200.910.300` Delete counting reason code — Perform the profile-supported operation 'Delete counting reason code' for Counting reason codes. Do not infer continuation beyond captured controls.

### Define inventory counting policy in Dynamics 365 Business Central (60.10.010.201)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Establish consistent processes for inventory counting by mandating specific steps

### Define inventory movement flow in Dynamics 365 Supply Chain Management (60.10.010.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Location directives; Warehouse management > Setup > Work > Work templates
- Menu item: WHSLocDirTable; WHSWorkTemplateTable
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/in-transit-processing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/change-work-pool-on-work; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/confirm-and-transfer; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/control-warehouse-location-directives; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/create-location-directive; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/immediate-replenishment; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-acceptance-tests; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-license-plate-positioning; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/partial-location-cycle-counting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/pick-line-grouping; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/planned-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/put-to-wall-put-to-store; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/quality-check; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/release-to-warehouse-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/system-directed-work-sequencing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/define-partial-location-cycle-counting-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/license-plate-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-min-max-replenishment-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-work-template-purchase-orders; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-slotting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/zone-threshold-replenishment

Define the flow of inventory as it occurs within the same warehouse and site, or between sites in the organization.

#### Configure the work template for the inventory movement flow in Dynamics 365 Supply Chain Management (60.10.010.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Work > Work templates
- Menu item: WHSWorkTemplateTable
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/in-transit-processing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/change-work-pool-on-work; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/confirm-and-transfer; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/control-warehouse-location-directives; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/partial-location-cycle-counting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/pick-line-grouping; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/planned-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/put-to-wall-put-to-store; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/quality-check; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/release-to-warehouse-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/define-partial-location-cycle-counting-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/license-plate-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-min-max-replenishment-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-work-template-purchase-orders; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration

On the Work templates page, create and validate the work template that drives the inventory movement flow. Set the work order type to Inventory movement, give the template a code, mark it valid, and define the work lines. Questions to ask include how work should be grouped and prioritized for this flow, and which warehouse the template applies to. Listen for indicators such as manual versus automatic work processing, cluster or batch picking needs, and work pool routing.

Test cases:

- `60.10.010.300.100.100` Create the work template for the inventory movement flow — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.010.300.100.200` Copy an existing work template for the inventory movement flow — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.010.300.100.300` Edit the work template query for the inventory movement flow — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Configure the location directive for the inventory movement flow in Dynamics 365 Supply Chain Management (60.10.010.300.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Location directives
- Menu item: WHSLocDirTable
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/in-transit-processing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/control-warehouse-location-directives; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/create-location-directive; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/immediate-replenishment; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-acceptance-tests; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-license-plate-positioning; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/planned-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/put-to-wall-put-to-store; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/quality-check; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/release-to-warehouse-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/system-directed-work-sequencing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-min-max-replenishment-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-slotting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/zone-threshold-replenishment

On the Location directives page, create the location directive that tells warehouse work where to pick from or put to for the inventory movement flow. Set the work order type to Inventory movement, name the directive, choose the scope, and define directive lines and actions. Questions to ask include which locations should be used first and whether picking is by single or multiple items. Listen for indicators such as fixed versus non-fixed locations, batch-enabled locations, and splitting or rounding rules.

Test cases:

- `60.10.010.300.200.100` Create the location directive for the inventory movement flow — ## Scoped inputs  Business identity strings are required and nonempty. Every other value assigned by an operation must be explicitly supplied in that operation's reviewed payload; descriptions are explicit strings (including an explicitly permitted empty value), references must already exist, and enum choices must be accepted by the exact target control. Read-only expected values are optional comparisons except the required record-selection key.  Required integer `@lineSequenceNumber` and `@actionSequenceNumber` distinguish the two Sequence number grids. Legacy `@sequenceNumber` is accepted only with an explicit line-versus-action scope; never apply it to both implicitly.  Comparison inputs retain `@fromQuantity` and `@toQuantity` as finite decimals with From <= To; `@allowNegativeInventory`, `@allowSplit`, `@batchEnabled`, `@restrictByUnit`, `@roundUpToUnit`, `@locatePackingQuantity` as booleans; `@scope` as Single item or Multiple items; `@fixedLocationUsage`, `@locateQuantity`, `@strategy`, `@workOrderType`, `@workType` as explicit accepted enum tokens; `@unit`, `@directiveCode`, `@immediateReplenishmentTemplate` as existing identifiers. These are customer choices, not source gaps.  Exact field bindings for the operations above:  | Variable | Observed control or scoped visible label | Field | |---|---|---| | `@name` | `WHSLocDirTable_LocDirNameDetails` | Name | | `@warehouse` | `InventLocationId` | Warehouse | | `@workOrderType` | `WorkTransType` | Work order type | | `@scope` | `WHSLocDirTable_ScopeDisplayMethod` | Scope |  Create returns integer `@createdLineSequenceNumber` from the newly inserted line and integer `@createdActionSequenceNumber` from its newly inserted action. These observed outputs are distinct from the existing View inputs `@lineSequenceNumber` and `@actionSequenceNumber`; never reuse one sequence across the two grids or manufacture a sequence value.  ### Create the location directive for the inventory movement flow  Expected result: The source-defined flow has one same-key directive with the requested new line and action, whose supplied header, quantity-range and strategy values are read back; query filtering and warehouse execution are not implied.  - 1. Open Display menu item `WHSLocDirTable` from `Warehouse management > Setup > Location directives`. Confirm the explicitly supplied legal entity `@dataAreaId`; the capture company is not a default. - 2. Require `@workOrderType` to equal the source-defined `Inventory movement` for this flow; do not silently substitute another flow. Check the exact Warehouse + Work order type + Name scope for collisions and capture the surrounding directive order. - 3. Select the observed header New command. Set `WorkTransType` to the validated `@workOrderType`, `WHSLocDirTable_LocDirNameDetails` to `@name`, `InventLocationId` to `@warehouse`, and `WHSLocDirTable_ScopeDisplayMethod` to the explicit `@scope`. - 4. Open `GroupLinesPage` (Lines) and select the source-described New command in that FastTab, not header New. In the new `LinesGrid` row enter the reviewed decimal `@fromQuantity` in From quantity and `@toQuantity` in To quantity. Capture that row's displayed integer Sequence number as output `@createdLineSequenceNumber` for parent-line identity; do not infer sequence editability. - 5. Open `LocationDirectiveActionsPage` (Location Directive Actions) and select the source-described New command in that FastTab, not Lines New. In the new `LocationDirectiveActionsGrid` row select the explicitly reviewed `@strategy` in Strategy. Capture its displayed integer Sequence number as output `@createdActionSequenceNumber` within the newly created parent line. - 6. Select the observed **Save** command once. Retain any validation error without substituting values or replaying the write. - 7. Leave and reopen this same page/company. Select the same Warehouse + Work order type + Name, then line Sequence number `@createdLineSequenceNumber` and its child action Sequence number `@createdActionSequenceNumber`. Compare Name, Warehouse, Work order type, Scope, From quantity, To quantity and Strategy against every reviewed input. Report missing/duplicate/mismatching header, line or action without another write.
- `60.10.010.300.200.200` Edit the location directive query for the inventory movement flow — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Configure movement types in Dynamics 365 Supply Chain Management (60.10.010.300.710)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Inventory > Movement types
- Menu item: WHSMovementType
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Configure the captured Movement types setup surface for the owning scenario. Use only the cached profile controls for `WHSMovementType` and keep the task within configuration setup; transactional warehouse execution remains outside this system process.

Test cases:

- `60.10.010.300.710.010` Inspect visible Movement types columns in Dynamics 365 Supply Chain Management — Prerequisite: the Movement types page must display at least one record the tester is authorized to inspect. Supply this visible-record context before testing; stop if the list is empty or access is not authorized. This procedure does not select, filter, or open a specific record. Review only the displayed Movement type code, Description, Work class ID columns without changing values or asserting a specific record identity.
- `60.10.010.300.710.100` Create movement types — Prerequisite: open the committed Movement types surface in USMF and use the captured `New` control. Verify one concrete objective: The captured New and Save controls are used to create a Movement types record; no uncaptured persistence outcome beyond Save is asserted.
- `60.10.010.300.710.200` Delete movement types — Prerequisite: open the committed Movement types surface in USMF and use the captured `Delete` control. Verify one concrete objective: The captured Delete control is invoked for a selected Movement types record; no uncaptured confirmation dialog or deletion outcome is asserted.
- `60.10.010.300.710.300` Update movement types — Prerequisite: open the committed Movement types surface in USMF and use the captured `Save` control. Verify one concrete objective: The captured Movement types fields are changed and the Save control is invoked; no uncaptured downstream outcome is asserted.

### Define inventory movement flow in Dynamics 365 Business Central (60.10.010.301)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

By using workflow, set specific processes and procedures to ensure adherence to warehouse policies

### Use distributed order management to move orders to warehouses in Dynamics 365 Commerce (60.10.010.302)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Commerce
- Functional area: Functional areas > Operations > Item management > Engineering

Use distributed order management in Dynamics 365 Commerce to evaluate fulfillment options and route sales orders to the most appropriate warehouse or store based on inventory availability, location, and fulfillment rules.

### Define purchase order receiving flow in Dynamics 365 Supply Chain Management (60.10.010.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Location directives; Warehouse management > Setup > Work > Work templates
- Menu item: WHSLocDirTable; WHSWorkTemplateTable
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/in-transit-processing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/change-work-pool-on-work; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/confirm-and-transfer; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/control-warehouse-location-directives; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/create-location-directive; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/immediate-replenishment; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-acceptance-tests; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-license-plate-positioning; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/partial-location-cycle-counting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/pick-line-grouping; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/planned-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/put-to-wall-put-to-store; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/quality-check; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/release-to-warehouse-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/system-directed-work-sequencing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/define-partial-location-cycle-counting-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/license-plate-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-min-max-replenishment-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-work-template-purchase-orders; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-slotting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/zone-threshold-replenishment

Define the flow of receiving purchase orders from vendors, from dock receiving, to quality control, quarantine, put-away to storage, and cross docking to production or sales orders.

#### Configure the work template for the purchase order receiving flow in Dynamics 365 Supply Chain Management (60.10.010.400.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Work > Work templates
- Menu item: WHSWorkTemplateTable
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/in-transit-processing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/change-work-pool-on-work; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/confirm-and-transfer; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/control-warehouse-location-directives; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/partial-location-cycle-counting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/pick-line-grouping; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/planned-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/put-to-wall-put-to-store; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/quality-check; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/release-to-warehouse-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/define-partial-location-cycle-counting-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/license-plate-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-min-max-replenishment-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-work-template-purchase-orders; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration

On the Work templates page, create and validate the work template that drives the purchase order receiving flow. Set the work order type to Purchase orders, give the template a code, mark it valid, and define the work lines. Questions to ask include how work should be grouped and prioritized for this flow, and which warehouse the template applies to. Listen for indicators such as manual versus automatic work processing, cluster or batch picking needs, and work pool routing.

Test cases:

- `60.10.010.400.100.100` Create the work template for the purchase order receiving flow — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.010.400.100.200` Copy an existing work template for the purchase order receiving flow — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.010.400.100.300` Edit the work template query for the purchase order receiving flow — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Configure the location directive for the purchase order receiving flow in Dynamics 365 Supply Chain Management (60.10.010.400.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Location directives
- Menu item: WHSLocDirTable
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/in-transit-processing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/control-warehouse-location-directives; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/create-location-directive; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/immediate-replenishment; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-acceptance-tests; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-license-plate-positioning; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/planned-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/put-to-wall-put-to-store; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/quality-check; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/release-to-warehouse-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/system-directed-work-sequencing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-min-max-replenishment-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-slotting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/zone-threshold-replenishment

On the Location directives page, create the location directive that tells warehouse work where to pick from or put to for the purchase order receiving flow. Set the work order type to Purchase orders, name the directive, choose the scope, and define directive lines and actions. Questions to ask include which locations should be used first and whether picking is by single or multiple items. Listen for indicators such as fixed versus non-fixed locations, batch-enabled locations, and splitting or rounding rules.

Test cases:

- `60.10.010.400.200.100` Create the location directive for the purchase order receiving flow — ## Scoped inputs  Business identity strings are required and nonempty. Every other value assigned by an operation must be explicitly supplied in that operation's reviewed payload; descriptions are explicit strings (including an explicitly permitted empty value), references must already exist, and enum choices must be accepted by the exact target control. Read-only expected values are optional comparisons except the required record-selection key.  Required integer `@lineSequenceNumber` and `@actionSequenceNumber` distinguish the two Sequence number grids. Legacy `@sequenceNumber` is accepted only with an explicit line-versus-action scope; never apply it to both implicitly.  Comparison inputs retain `@fromQuantity` and `@toQuantity` as finite decimals with From <= To; `@allowNegativeInventory`, `@allowSplit`, `@batchEnabled`, `@restrictByUnit`, `@roundUpToUnit`, `@locatePackingQuantity` as booleans; `@scope` as Single item or Multiple items; `@fixedLocationUsage`, `@locateQuantity`, `@strategy`, `@workOrderType`, `@workType` as explicit accepted enum tokens; `@unit`, `@directiveCode`, `@immediateReplenishmentTemplate` as existing identifiers. These are customer choices, not source gaps.  Exact field bindings for the operations above:  | Variable | Observed control or scoped visible label | Field | |---|---|---| | `@name` | `WHSLocDirTable_LocDirNameDetails` | Name | | `@warehouse` | `InventLocationId` | Warehouse | | `@workOrderType` | `WorkTransType` | Work order type | | `@scope` | `WHSLocDirTable_ScopeDisplayMethod` | Scope |  Create returns integer `@createdLineSequenceNumber` from the newly inserted line and integer `@createdActionSequenceNumber` from its newly inserted action. These observed outputs are distinct from the existing View inputs `@lineSequenceNumber` and `@actionSequenceNumber`; never reuse one sequence across the two grids or manufacture a sequence value.  ### Create the location directive for the purchase order receiving flow  Expected result: The source-defined flow has one same-key directive with the requested new line and action, whose supplied header, quantity-range and strategy values are read back; query filtering and warehouse execution are not implied.  - 1. Open Display menu item `WHSLocDirTable` from `Warehouse management > Setup > Location directives`. Confirm the explicitly supplied legal entity `@dataAreaId`; the capture company is not a default. - 2. Require `@workOrderType` to equal the source-defined `Purchase orders` for this flow; do not silently substitute another flow. Check the exact Warehouse + Work order type + Name scope for collisions and capture the surrounding directive order. - 3. Select the observed header New command. Set `WorkTransType` to the validated `@workOrderType`, `WHSLocDirTable_LocDirNameDetails` to `@name`, `InventLocationId` to `@warehouse`, and `WHSLocDirTable_ScopeDisplayMethod` to the explicit `@scope`. - 4. Open `GroupLinesPage` (Lines) and select the source-described New command in that FastTab, not header New. In the new `LinesGrid` row enter the reviewed decimal `@fromQuantity` in From quantity and `@toQuantity` in To quantity. Capture that row's displayed integer Sequence number as output `@createdLineSequenceNumber` for parent-line identity; do not infer sequence editability. - 5. Open `LocationDirectiveActionsPage` (Location Directive Actions) and select the source-described New command in that FastTab, not Lines New. In the new `LocationDirectiveActionsGrid` row select the explicitly reviewed `@strategy` in Strategy. Capture its displayed integer Sequence number as output `@createdActionSequenceNumber` within the newly created parent line. - 6. Select the observed **Save** command once. Retain any validation error without substituting values or replaying the write. - 7. Leave and reopen this same page/company. Select the same Warehouse + Work order type + Name, then line Sequence number `@createdLineSequenceNumber` and its child action Sequence number `@createdActionSequenceNumber`. Compare Name, Warehouse, Work order type, Scope, From quantity, To quantity and Strategy against every reviewed input. Report missing/duplicate/mismatching header, line or action without another write.
- `60.10.010.400.200.200` Edit the location directive query for the purchase order receiving flow — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Define purchase order receiving flow in Dynamics 365 Business Central (60.10.010.401)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

By using workflow, set specific processes and procedures to ensure adherence to warehouse policies

### Define retail store replenishment flow in Dynamics 365 Supply Chain Management (60.10.010.500)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Location directives; Warehouse management > Setup > Work > Work templates
- Menu item: WHSLocDirTable; WHSWorkTemplateTable
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/in-transit-processing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/change-work-pool-on-work; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/confirm-and-transfer; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/control-warehouse-location-directives; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/create-location-directive; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/immediate-replenishment; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-acceptance-tests; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-license-plate-positioning; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/partial-location-cycle-counting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/pick-line-grouping; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/planned-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/put-to-wall-put-to-store; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/quality-check; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/release-to-warehouse-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/system-directed-work-sequencing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/define-partial-location-cycle-counting-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/license-plate-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-min-max-replenishment-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-work-template-purchase-orders; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-slotting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/zone-threshold-replenishment

Retail store replenishment in Dynamics 365 SCM automates the transfer of inventory from distribution centers to retail stores based on demand, min/max, or scheduled replenishment. It supports transfer order creation, shipment, and receipt at the store.

#### Configure replenishment rules in Dynamics 365 Commerce (60.10.010.500.030)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Inventory management > Replenishment > Replenishment rules
- Menu item: &mi=Display:RetailReplenishmentRuleTable
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/commerce/tasks/set-up-rules-parameters-cross-docking-buyers-push

Configure and maintain Retail and Commerce > Inventory management > Replenishment > Replenishment rules for the parent scenario.

Test cases:

- `60.10.010.500.030.100` Create replenishment rule — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.010.500.030.200` View replenishment rule — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.010.500.030.300` Update replenishment rule — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.010.500.030.400` Delete replenishment rule — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.010.500.030.500` Add replenishment rule line — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.

#### Configure service categories in Dynamics 365 Commerce (60.10.010.500.040)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Inventory management > Replenishment > Service categories
- Menu item: &mi=Display:RetailServiceCategory
- Functional area: Functional areas > Operations > Service operations > Service delivery

Configure and maintain Retail and Commerce > Inventory management > Replenishment > Service categories for the parent scenario.

Test cases:

- `60.10.010.500.040.100` Create service category — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.010.500.040.200` View service category — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.010.500.040.300` Update service category — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.010.500.040.400` Delete service category — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure the work template for the retail store replenishment flow in Dynamics 365 Supply Chain Management (60.10.010.500.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Work > Work templates
- Menu item: WHSWorkTemplateTable
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/in-transit-processing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/change-work-pool-on-work; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/confirm-and-transfer; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/control-warehouse-location-directives; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/partial-location-cycle-counting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/pick-line-grouping; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/planned-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/put-to-wall-put-to-store; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/quality-check; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/release-to-warehouse-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/define-partial-location-cycle-counting-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/license-plate-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-min-max-replenishment-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-work-template-purchase-orders; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration

On the Work templates page, create and validate the work template that drives the retail store replenishment flow. Set the work order type to Replenishment, give the template a code, mark it valid, and define the work lines. Questions to ask include how work should be grouped and prioritized for this flow, and which warehouse the template applies to. Listen for indicators such as manual versus automatic work processing, cluster or batch picking needs, and work pool routing.

Test cases:

- `60.10.010.500.100.100` Create the work template for the retail store replenishment flow — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.010.500.100.200` Copy an existing work template for the retail store replenishment flow — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.010.500.100.300` Edit the work template query for the retail store replenishment flow — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Configure the location directive for the retail store replenishment flow in Dynamics 365 Supply Chain Management (60.10.010.500.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Location directives
- Menu item: WHSLocDirTable
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/in-transit-processing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/control-warehouse-location-directives; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/create-location-directive; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/immediate-replenishment; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-acceptance-tests; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-license-plate-positioning; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/planned-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/put-to-wall-put-to-store; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/quality-check; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/release-to-warehouse-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/system-directed-work-sequencing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-min-max-replenishment-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-slotting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/zone-threshold-replenishment

On the Location directives page, create the location directive that tells warehouse work where to pick from or put to for the retail store replenishment flow. Set the work order type to Replenishment, name the directive, choose the scope, and define directive lines and actions. Questions to ask include which locations should be used first and whether picking is by single or multiple items. Listen for indicators such as fixed versus non-fixed locations, batch-enabled locations, and splitting or rounding rules.

Test cases:

- `60.10.010.500.200.100` Create the location directive for the retail store replenishment flow — ## Scoped inputs  Business identity strings are required and nonempty. Every other value assigned by an operation must be explicitly supplied in that operation's reviewed payload; descriptions are explicit strings (including an explicitly permitted empty value), references must already exist, and enum choices must be accepted by the exact target control. Read-only expected values are optional comparisons except the required record-selection key.  Required integer `@lineSequenceNumber` and `@actionSequenceNumber` distinguish the two Sequence number grids. Legacy `@sequenceNumber` is accepted only with an explicit line-versus-action scope; never apply it to both implicitly.  Comparison inputs retain `@fromQuantity` and `@toQuantity` as finite decimals with From <= To; `@allowNegativeInventory`, `@allowSplit`, `@batchEnabled`, `@restrictByUnit`, `@roundUpToUnit`, `@locatePackingQuantity` as booleans; `@scope` as Single item or Multiple items; `@fixedLocationUsage`, `@locateQuantity`, `@strategy`, `@workOrderType`, `@workType` as explicit accepted enum tokens; `@unit`, `@directiveCode`, `@immediateReplenishmentTemplate` as existing identifiers. These are customer choices, not source gaps.  Exact field bindings for the operations above:  | Variable | Observed control or scoped visible label | Field | |---|---|---| | `@name` | `WHSLocDirTable_LocDirNameDetails` | Name | | `@warehouse` | `InventLocationId` | Warehouse | | `@workOrderType` | `WorkTransType` | Work order type | | `@scope` | `WHSLocDirTable_ScopeDisplayMethod` | Scope |  Create returns integer `@createdLineSequenceNumber` from the newly inserted line and integer `@createdActionSequenceNumber` from its newly inserted action. These observed outputs are distinct from the existing View inputs `@lineSequenceNumber` and `@actionSequenceNumber`; never reuse one sequence across the two grids or manufacture a sequence value.  ### Create the location directive for the retail store replenishment flow  Expected result: The source-defined flow has one same-key directive with the requested new line and action, whose supplied header, quantity-range and strategy values are read back; query filtering and warehouse execution are not implied.  - 1. Open Display menu item `WHSLocDirTable` from `Warehouse management > Setup > Location directives`. Confirm the explicitly supplied legal entity `@dataAreaId`; the capture company is not a default. - 2. Require `@workOrderType` to equal the source-defined `Replenishment` for this flow; do not silently substitute another flow. Check the exact Warehouse + Work order type + Name scope for collisions and capture the surrounding directive order. - 3. Select the observed header New command. Set `WorkTransType` to the validated `@workOrderType`, `WHSLocDirTable_LocDirNameDetails` to `@name`, `InventLocationId` to `@warehouse`, and `WHSLocDirTable_ScopeDisplayMethod` to the explicit `@scope`. - 4. Open `GroupLinesPage` (Lines) and select the source-described New command in that FastTab, not header New. In the new `LinesGrid` row enter the reviewed decimal `@fromQuantity` in From quantity and `@toQuantity` in To quantity. Capture that row's displayed integer Sequence number as output `@createdLineSequenceNumber` for parent-line identity; do not infer sequence editability. - 5. Open `LocationDirectiveActionsPage` (Location Directive Actions) and select the source-described New command in that FastTab, not Lines New. In the new `LocationDirectiveActionsGrid` row select the explicitly reviewed `@strategy` in Strategy. Capture its displayed integer Sequence number as output `@createdActionSequenceNumber` within the newly created parent line. - 6. Select the observed **Save** command once. Retain any validation error without substituting values or replaying the write. - 7. Leave and reopen this same page/company. Select the same Warehouse + Work order type + Name, then line Sequence number `@createdLineSequenceNumber` and its child action Sequence number `@createdActionSequenceNumber`. Compare Name, Warehouse, Work order type, Scope, From quantity, To quantity and Strategy against every reviewed input. Report missing/duplicate/mismatching header, line or action without another write.
- `60.10.010.500.200.200` Edit the location directive query for the retail store replenishment flow — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Define retail store replenishment flow in Dynamics 365 Business Central (60.10.010.501)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Define steps and requirements for replenishment to ensure consistency of proper procedures

### Define return order receiving flow in Dynamics 365 Supply Chain Management (60.10.010.600)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Location directives; Warehouse management > Setup > Work > Work templates
- Menu item: WHSLocDirTable; WHSWorkTemplateTable
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/in-transit-processing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/change-work-pool-on-work; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/confirm-and-transfer; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/control-warehouse-location-directives; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/create-location-directive; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/immediate-replenishment; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-acceptance-tests; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-license-plate-positioning; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/partial-location-cycle-counting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/pick-line-grouping; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/planned-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/put-to-wall-put-to-store; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/quality-check; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/release-to-warehouse-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/system-directed-work-sequencing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/define-partial-location-cycle-counting-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/license-plate-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-min-max-replenishment-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-work-template-purchase-orders; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-slotting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/zone-threshold-replenishment

Define receiving of return orders from customers, linking them to their sales orders, quality control, and restocking/scrapping of items during the process.

#### Configure return item receiving policies in Dynamics 365 Supply Chain Management (60.10.010.600.020)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Mobile device > Return item receiving policies
- Menu item: &mi=Display:WHSReturnItemReceivingPolicy
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/sales-returns-unannounced; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-unannounced-returns-setup

A warehouse configuration owner maintains return item receiving policies when designing how workers receive unannounced customer returns. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > Mobile device > Return item receiving policies and identify each policy by Return item receiving policy ID and Description. This unannounced-return capability requires version 10.0.39 or later. The documented Return process choice distinguishes Blind return from Return details. A blind return does not require an advance return material authorization, return details record or original sales order during receiving. Return details instead uses a previously generated record, and only its listed items or variants, tracking dimensions and quantities can be returned through that process. For example, an unexpected package and a package carrying a known return ID need different receiving designs even if the same team handles both. The documented Create return order choice distinguishes a return order in the standard process from an inbound shipment order in Warehouse management only mode. For blind returns through inbound shipment orders, additional identifying information depends on the external source system; agree its account and document-type contract with the integration owner rather than assuming a universal default. Define the appropriate policy before the consuming mobile device menu item, then coordinate its Return item receiving policy ID with the selected receiving process. This receiving policy is separate from return item policies that determine return acceptance and from disposition codes that govern how received goods are handled. Coordinate those dependencies and the applicable warehouse parameters before operational use; a policy record alone does not establish a complete return flow. Questions to ask include which returns arrive without prior information, how a return ID is supplied, and who owns the source-system identification contract. Listen for indicators such as a blind return being sent through a return-details menu, expectations that unlisted quantities can be returned against a details record, or acceptance and receiving policies being treated as interchangeable.

Test cases:

- `60.10.010.600.020.010` Create return item receiving policy — Verify the Create action for return item receiving policy on Warehouse management > Setup > Mobile device > Return item receiving policies.
- `60.10.010.600.020.020` View return item receiving policy — Verify the View action for return item receiving policy on Warehouse management > Setup > Mobile device > Return item receiving policies.
- `60.10.010.600.020.030` Update return item receiving policy — Verify the Update action for return item receiving policy on Warehouse management > Setup > Mobile device > Return item receiving policies.
- `60.10.010.600.020.040` Delete return item receiving policy — Verify the Delete action for return item receiving policy on Warehouse management > Setup > Mobile device > Return item receiving policies.

#### Configure the work template for the return order receiving flow in Dynamics 365 Supply Chain Management (60.10.010.600.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Work > Work templates
- Menu item: WHSWorkTemplateTable
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/in-transit-processing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/change-work-pool-on-work; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/confirm-and-transfer; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/control-warehouse-location-directives; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/partial-location-cycle-counting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/pick-line-grouping; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/planned-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/put-to-wall-put-to-store; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/quality-check; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/release-to-warehouse-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/define-partial-location-cycle-counting-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/license-plate-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-min-max-replenishment-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-work-template-purchase-orders; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration

On the Work templates page, create and validate the work template that drives the return order receiving flow. Set the work order type to Return orders, give the template a code, mark it valid, and define the work lines. Questions to ask include how work should be grouped and prioritized for this flow, and which warehouse the template applies to. Listen for indicators such as manual versus automatic work processing, cluster or batch picking needs, and work pool routing.

Test cases:

- `60.10.010.600.100.100` Create the work template for the return order receiving flow — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.010.600.100.200` Copy an existing work template for the return order receiving flow — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.010.600.100.300` Edit the work template query for the return order receiving flow — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Configure the location directive for the return order receiving flow in Dynamics 365 Supply Chain Management (60.10.010.600.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Location directives
- Menu item: WHSLocDirTable
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/in-transit-processing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/control-warehouse-location-directives; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/create-location-directive; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/immediate-replenishment; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-acceptance-tests; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-license-plate-positioning; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/planned-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/put-to-wall-put-to-store; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/quality-check; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/release-to-warehouse-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/system-directed-work-sequencing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-min-max-replenishment-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-slotting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/zone-threshold-replenishment

On the Location directives page, create the location directive that tells warehouse work where to pick from or put to for the return order receiving flow. Set the work order type to Return orders, name the directive, choose the scope, and define directive lines and actions. Questions to ask include which locations should be used first and whether picking is by single or multiple items. Listen for indicators such as fixed versus non-fixed locations, batch-enabled locations, and splitting or rounding rules.

Test cases:

- `60.10.010.600.200.100` Create the location directive for the return order receiving flow — ## Scoped inputs  Business identity strings are required and nonempty. Every other value assigned by an operation must be explicitly supplied in that operation's reviewed payload; descriptions are explicit strings (including an explicitly permitted empty value), references must already exist, and enum choices must be accepted by the exact target control. Read-only expected values are optional comparisons except the required record-selection key.  Required integer `@lineSequenceNumber` and `@actionSequenceNumber` distinguish the two Sequence number grids. Legacy `@sequenceNumber` is accepted only with an explicit line-versus-action scope; never apply it to both implicitly.  Comparison inputs retain `@fromQuantity` and `@toQuantity` as finite decimals with From <= To; `@allowNegativeInventory`, `@allowSplit`, `@batchEnabled`, `@restrictByUnit`, `@roundUpToUnit`, `@locatePackingQuantity` as booleans; `@scope` as Single item or Multiple items; `@fixedLocationUsage`, `@locateQuantity`, `@strategy`, `@workOrderType`, `@workType` as explicit accepted enum tokens; `@unit`, `@directiveCode`, `@immediateReplenishmentTemplate` as existing identifiers. These are customer choices, not source gaps.  Exact field bindings for the operations above:  | Variable | Observed control or scoped visible label | Field | |---|---|---| | `@name` | `WHSLocDirTable_LocDirNameDetails` | Name | | `@warehouse` | `InventLocationId` | Warehouse | | `@workOrderType` | `WorkTransType` | Work order type | | `@scope` | `WHSLocDirTable_ScopeDisplayMethod` | Scope |  Create returns integer `@createdLineSequenceNumber` from the newly inserted line and integer `@createdActionSequenceNumber` from its newly inserted action. These observed outputs are distinct from the existing View inputs `@lineSequenceNumber` and `@actionSequenceNumber`; never reuse one sequence across the two grids or manufacture a sequence value.  ### Create the location directive for the return order receiving flow  Expected result: The source-defined flow has one same-key directive with the requested new line and action, whose supplied header, quantity-range and strategy values are read back; query filtering and warehouse execution are not implied.  - 1. Open Display menu item `WHSLocDirTable` from `Warehouse management > Setup > Location directives`. Confirm the explicitly supplied legal entity `@dataAreaId`; the capture company is not a default. - 2. Require `@workOrderType` to equal the source-defined `Return orders` for this flow; do not silently substitute another flow. Check the exact Warehouse + Work order type + Name scope for collisions and capture the surrounding directive order. - 3. Select the observed header New command. Set `WorkTransType` to the validated `@workOrderType`, `WHSLocDirTable_LocDirNameDetails` to `@name`, `InventLocationId` to `@warehouse`, and `WHSLocDirTable_ScopeDisplayMethod` to the explicit `@scope`. - 4. Open `GroupLinesPage` (Lines) and select the source-described New command in that FastTab, not header New. In the new `LinesGrid` row enter the reviewed decimal `@fromQuantity` in From quantity and `@toQuantity` in To quantity. Capture that row's displayed integer Sequence number as output `@createdLineSequenceNumber` for parent-line identity; do not infer sequence editability. - 5. Open `LocationDirectiveActionsPage` (Location Directive Actions) and select the source-described New command in that FastTab, not Lines New. In the new `LocationDirectiveActionsGrid` row select the explicitly reviewed `@strategy` in Strategy. Capture its displayed integer Sequence number as output `@createdActionSequenceNumber` within the newly created parent line. - 6. Select the observed **Save** command once. Retain any validation error without substituting values or replaying the write. - 7. Leave and reopen this same page/company. Select the same Warehouse + Work order type + Name, then line Sequence number `@createdLineSequenceNumber` and its child action Sequence number `@createdActionSequenceNumber`. Compare Name, Warehouse, Work order type, Scope, From quantity, To quantity and Strategy against every reviewed input. Report missing/duplicate/mismatching header, line or action without another write.
- `60.10.010.600.200.200` Edit the location directive query for the return order receiving flow — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Configure return item policies in Dynamics 365 Supply Chain Management (60.10.010.600.710)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Return items > Return item policies
- Menu item: WHSReturnItemPolicy
- Functional area: Functional areas > Operations > Item management > Engineering

Configure the captured Return item policies setup surface for the owning scenario. Use only the cached profile controls for `WHSReturnItemPolicy` and keep the task within configuration setup; transactional warehouse execution remains outside this system process.

Test cases:

- `60.10.010.600.710.010` Inspect visible Return item policies columns in Dynamics 365 Supply Chain Management — Prerequisite: the Return item policies page must display at least one record the tester is authorized to inspect. Supply this visible-record context before testing; stop if the list is empty or access is not authorized. This procedure does not select, filter, or open a specific record. Review only the displayed Item code, Item, Return acceptance, Allowed days for return columns without changing values or asserting a specific record identity.
- `60.10.010.600.710.100` Create return item policies — Prerequisite: open the committed Return item policies surface in USMF and use the captured `New` control. Verify one concrete objective: The captured New and Save controls are used to create a Return item policies record; no uncaptured persistence outcome beyond Save is asserted.
- `60.10.010.600.710.200` Delete return item policies — Prerequisite: open the committed Return item policies surface in USMF and use the captured `Delete` control. Verify one concrete objective: The captured Delete control is invoked for a selected Return item policies record; no uncaptured confirmation dialog or deletion outcome is asserted.
- `60.10.010.600.710.300` Update return item policies — Prerequisite: open the committed Return item policies surface in USMF and use the captured `Save` control. Verify one concrete objective: The captured Return item policies fields are changed and the Save control is invoked; no uncaptured downstream outcome is asserted.

### Define return order receiving flow in Dynamics 365 Business Central (60.10.010.601)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

Define steps and requirements for receiving to ensure consistency of proper procedures

### Define sales order picking flow in Dynamics 365 Supply Chain Management (60.10.010.700)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Location directives; Warehouse management > Setup > Work > Work templates
- Menu item: WHSLocDirTable; WHSWorkTemplateTable
- Functional area: Functional areas > Customer experience > Sales execution > Order entry
- References: https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/in-transit-processing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/change-work-pool-on-work; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/confirm-and-transfer; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/control-warehouse-location-directives; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/create-location-directive; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/immediate-replenishment; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-acceptance-tests; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-license-plate-positioning; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/partial-location-cycle-counting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/pick-line-grouping; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/planned-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/put-to-wall-put-to-store; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/quality-check; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/release-to-warehouse-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/system-directed-work-sequencing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/define-partial-location-cycle-counting-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/license-plate-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-min-max-replenishment-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-work-template-purchase-orders; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-slotting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/zone-threshold-replenishment

Define the steps to pick sales orders for outbound shipping, from release of the order to the warehouse, picking strategies, staging, packing, and loading of trucks outbound.

#### Configure the work template for the sales order picking flow in Dynamics 365 Supply Chain Management (60.10.010.700.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Work > Work templates
- Menu item: WHSWorkTemplateTable
- Functional area: Functional areas > Customer experience > Sales execution > Order entry
- References: https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/in-transit-processing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/change-work-pool-on-work; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/confirm-and-transfer; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/control-warehouse-location-directives; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/partial-location-cycle-counting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/pick-line-grouping; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/planned-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/put-to-wall-put-to-store; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/quality-check; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/release-to-warehouse-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/define-partial-location-cycle-counting-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/license-plate-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-min-max-replenishment-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-work-template-purchase-orders; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration

On the Work templates page, create and validate the work template that drives the sales order picking flow. Set the work order type to Sales orders, give the template a code, mark it valid, and define the work lines. Questions to ask include how work should be grouped and prioritized for this flow, and which warehouse the template applies to. Listen for indicators such as manual versus automatic work processing, cluster or batch picking needs, and work pool routing.

Test cases:

- `60.10.010.700.100.100` Create the work template for the sales order picking flow — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.010.700.100.200` Copy an existing work template for the sales order picking flow — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.010.700.100.300` Edit the work template query for the sales order picking flow — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Configure the location directive for the sales order picking flow in Dynamics 365 Supply Chain Management (60.10.010.700.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Location directives
- Menu item: WHSLocDirTable
- Functional area: Functional areas > Customer experience > Sales execution > Order entry
- References: https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/in-transit-processing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/control-warehouse-location-directives; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/create-location-directive; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/immediate-replenishment; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-acceptance-tests; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-license-plate-positioning; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/planned-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/put-to-wall-put-to-store; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/quality-check; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/release-to-warehouse-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/system-directed-work-sequencing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-min-max-replenishment-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-slotting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/zone-threshold-replenishment

On the Location directives page, create the location directive that tells warehouse work where to pick from or put to for the sales order picking flow. Set the work order type to Sales orders, name the directive, choose the scope, and define directive lines and actions. Questions to ask include which locations should be used first and whether picking is by single or multiple items. Listen for indicators such as fixed versus non-fixed locations, batch-enabled locations, and splitting or rounding rules.

Test cases:

- `60.10.010.700.200.100` Create the location directive for the sales order picking flow — ## Scoped inputs  Business identity strings are required and nonempty. Every other value assigned by an operation must be explicitly supplied in that operation's reviewed payload; descriptions are explicit strings (including an explicitly permitted empty value), references must already exist, and enum choices must be accepted by the exact target control. Read-only expected values are optional comparisons except the required record-selection key.  Required integer `@lineSequenceNumber` and `@actionSequenceNumber` distinguish the two Sequence number grids. Legacy `@sequenceNumber` is accepted only with an explicit line-versus-action scope; never apply it to both implicitly.  Comparison inputs retain `@fromQuantity` and `@toQuantity` as finite decimals with From <= To; `@allowNegativeInventory`, `@allowSplit`, `@batchEnabled`, `@restrictByUnit`, `@roundUpToUnit`, `@locatePackingQuantity` as booleans; `@scope` as Single item or Multiple items; `@fixedLocationUsage`, `@locateQuantity`, `@strategy`, `@workOrderType`, `@workType` as explicit accepted enum tokens; `@unit`, `@directiveCode`, `@immediateReplenishmentTemplate` as existing identifiers. These are customer choices, not source gaps.  Exact field bindings for the operations above:  | Variable | Observed control or scoped visible label | Field | |---|---|---| | `@name` | `WHSLocDirTable_LocDirNameDetails` | Name | | `@warehouse` | `InventLocationId` | Warehouse | | `@workOrderType` | `WorkTransType` | Work order type | | `@scope` | `WHSLocDirTable_ScopeDisplayMethod` | Scope |  Create returns integer `@createdLineSequenceNumber` from the newly inserted line and integer `@createdActionSequenceNumber` from its newly inserted action. These observed outputs are distinct from the existing View inputs `@lineSequenceNumber` and `@actionSequenceNumber`; never reuse one sequence across the two grids or manufacture a sequence value.  ### Create the location directive for the sales order picking flow  Expected result: The source-defined flow has one same-key directive with the requested new line and action, whose supplied header, quantity-range and strategy values are read back; query filtering and warehouse execution are not implied.  - 1. Open Display menu item `WHSLocDirTable` from `Warehouse management > Setup > Location directives`. Confirm the explicitly supplied legal entity `@dataAreaId`; the capture company is not a default. - 2. Require `@workOrderType` to equal the source-defined `Sales orders` for this flow; do not silently substitute another flow. Check the exact Warehouse + Work order type + Name scope for collisions and capture the surrounding directive order. - 3. Select the observed header New command. Set `WorkTransType` to the validated `@workOrderType`, `WHSLocDirTable_LocDirNameDetails` to `@name`, `InventLocationId` to `@warehouse`, and `WHSLocDirTable_ScopeDisplayMethod` to the explicit `@scope`. - 4. Open `GroupLinesPage` (Lines) and select the source-described New command in that FastTab, not header New. In the new `LinesGrid` row enter the reviewed decimal `@fromQuantity` in From quantity and `@toQuantity` in To quantity. Capture that row's displayed integer Sequence number as output `@createdLineSequenceNumber` for parent-line identity; do not infer sequence editability. - 5. Open `LocationDirectiveActionsPage` (Location Directive Actions) and select the source-described New command in that FastTab, not Lines New. In the new `LocationDirectiveActionsGrid` row select the explicitly reviewed `@strategy` in Strategy. Capture its displayed integer Sequence number as output `@createdActionSequenceNumber` within the newly created parent line. - 6. Select the observed **Save** command once. Retain any validation error without substituting values or replaying the write. - 7. Leave and reopen this same page/company. Select the same Warehouse + Work order type + Name, then line Sequence number `@createdLineSequenceNumber` and its child action Sequence number `@createdActionSequenceNumber`. Compare Name, Warehouse, Work order type, Scope, From quantity, To quantity and Strategy against every reviewed input. Report missing/duplicate/mismatching header, line or action without another write.
- `60.10.010.700.200.200` Edit the location directive query for the sales order picking flow — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Define sales order picking flow in Dynamics 365 Business Central (60.10.010.701)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

By using workflow, set specific processes and procedures to ensure adherence to warehouse policies

### Define transfer order picking flow in Dynamics 365 Supply Chain Management (60.10.010.800)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Location directives; Warehouse management > Setup > Work > Work templates
- Menu item: WHSLocDirTable; WHSWorkTemplateTable
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/in-transit-processing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/change-work-pool-on-work; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/confirm-and-transfer; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/control-warehouse-location-directives; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/create-location-directive; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/immediate-replenishment; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-acceptance-tests; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-license-plate-positioning; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/partial-location-cycle-counting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/pick-line-grouping; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/planned-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/put-to-wall-put-to-store; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/quality-check; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/release-to-warehouse-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/system-directed-work-sequencing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/define-partial-location-cycle-counting-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/license-plate-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-min-max-replenishment-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-work-template-purchase-orders; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-slotting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/zone-threshold-replenishment

Define the steps to pick transfer orders that will be loaded to vehicles and shipped to other sites/warehouses.

#### Configure the work template for the transfer order picking flow in Dynamics 365 Supply Chain Management (60.10.010.800.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Work > Work templates
- Menu item: WHSWorkTemplateTable
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/in-transit-processing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/change-work-pool-on-work; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/confirm-and-transfer; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/control-warehouse-location-directives; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/partial-location-cycle-counting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/pick-line-grouping; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/planned-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/put-to-wall-put-to-store; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/quality-check; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/release-to-warehouse-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/define-partial-location-cycle-counting-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/license-plate-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-min-max-replenishment-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-work-template-purchase-orders; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration

On the Work templates page, create and validate the work template that drives the transfer order picking flow. Set the work order type to Transfer issue, give the template a code, mark it valid, and define the work lines. Questions to ask include how work should be grouped and prioritized for this flow, and which warehouse the template applies to. Listen for indicators such as manual versus automatic work processing, cluster or batch picking needs, and work pool routing.

Test cases:

- `60.10.010.800.100.100` Create the work template for the transfer order picking flow — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.010.800.100.200` Copy an existing work template for the transfer order picking flow — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.010.800.100.300` Edit the work template query for the transfer order picking flow — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Configure the location directive for the transfer order picking flow in Dynamics 365 Supply Chain Management (60.10.010.800.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Location directives
- Menu item: WHSLocDirTable
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/in-transit-processing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/control-warehouse-location-directives; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/create-location-directive; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/immediate-replenishment; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-acceptance-tests; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-license-plate-positioning; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/planned-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/put-to-wall-put-to-store; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/quality-check; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/release-to-warehouse-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/system-directed-work-sequencing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-min-max-replenishment-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-slotting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/zone-threshold-replenishment

On the Location directives page, create the location directive that tells warehouse work where to pick from or put to for the transfer order picking flow. Set the work order type to Transfer issue, name the directive, choose the scope, and define directive lines and actions. Questions to ask include which locations should be used first and whether picking is by single or multiple items. Listen for indicators such as fixed versus non-fixed locations, batch-enabled locations, and splitting or rounding rules.

Test cases:

- `60.10.010.800.200.100` Create the location directive for the transfer order picking flow — ## Scoped inputs  Business identity strings are required and nonempty. Every other value assigned by an operation must be explicitly supplied in that operation's reviewed payload; descriptions are explicit strings (including an explicitly permitted empty value), references must already exist, and enum choices must be accepted by the exact target control. Read-only expected values are optional comparisons except the required record-selection key.  Required integer `@lineSequenceNumber` and `@actionSequenceNumber` distinguish the two Sequence number grids. Legacy `@sequenceNumber` is accepted only with an explicit line-versus-action scope; never apply it to both implicitly.  Comparison inputs retain `@fromQuantity` and `@toQuantity` as finite decimals with From <= To; `@allowNegativeInventory`, `@allowSplit`, `@batchEnabled`, `@restrictByUnit`, `@roundUpToUnit`, `@locatePackingQuantity` as booleans; `@scope` as Single item or Multiple items; `@fixedLocationUsage`, `@locateQuantity`, `@strategy`, `@workOrderType`, `@workType` as explicit accepted enum tokens; `@unit`, `@directiveCode`, `@immediateReplenishmentTemplate` as existing identifiers. These are customer choices, not source gaps.  Exact field bindings for the operations above:  | Variable | Observed control or scoped visible label | Field | |---|---|---| | `@name` | `WHSLocDirTable_LocDirNameDetails` | Name | | `@warehouse` | `InventLocationId` | Warehouse | | `@workOrderType` | `WorkTransType` | Work order type | | `@scope` | `WHSLocDirTable_ScopeDisplayMethod` | Scope |  Create returns integer `@createdLineSequenceNumber` from the newly inserted line and integer `@createdActionSequenceNumber` from its newly inserted action. These observed outputs are distinct from the existing View inputs `@lineSequenceNumber` and `@actionSequenceNumber`; never reuse one sequence across the two grids or manufacture a sequence value.  ### Create the location directive for the transfer order picking flow  Expected result: The source-defined flow has one same-key directive with the requested new line and action, whose supplied header, quantity-range and strategy values are read back; query filtering and warehouse execution are not implied.  - 1. Open Display menu item `WHSLocDirTable` from `Warehouse management > Setup > Location directives`. Confirm the explicitly supplied legal entity `@dataAreaId`; the capture company is not a default. - 2. Require `@workOrderType` to equal the source-defined `Transfer issue` for this flow; do not silently substitute another flow. Check the exact Warehouse + Work order type + Name scope for collisions and capture the surrounding directive order. - 3. Select the observed header New command. Set `WorkTransType` to the validated `@workOrderType`, `WHSLocDirTable_LocDirNameDetails` to `@name`, `InventLocationId` to `@warehouse`, and `WHSLocDirTable_ScopeDisplayMethod` to the explicit `@scope`. - 4. Open `GroupLinesPage` (Lines) and select the source-described New command in that FastTab, not header New. In the new `LinesGrid` row enter the reviewed decimal `@fromQuantity` in From quantity and `@toQuantity` in To quantity. Capture that row's displayed integer Sequence number as output `@createdLineSequenceNumber` for parent-line identity; do not infer sequence editability. - 5. Open `LocationDirectiveActionsPage` (Location Directive Actions) and select the source-described New command in that FastTab, not Lines New. In the new `LocationDirectiveActionsGrid` row select the explicitly reviewed `@strategy` in Strategy. Capture its displayed integer Sequence number as output `@createdActionSequenceNumber` within the newly created parent line. - 6. Select the observed **Save** command once. Retain any validation error without substituting values or replaying the write. - 7. Leave and reopen this same page/company. Select the same Warehouse + Work order type + Name, then line Sequence number `@createdLineSequenceNumber` and its child action Sequence number `@createdActionSequenceNumber`. Compare Name, Warehouse, Work order type, Scope, From quantity, To quantity and Strategy against every reviewed input. Report missing/duplicate/mismatching header, line or action without another write.
- `60.10.010.800.200.200` Edit the location directive query for the transfer order picking flow — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Define transfer order picking flow in Dynamics 365 Business Central (60.10.010.801)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

By using workflow, set specific processes and procedures to ensure adherence to warehouse policies

### Define transfer order receiving flow in Dynamics 365 Supply Chain Management (60.10.010.900)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Location directives; Warehouse management > Setup > Work > Work templates
- Menu item: WHSLocDirTable; WHSWorkTemplateTable
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/in-transit-processing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/change-work-pool-on-work; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/confirm-and-transfer; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/control-warehouse-location-directives; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/create-location-directive; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/immediate-replenishment; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-acceptance-tests; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-license-plate-positioning; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/partial-location-cycle-counting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/pick-line-grouping; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/planned-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/put-to-wall-put-to-store; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/quality-check; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/release-to-warehouse-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/system-directed-work-sequencing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/define-partial-location-cycle-counting-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/license-plate-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-min-max-replenishment-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-work-template-purchase-orders; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-slotting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/zone-threshold-replenishment

Define the process to receive transfer orders as they arrive to the site/warehouse, including put-away and cross-docking strategies.

#### Configure the work template for the transfer order receiving flow in Dynamics 365 Supply Chain Management (60.10.010.900.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Work > Work templates
- Menu item: WHSWorkTemplateTable
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/in-transit-processing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/change-work-pool-on-work; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/confirm-and-transfer; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/control-warehouse-location-directives; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/partial-location-cycle-counting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/pick-line-grouping; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/planned-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/put-to-wall-put-to-store; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/quality-check; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/release-to-warehouse-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/define-partial-location-cycle-counting-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/license-plate-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-min-max-replenishment-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-work-template-purchase-orders; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration

On the Work templates page, create and validate the work template that drives the transfer order receiving flow. Set the work order type to Transfer receipt, give the template a code, mark it valid, and define the work lines. Questions to ask include how work should be grouped and prioritized for this flow, and which warehouse the template applies to. Listen for indicators such as manual versus automatic work processing, cluster or batch picking needs, and work pool routing.

Test cases:

- `60.10.010.900.100.100` Create the work template for the transfer order receiving flow — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.010.900.100.200` Copy an existing work template for the transfer order receiving flow — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.010.900.100.300` Edit the work template query for the transfer order receiving flow — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Configure the location directive for the transfer order receiving flow in Dynamics 365 Supply Chain Management (60.10.010.900.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Location directives
- Menu item: WHSLocDirTable
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/in-transit-processing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/control-warehouse-location-directives; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/create-location-directive; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/immediate-replenishment; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-acceptance-tests; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-license-plate-positioning; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/planned-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/put-to-wall-put-to-store; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/quality-check; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/release-to-warehouse-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/system-directed-work-sequencing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-min-max-replenishment-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-slotting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/zone-threshold-replenishment

On the Location directives page, create the location directive that tells warehouse work where to pick from or put to for the transfer order receiving flow. Set the work order type to Transfer receipt, name the directive, choose the scope, and define directive lines and actions. Questions to ask include which locations should be used first and whether picking is by single or multiple items. Listen for indicators such as fixed versus non-fixed locations, batch-enabled locations, and splitting or rounding rules.

Test cases:

- `60.10.010.900.200.100` Create the location directive for the transfer order receiving flow — ## Scoped inputs  Business identity strings are required and nonempty. Every other value assigned by an operation must be explicitly supplied in that operation's reviewed payload; descriptions are explicit strings (including an explicitly permitted empty value), references must already exist, and enum choices must be accepted by the exact target control. Read-only expected values are optional comparisons except the required record-selection key.  Required integer `@lineSequenceNumber` and `@actionSequenceNumber` distinguish the two Sequence number grids. Legacy `@sequenceNumber` is accepted only with an explicit line-versus-action scope; never apply it to both implicitly.  Comparison inputs retain `@fromQuantity` and `@toQuantity` as finite decimals with From <= To; `@allowNegativeInventory`, `@allowSplit`, `@batchEnabled`, `@restrictByUnit`, `@roundUpToUnit`, `@locatePackingQuantity` as booleans; `@scope` as Single item or Multiple items; `@fixedLocationUsage`, `@locateQuantity`, `@strategy`, `@workOrderType`, `@workType` as explicit accepted enum tokens; `@unit`, `@directiveCode`, `@immediateReplenishmentTemplate` as existing identifiers. These are customer choices, not source gaps.  Exact field bindings for the operations above:  | Variable | Observed control or scoped visible label | Field | |---|---|---| | `@name` | `WHSLocDirTable_LocDirNameDetails` | Name | | `@warehouse` | `InventLocationId` | Warehouse | | `@workOrderType` | `WorkTransType` | Work order type | | `@scope` | `WHSLocDirTable_ScopeDisplayMethod` | Scope |  Create returns integer `@createdLineSequenceNumber` from the newly inserted line and integer `@createdActionSequenceNumber` from its newly inserted action. These observed outputs are distinct from the existing View inputs `@lineSequenceNumber` and `@actionSequenceNumber`; never reuse one sequence across the two grids or manufacture a sequence value.  ### Create the location directive for the transfer order receiving flow  Expected result: The source-defined flow has one same-key directive with the requested new line and action, whose supplied header, quantity-range and strategy values are read back; query filtering and warehouse execution are not implied.  - 1. Open Display menu item `WHSLocDirTable` from `Warehouse management > Setup > Location directives`. Confirm the explicitly supplied legal entity `@dataAreaId`; the capture company is not a default. - 2. Require `@workOrderType` to equal the source-defined `Transfer receipt` for this flow; do not silently substitute another flow. Check the exact Warehouse + Work order type + Name scope for collisions and capture the surrounding directive order. - 3. Select the observed header New command. Set `WorkTransType` to the validated `@workOrderType`, `WHSLocDirTable_LocDirNameDetails` to `@name`, `InventLocationId` to `@warehouse`, and `WHSLocDirTable_ScopeDisplayMethod` to the explicit `@scope`. - 4. Open `GroupLinesPage` (Lines) and select the source-described New command in that FastTab, not header New. In the new `LinesGrid` row enter the reviewed decimal `@fromQuantity` in From quantity and `@toQuantity` in To quantity. Capture that row's displayed integer Sequence number as output `@createdLineSequenceNumber` for parent-line identity; do not infer sequence editability. - 5. Open `LocationDirectiveActionsPage` (Location Directive Actions) and select the source-described New command in that FastTab, not Lines New. In the new `LocationDirectiveActionsGrid` row select the explicitly reviewed `@strategy` in Strategy. Capture its displayed integer Sequence number as output `@createdActionSequenceNumber` within the newly created parent line. - 6. Select the observed **Save** command once. Retain any validation error without substituting values or replaying the write. - 7. Leave and reopen this same page/company. Select the same Warehouse + Work order type + Name, then line Sequence number `@createdLineSequenceNumber` and its child action Sequence number `@createdActionSequenceNumber`. Compare Name, Warehouse, Work order type, Scope, From quantity, To quantity and Strategy against every reviewed input. Report missing/duplicate/mismatching header, line or action without another write.
- `60.10.010.900.200.200` Edit the location directive query for the transfer order receiving flow — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Define transfer order receiving flow in Dynamics 365 Business Central (60.10.010.901)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

By using workflow, set specific processes and procedures to ensure adherence to warehouse policies

## Design warehouse layout (60.10.020.000)

- Work item type: Process
- Type: Master data
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.4.3 Operate warehousing
- Functional area: Business process catalog > Inventory to deliver

Designing warehouse layout in Dynamics 365 finance and operations apps involves setting up the physical and logical structure of the warehouse, including zones, aisles, bins, shelves, and locations. It requires configuring location profiles, location formats, and mapping the warehouse structure in the system to support efficient storage and retrieval of goods.

### Configure warehouse handling-unit and identifier setup in Dynamics 365 Supply Chain Management (60.10.020.010)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Functional areas > Operations > Service operations > Service delivery

Configure the shared handling-unit, unit-sequence, and number-sequence settings used to identify and manage inventory across the warehouse structure.

#### Configure license plates in Dynamics 365 Supply Chain Management (60.10.020.010.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Warehouse > License plates
- Menu item: &mi=Display:WHSLicensePlate
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-license-plate-positioning; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/mixed-license-plate-receiving; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/register-items-advanced-warehousing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehousing-mobile-device-app-license-plate-receiving

Configure and maintain Warehouse management > Setup > Warehouse > License plates for the parent scenario.

Test cases:

- `60.10.020.010.010.010` View license plate — Verify the View action for license plate on Warehouse management > Setup > Warehouse > License plates.

#### Configure unit sequence groups in Dynamics 365 Supply Chain Management (60.10.020.010.020)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Warehouse > Unit sequence groups
- Menu item: &mi=Display:WHSUOMSeqGroupTable
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/inbound-putaway-by-container-type; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/unit-measure-stocking-policies; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/upgrade-migration-warehouse-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-exchange-data

A warehouse configuration specialist maintains unit sequence groups when products must be handled in related units such as individual pieces, boxes, and pallets. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > Warehouse > Unit sequence groups to identify the group and order its unit lines from smallest to largest. Review the smallest unit against the assigned products' inventory unit, or their catch weight unit where applicable, and establish the required conversions among the units. A saved line's Unit value cannot be changed. Line policies control license plate grouping, units available for cycle counting, and defaults for receiving, production, or material consumption. Coordinate those choices with mobile device setup and product assignments rather than assuming that a group alone activates every flow. A default receiving unit is a suggested mobile input; it does not force warehouse work to use that unit. The system can represent work in another unit from the sequence according to the quantity and conversions. For example, full pallets and a remaining part-pallet quantity can need different representations without changing the product's base inventory unit. Questions to ask include which packaging levels workers actually use, how conversions are maintained, and where a default or grouping choice could conflict with counting or receiving practice. Listen for indicators such as unexpected work units, fractional quantities, missing count units, or repeated manual conversion between boxes and pieces.

Test cases:

- `60.10.020.010.020.100` View unit sequence group — ### View Unit sequence groups  Description: Use this operation to verify an existing unit sequence group and its ordered unit lines without changing it.  Expected result: The selected unit sequence group and its supplied line values are visible.  - 1. **Click Modules** From the Dynamics 365 home page, click Modules. - 2. **Expand Warehouse management** Expand Warehouse management in the Modules navigation pane. - 3. **Expand Setup** Expand Setup in the Modules navigation pane. - 4. **Expand Warehouse** Expand Warehouse in the Modules navigation pane. - 5. **Click Unit sequence groups** Click Unit sequence groups to open the page. - 6. **Select the Unit sequence group ID** Select `@unitSequenceGroupID` in the Unit sequence groups grid. - 7. **Confirm Name** Confirm the Name value. - 8. **Expand Line details** Expand the Line details FastTab. - 9. **Select Unit** Select `@unit` in the lines grid when a line is supplied. - 10. **Confirm the line values** Confirm each supplied line value for `@unit`.
- `60.10.020.010.020.200` Create ordered lines in an existing unit sequence group — Create ordered lines in an existing unit sequence group. Require explicit company, exact existing identity, complete reviewed inputs and fresh before-images; no defaults, unrelated changes or replay after uncertain effects.

#### Configure number sequence extensions in Dynamics 365 Supply Chain Management (60.10.020.010.030)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Number sequence extensions
- Menu item: &mi=Display:WHSNumberSequenceExt
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-number-sequence-extensions

Configure and maintain Warehouse management > Setup > Number sequence extensions for the parent scenario.

Test cases:

- `60.10.020.010.030.100` View number sequence extension — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Define warehouse locations in Dynamics 365 Supply Chain Management (60.10.020.100)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Warehouse > Locations
- Menu item: WHSLocationTable
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

In Dynamics 365 Supply Chain Management, warehouse locations are defined using a hierarchical structure that includes warehouses, zones, and bins. This structure helps manage inventory within a warehouse by organizing it into smaller, more manageable areas. The locations will be defined with any particular naming convention when in racks, aisles, bins, or positions within the locations.

#### Configure dock management profiles in Dynamics 365 Supply Chain Management (60.10.020.100.080)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Warehouse > Dock management profiles
- Menu item: &mi=Display:WHSDockMgmtProfile
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Configure and maintain Warehouse management > Setup > Warehouse > Dock management profiles for the parent scenario.

Test cases:

- `60.10.020.100.080.100` Create dock management profile — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.020.100.080.200` View dock management profile — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.020.100.080.300` Update dock management profile — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.020.100.080.400` Delete dock management profile — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.020.100.080.500` Attempt to create a dock management profile without inventory types that should not be mixed — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.

#### Configure location formats in Dynamics 365 Supply Chain Management (60.10.020.100.090)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Warehouse > Location formats
- Menu item: &mi=Display:WHSLocationFormat
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/configure-locations-wms-enabled-warehouse

A warehouse configuration specialist maintains location formats when the warehouse needs consistent names for aisles, racks, shelves, bins, or other physical positions. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > Warehouse > Location formats to identify the format and define its ordered segments on the Details tab. For each segment, maintain the line number, business description, length, and separator. The total length of segments and separators cannot exceed ten characters. A location profile references the format, and the location setup wizard can use it when generating a range of locations. For example, a structured aisle-rack-shelf-bin name can help workers and planners recognize a position consistently. Agree the naming convention with the warehouse team before applying it to profiles or producing labels, and review existing consumers before changing a shared format. Maintaining the format does not create physical locations, rename existing locations, or prove that a generated layout is ready for operations. Questions to ask include which parts of an address workers need to recognize, how future areas fit within the naming limit, and who coordinates changes with labels and mobile processes. Listen for indicators such as inconsistent abbreviations, location names that exceed the available length, or different teams using the same segment for different purposes.

Test cases:

- `60.10.020.100.090.100` Create location format — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.020.100.090.200` View location format — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.020.100.090.300` Update location format — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.020.100.090.400` Delete location format — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.020.100.090.500` Attempt to create a location format without a segment description — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.

#### Define warehouse locations in Dynamics 365 Supply Chain Management (60.10.020.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Warehouse > Locations
- Menu item: WHSLocationTable
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Create the warehouse location records that define the warehouse layout. Questions to ask include how the warehouse is physically organized and how locations map to storage and picking. Listen for indicators such as zone-based directives, mixed storage rules, and capacity constraints.

Test cases:

- `60.10.020.100.100.100` Create warehouse location — Use the captured create action on Locations.
- `60.10.020.100.100.200` View a warehouse location — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.020.100.100.300` Update warehouse location — Use the captured update action on Locations.
- `60.10.020.100.100.400` Delete warehouse location — Use the captured delete action on Locations.
- `60.10.020.100.100.500` Generate location check digit — Use the captured Generate check digit action on Locations.

#### Configure location setup wizard in Dynamics 365 Supply Chain Management (60.10.020.100.110)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Warehouse > Location setup wizard
- Menu item: &mi=Display:WHSLocationBuild
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/additional-location-zones; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/configure-locations-wms-enabled-warehouse; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration

Configure and maintain Warehouse management > Setup > Warehouse > Location setup wizard for the parent scenario.

Test cases:

- `60.10.020.100.110.100` Create warehouse locations — Create the caller-approved warehouse location set using the Location setup wizard. Verify the explicit legal entity and existing warehouse, zone, location profile and format before setting ordered segment ranges. Review exact expected identifiers and the complete cross-product; stop on existing-location collisions or unresolved references. Click the captured CreateButton once only after approval. Reconcile actual effects on the documented Locations page by every exact Warehouse/Location tuple and expected profile/zone; do not substitute counts for identity checks or authorize operational use.

#### Configure location stocking limits in Dynamics 365 Supply Chain Management (60.10.020.100.120)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Warehouse > Location stocking limits
- Menu item: &mi=Display:WHSLocationLimit
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/inbound-putaway-by-container-type; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-stocking-limits; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/replenishment-over-location-capacity; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/configure-locations-wms-enabled-warehouse

A warehouse configuration specialist maintains location stocking limits when putaway planning needs quantity-based capacity controls for warehouse locations. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > Warehouse > Location stocking limits to define limits for products, product variants, or container types. Review the applicable warehouse, location profile, location, pack size category, item, unit, and quantity rather than treating a broad limit as the only matching rule. The system selects the most detailed matching record first, and evaluates remaining capacity using that record's quantity and unit context. Unit conversions matter: if a required conversion is missing, a stocking-limit record can be skipped. For example, different item sizes stored in the same area can need different quantity limits even when workers think of the space in pallets. Coordinate the quantities with the physical layout and distinguish these rules from advanced volumetric calculations on location profiles. Also review replenishment exceptions separately; a stocking limit is not a universal guarantee that no process can exceed capacity or a replacement for a replenishment template. Questions to ask include how capacity was measured, which rule should win when several match, and how mixed quantities and units are represented. Listen for indicators such as unexpected putaway locations, missing unit conversions, or limits maintained in units that do not reflect the warehouse's actual handling practice.

Test cases:

- `60.10.020.100.120.100` Create location stocking limit — ### Create location stocking limit  Description: Use this operation when a new location stocking limit record is required.  Expected result: Save is invoked without a reported validation error and the requested displayed values match the supplied typed inputs. Independent persistence and downstream results are not assumed.  - 1. **Click Modules** From the Dynamics 365 home page, click Modules. - 2. **Expand Warehouse management** Expand Warehouse management in the module navigation pane. - 3. **Expand Setup** Expand Setup in the module navigation pane. - 4. **Expand Warehouse** Expand Warehouse in the module navigation pane. - 5. **Click Location stocking limits** Click Location stocking limits. - 6. **Select Products** Select the captured Products tab. This procedure configures product stocking limits; it does not invent variant/container keys. - 7. **Check the proposed identity** Compare existing displayed identities with Warehouse selection = `@warehouseSelection`, conditional Warehouse group = `@warehouseGroup` or Warehouse = `@warehouse`, and the explicitly approved Location = `@location`, Location profile ID = `@locationProfileID`, Item number = `@itemNumber` and Pack size category ID = `@packSizeCategoryID` criteria. Treat an explicitly approved product-supported blank as a scope value, never an omitted parameter in the exact current company. Stop on a matching existing record or incomplete identity; do not overwrite or invent a new key. - 8. **Click New** Click New to create a location stocking limit. - 9. **Select a Warehouse** Set Warehouse (the exact field label specified by the catalog task; no New-entry selector is inferred from a list column) to `@warehouse`. Validate the supplied string before entry; do not invent a value. - 10. **Optionally select a Location** When this optional field is explicitly included in the requested change, set Location (the exact field label specified by the catalog task; no New-entry selector is inferred from a list column) to `@location`. Validate the supplied string before entry; do not invent a value. - 11. **Optionally select a Location profile ID** When this optional field is explicitly included in the requested change, set Location profile ID (the exact field label specified by the catalog task; no New-entry selector is inferred from a list column) to `@locationProfileId`. Validate the supplied string before entry; do not invent a value. - 12. **Optionally select an Item number** When this optional field is explicitly included in the requested change, set Item number (the exact field label specified by the catalog task; no New-entry selector is inferred from a list column) to `@itemNumber`. Validate the supplied string before entry; do not invent a value. - 13. **Enter a Quantity** Set Quantity (the exact field label specified by the catalog task; no New-entry selector is inferred from a list column) to `@quantity`. Validate the supplied decimal before entry; do not invent a value. - 14. **Set the approved pack-size criterion** When explicitly included, set Pack size category ID to existing `@packSizeCategoryID`, as supported by the documented Products-tab setup. Never invent or create a pack-size category. - 15. **Set the approved capacity unit** When explicitly included, set Unit to required existing `@unit`; require an applicable product conversion. An explicit supported blank uses inventory-unit calculations; absence must not be coerced to blank. - 16. **Check unlimited-capacity behavior** Compare the displayed Allow unlimited quantity with required boolean `@allowUnlimitedQuantity`. Do not save an unintended unlimited policy; if its value differs and no supported assignment is available, retain the discrepancy for source recovery rather than guessing a control. - 17. **Click Save** Click the captured Save control only after all requested assignments and product-mandatory fields are satisfied. Stop on any validation error; do not claim independent persistence from invoking Save. - 18. **Compare the visible assigned values** For this exact selected record, compare Warehouse = `@warehouse`; Location = `@location`; Location profile ID = `@locationProfileId`; Item number = `@itemNumber`; Quantity = `@quantity`; Unit = `@unit`. Compare an optional field only when explicitly supplied for this operation; otherwise retain and compare its before-image. Preserve typed zero, false and a supported explicit null. Record the actual values and stop on a difference or validation error; Save invocation alone is not independent persistence or a downstream business result.
- `60.10.020.100.120.200` View location stocking limit — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.020.100.120.300` Update location stocking limit — ### Update location stocking limit  Description: Use this operation when the existing location stocking limit configuration must be changed.  Expected result: Save is invoked without a reported validation error and the requested displayed values match the supplied typed inputs. Independent persistence and downstream results are not assumed.  - 1. **Click Modules** From the Dynamics 365 home page, click Modules. - 2. **Expand Warehouse management** Expand Warehouse management in the module navigation pane. - 3. **Expand Setup** Expand Setup in the module navigation pane. - 4. **Expand Warehouse** Expand Warehouse in the module navigation pane. - 5. **Click Location stocking limits** Click Location stocking limits. - 6. **Select the location stocking limit** Select the exact existing record by Warehouse selection = `@warehouseSelection`, conditional Warehouse group = `@warehouseGroup` or Warehouse = `@warehouse`, and the explicitly approved Location = `@location`, Location profile ID = `@locationProfileID`, Item number = `@itemNumber` and Pack size category ID = `@packSizeCategoryID` criteria. Treat an explicitly approved product-supported blank as a scope value, never an omitted parameter. Stop if absent or ambiguous; never select by Description alone or alter identity fields. - 7. **Enter a Quantity** Set Quantity (the exact field label specified by the catalog task; no New-entry selector is inferred from a list column) to `@updatedQuantity`. Validate the supplied decimal before entry; do not invent a value. - 8. **Click Save** Click the captured Save control only after all requested assignments and product-mandatory fields are satisfied. Stop on any validation error; do not claim independent persistence from invoking Save. - 9. **Compare the visible assigned values** For this exact selected record, compare Quantity = `@updatedQuantity`. Compare an optional field only when explicitly supplied for this operation; otherwise retain and compare its before-image. Preserve typed zero, false and a supported explicit null. Record the actual values and stop on a difference or validation error; Save invocation alone is not independent persistence or a downstream business result.
- `60.10.020.100.120.400` Delete location stocking limit — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.020.100.120.500` Attempt to create a location stocking limit without a warehouse — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.

#### Configure location types in Dynamics 365 Supply Chain Management (60.10.020.100.130)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Warehouse > Location types
- Menu item: &mi=Display:WHSLocationType
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-sorting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/packing-containers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/put-to-wall-put-to-store; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/configure-locations-wms-enabled-warehouse; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration

A warehouse configuration specialist maintains location types when the warehouse design needs clear categories for positions that serve different operational purposes. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > Warehouse > Location types to maintain the type identifier and a description that explains its intended use. Location profiles reference the type, and warehouse management processes can use it as a filtering option. Coordinate staging and final shipping types with Warehouse management parameters; packing locations also rely on the configured packing location type. For example, distinguishing a packing station from a final shipping dock helps the wider setup recognize the correct handoff in an outbound flow. Creating a type alone does not create a location, direct work to it, or enable a packing or shipping process. Review the profiles, parameter assignments, and template queries that consume an existing type before changing its meaning. Use names that describe the physical or process role rather than assuming that a familiar abbreviation carries a built-in rule. Questions to ask include which operational differences require separate categories, who owns their definitions, and how the team keeps profile and parameter choices aligned. Listen for indicators such as packing locations not recognized by the process, ambiguous staging names, or one type reused for positions with conflicting purposes.

Test cases:

- `60.10.020.100.130.100` Create location type — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.020.100.130.200` View location type — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.020.100.130.300` Update location type — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.020.100.130.400` Delete location type — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure inventory location in Dynamics 365 Supply Chain Management (60.10.020.100.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory breakdown > Inventory locations
- Menu item: WMSLocation
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Use the captured Inventory locations setup surface to configure setup data for Define warehouse locations in Dynamics 365 Supply Chain Management.

Test cases:

- `60.10.020.100.310.100` Create inventory location — Validate create inventory location using the profiled setup surface.
- `60.10.020.100.310.200` Record info — Validate record info using the profiled setup surface.
- `60.10.020.100.310.300` Read mode — Validate read mode using the profiled setup surface.
- `60.10.020.100.310.400` Revert — Validate revert using the profiled setup surface.
- `60.10.020.100.310.500` 0 — Validate 0 using the profiled setup surface.

### Define warehouse locations in Dynamics 365 Business Central (60.10.020.101)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Define warehouses with required characteristics and functionality

### Define warehouse sites in Dynamics 365 Supply Chain Management (60.10.020.200)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory breakdown > Sites
- Menu item: InventSite
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/master-plan-multisite-functionality

In Dynamics 365 Finance and Supply Chain Management (F&SC), if your organization operates multiple physical warehouses or distribution centers, setting up warehouse sites is necessary to manage and track inventory at each location.

#### Define warehouse sites in Dynamics 365 Supply Chain Management (60.10.020.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory breakdown > Sites
- Menu item: InventSite
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/master-plan-multisite-functionality

Create the warehouse site records that define the warehouse layout. Questions to ask include how the warehouse is physically organized and how sites map to storage and picking. Listen for indicators such as zone-based directives, mixed storage rules, and capacity constraints.

Test cases:

- `60.10.020.200.100.100` Create a warehouse site — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.020.200.100.200` View a warehouse site — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Define warehouse sites in Dynamics 365 Business Central (60.10.020.201)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Define sites to suit purpose and ensure proper storage/functionality

### Define warehouses in Dynamics 365 Supply Chain Management (60.10.020.300)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Warehouse > Warehouses
- Menu item: InventLocations
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-for-warehouses-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quarantine-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-new-warehouse-layout; https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/in-transit-processing; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/master-plan-multisite-functionality; https://learn.microsoft.com/dynamics365/supply-chain/production-control/deferred-posting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/inbound-putaway-by-container-type; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/manage-warehouse-workers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/spatial-location-overview; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/spatial-locations-setup; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/configure-locations-wms-enabled-warehouse; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/transfer-orders-warehouse; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration

In Dynamics 365, warehouses are physical locations or virtual representations where inventory is stored and managed. They can be defined as any company location that holds inventory, including physical warehouses, distribution centers, or even trucks or loading docks in the case of field service. Warehouses are configured within Dynamics 365 Supply Chain Management and are used to track inventory, manage workflows, and optimize operations.

#### Configure change storage dimension group for items in Dynamics 365 Supply Chain Management (60.10.020.300.050)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Enable warehouse management processes > Change storage dimension group for items
- Menu item: &mi=Display:InventTableStorageDimensionGroupChange
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/upgrade-migration-warehouse-management-processes

Configure and maintain Warehouse management > Setup > Enable warehouse management processes > Change storage dimension group for items for the parent scenario.

Test cases:

- `60.10.020.300.050.100` Create storage dimension group change request — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.020.300.050.200` View storage dimension group change request — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.020.300.050.300` Update storage dimension group change request — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.020.300.050.400` Delete storage dimension group change request — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.020.300.050.500` Validate storage dimension group changes — Test type: Validate. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.020.300.050.600` Process validated storage-dimension migration requests — Process validated storage-dimension migration requests. Require explicit company, exact existing identity, complete reviewed inputs and fresh before-images; no defaults, unrelated changes or replay after uncertain effects.

#### Configure enable warehouse setup in Dynamics 365 Supply Chain Management (60.10.020.300.060)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Enable warehouse management processes > Enable warehouse setup
- Menu item: &mi=Display:InventLocationWHSProcessEnablement
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/upgrade-migration-warehouse-management-processes

Configure and maintain Warehouse management > Setup > Enable warehouse management processes > Enable warehouse setup for the parent scenario.

Test cases:

- `60.10.020.300.060.100` Create warehouse enablement setup — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.020.300.060.200` View warehouse enablement setup — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.020.300.060.300` Update warehouse enablement setup — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.020.300.060.400` Delete warehouse enablement setup — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.020.300.060.500` Validate the complete warehouse enablement mapping scope — Validate the complete warehouse enablement mapping scope. Require explicit company, exact existing identity, complete reviewed inputs and fresh before-images; no defaults, unrelated changes or replay after uncertain effects.

#### Configure warehouse groups in Dynamics 365 Supply Chain Management (60.10.020.300.070)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Warehouse > Warehouse groups
- Menu item: &mi=Display:WhsWarehouseGroup
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-groups

Configure and maintain Warehouse management > Setup > Warehouse > Warehouse groups for the parent scenario.

Test cases:

- `60.10.020.300.070.100` Create warehouse group — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.020.300.070.200` View warehouse group — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.020.300.070.300` Update warehouse group — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.020.300.070.400` Delete warehouse group — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.020.300.070.500` Add warehouse to warehouse group — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.020.300.070.600` Remove warehouse from warehouse group — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.020.300.070.700` Attempt to add a warehouse group assignment without a warehouse — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.

#### Create and warehouse-enable a warehouse in Dynamics 365 Supply Chain Management (60.10.020.300.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Warehouse > Warehouses
- Menu item: InventLocations
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-for-warehouses-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quarantine-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-new-warehouse-layout; https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/in-transit-processing; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/master-plan-multisite-functionality; https://learn.microsoft.com/dynamics365/supply-chain/production-control/deferred-posting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/inbound-putaway-by-container-type; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/manage-warehouse-workers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/spatial-location-overview; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/spatial-locations-setup; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/configure-locations-wms-enabled-warehouse; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/transfer-orders-warehouse; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration

On the Warehouses page, create a warehouse for a site and enable it for warehouse management processing. Questions to ask include which site the warehouse belongs to and whether advanced warehouse management is required. Listen for indicators such as multiple physical buildings, quarantine and transit warehouses, and default receipt/issue locations.

Test cases:

- `60.10.020.300.100.100` Create a warehouse — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.020.300.100.200` View a warehouse — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure inventory location in Dynamics 365 Finance (60.10.020.300.810)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory breakdown > Inventory locations
- Menu item: WMSLocation
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Use the captured Inventory locations surface to create and configure inventory location in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `60.10.020.300.810.100` Create inventory location — Prerequisite: open the cached Inventory locations page and perform one profile-supported objective: Create inventory location. Do not infer continuation beyond captured controls.
- `60.10.020.300.810.200` Quantity adjustment — Prerequisite: open the cached Inventory locations page and perform one profile-supported objective: Quantity adjustment. Do not infer continuation beyond captured controls.
- `60.10.020.300.810.300` Copy aisle — Prerequisite: open the cached Inventory locations page and perform one profile-supported objective: Copy aisle. Do not infer continuation beyond captured controls.
- `60.10.020.300.810.400` Copy rack — Prerequisite: open the cached Inventory locations page and perform one profile-supported objective: Copy rack. Do not infer continuation beyond captured controls.
- `60.10.020.300.810.500` Change location type — Prerequisite: open the cached Inventory locations page and perform one profile-supported objective: Change location type. Do not infer continuation beyond captured controls.

### Define warehouses in Dynamics 365 Business Central (60.10.020.301)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Define warehouses with required characteristics and functionality

### Define warehouse zones in Dynamics 365 Supply Chain Management (60.10.020.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Warehouse > Zones
- Menu item: WHSZone
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/additional-location-zones; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/configure-locations-wms-enabled-warehouse; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration

In Dynamics 365 Supply Chain Management, warehouse zones are logical or physical groupings of locations within a warehouse, used for organizing and managing inventory. They help define how warehouse processes, like put-aways, picks, and replenishment, are directed.

#### Configure warehouse zone groups in Dynamics 365 Supply Chain Management (60.10.020.400.020)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Warehouse > Warehouse zone groups
- Menu item: &mi=Display:WHSZoneGroup
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/configure-locations-wms-enabled-warehouse; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration

A warehouse configuration specialist defines warehouse zone groups when a new or revised warehouse layout needs a consistent way to organize its zones. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > Warehouse > Warehouse zone groups to define a zone group ID and a descriptive zone group name. Create the required group before defining a zone, because the zone record includes a Zone group ID assignment. Coordinate the meaning of each group with the people who own the warehouse layout and maintain zone records, rather than assuming that similar names mean the same operational boundary. For example, a layout can distinguish receiving, bulk storage, and picking areas; agree how their zones should be organized without assuming that a group name itself defines work routing. Zones group locations for use as filters in warehouse management processes, including replenishment and work templates. Review those zone assignments and consumers when changing the organization of an existing layout. Defining a zone group alone does not create zones or locations, assign existing locations, or generate warehouse work. Keep identifier and naming decisions consistent with the zones that reference the group, and coordinate shared changes before downstream filters are revised. Questions to ask include how teams decide area boundaries when layouts differ, who approves shared classification changes, and which replenishment or work-template filters need review when zone assignments change. Listen for indicators such as overlapping area names, zones assigned to an unexpected group, or filters that no longer reflect the physical warehouse layout.

Test cases:

- `60.10.020.400.020.100` View warehouse zone groups — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.020.400.020.200` Update a warehouse zone group — ### Update a warehouse zone group  Expected result: Only the approved fields change, the complete original identity remains unchanged, and the same-company reopened values match the supplied changes.  - 1. **Open the configured page.** In `@companyId`, navigate to `Warehouse management > Setup > Warehouse > Warehouse zone groups` using `&mi=Display:WHSZoneGroup`. Confirm `WHSZoneGroup` and the company before changing anything. - 2. **Select the exact record.** Locate the row matching `Zone group ID` = `@zoneGroupID` through `visible field: Zone group ID`. Require exactly one match in `@companyId`; report missing or ambiguous identity without mutation. Capture the displayed key and current values. - 3. **Set Zone group name.** set `visible field: Zone group name` (Zone group name) to `@zoneGroupNameUpdated`; confirm the displayed value matches the supplied input. - 4. **Save once.** Click the observed `SystemDefinedSaveButton` (Save). Retain any validation error; do not substitute another value or retry the mutation automatically. - 5. **Read back independently.** Reopen the same menu in `@companyId` and locate the identical record using `Zone group ID` = `@zoneGroupID`. Compare every supplied assignment: `Zone group name` against `@zoneGroupNameUpdated`. A visible value before Save or a Save invocation alone is not persistence verification.
- `60.10.020.400.020.300` Attempt to update a warehouse zone group without a zone group name — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.

#### Define warehouse zones in Dynamics 365 Supply Chain Management (60.10.020.400.100)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Warehouse > Zones
- Menu item: WHSZone
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/additional-location-zones; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/configure-locations-wms-enabled-warehouse; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration

A warehouse manager defines or reviews zones when a warehouse is set up or its physical organization changes. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > Warehouse > Zones to identify the Zone ID, provide a meaningful Zone name, and select the Zone group ID. Establish the required zone group before creating the zone. Zones organize locations for filtering in warehouse management processes, including replenishment and work templates. For example, receiving, bulk-storage, and picking areas can need distinct classifications so that the layout and the configuration that refers to it remain understandable. Coordinate the zone records, their location assignments, and the filters that consume those assignments with the people responsible for warehouse operations. Review those consumers before changing a shared classification; a familiar zone name alone does not establish a work-routing rule. Maintaining a zone record does not create physical locations, generate warehouse work, or replace location-profile and stocking-limit setup. Create the warehouse zone records that define the warehouse layout. Questions to ask include how the warehouse is physically organized and how zones map to storage and picking. Listen for indicators such as zone-based directives, mixed storage rules, and capacity constraints.

Test cases:

- `60.10.020.400.100.100` Create warehouse zone — Use the captured create action on Zones.
- `60.10.020.400.100.200` View a warehouse zone — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.020.400.100.300` Update warehouse zone — Use the captured update action on Zones.
- `60.10.020.400.100.400` Delete warehouse zone — Use the captured delete action on Zones.

#### Configure external warehouse management systems in Dynamics 365 Supply Chain Management (60.10.020.400.710)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Warehouse management integration > External warehouse management system
- Menu item: WHSEWManagementSystem
- Functional area: Functional areas > Operations > Item management

Configure the captured External warehouse management systems setup surface for the owning scenario. Use only the cached profile controls for `WHSEWManagementSystem` and keep the task within configuration setup; transactional warehouse execution remains outside this system process.

Test cases:

- `60.10.020.400.710.100` Create external warehouse management systems — Prerequisite: open the committed External warehouse management systems surface in USMF and use the captured `New` control. Verify one concrete objective: The captured New and Save controls are used to create a External warehouse management systems record; no uncaptured persistence outcome beyond Save is asserted.
- `60.10.020.400.710.200` Delete external warehouse management systems — Prerequisite: open the committed External warehouse management systems surface in USMF and use the captured `Delete` control. Verify one concrete objective: The captured Delete control is invoked for a selected External warehouse management systems record; no uncaptured confirmation dialog or deletion outcome is asserted.
- `60.10.020.400.710.300` Update external warehouse management systems — Prerequisite: open the committed External warehouse management systems surface in USMF and use the captured `Save` control. Verify one concrete objective: The captured External warehouse management systems fields are changed and the Save control is invoked; no uncaptured downstream outcome is asserted.

#### Configure source systems in Dynamics 365 Supply Chain Management (60.10.020.400.720)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Warehouse management integration > Source systems
- Menu item: WHSSourceSystem
- Functional area: Functional areas > Operations > Item management

Configure the captured Source systems setup surface for the owning scenario. Use only the cached profile controls for `WHSSourceSystem` and keep the task within configuration setup; transactional warehouse execution remains outside this system process.

Test cases:

- `60.10.020.400.720.100` Create source systems — Prerequisite: open the committed Source systems surface in USMF and use the captured `New` control. Verify one concrete objective: The captured New and Save controls are used to create a Source systems record; no uncaptured persistence outcome beyond Save is asserted.
- `60.10.020.400.720.200` Delete source systems — Prerequisite: open the committed Source systems surface in USMF and use the captured `Delete` control. Verify one concrete objective: The captured Delete control is invoked for a selected Source systems record; no uncaptured confirmation dialog or deletion outcome is asserted.
- `60.10.020.400.720.300` Update source systems — Prerequisite: open the committed Source systems surface in USMF and use the captured `Save` control. Verify one concrete objective: The captured Source systems fields are changed and the Save control is invoked; no uncaptured downstream outcome is asserted.

#### Configure wave attributes in Dynamics 365 Supply Chain Management (60.10.020.400.730)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Waves > Wave attributes
- Menu item: WHSWaveAttributes
- Functional area: Functional areas > Operations > Item management

A warehouse configuration specialist maintains wave attributes when the standard wave-template criteria need additional business distinctions. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > Waves > Wave attributes to maintain the attribute values, names, and descriptions that users will recognize when configuring waves. Agree what each attribute represents and use a description that distinguishes it from similar values. Wave attributes can be selected in the Default values section of a wave template as additional criteria. For example, a template can use an attribute associated with a particular customer where that distinction is relevant to the warehouse operation. Coordinate changes with the people maintaining the affected templates so the intended grouping remains understandable. Creating an attribute is separate from selecting it on a template and from processing the resulting wave. Questions to ask include what business distinctions are missing from the existing template criteria, who maintains those distinctions, and how changes should be coordinated with outbound operations. Listen for indicators such as customer-specific handling, overlapping attribute meanings, or template criteria that operations staff cannot explain.

Test cases:

- `60.10.020.400.730.010` Inspect visible Wave attributes columns in Dynamics 365 Supply Chain Management — Prerequisite: the Wave attributes page must display at least one record the tester is authorized to inspect. Supply this visible-record context before testing; stop if the list is empty or access is not authorized. This procedure does not select, filter, or open a specific record. Review only the displayed Attribute value, Attribute name, Description columns without changing values or asserting a specific record identity.
- `60.10.020.400.730.100` Create wave attributes — Prerequisite: open the committed Wave attributes surface in USMF and use the captured `New` control. Verify one concrete objective: The captured New and Save controls are used to create a Wave attributes record; no uncaptured persistence outcome beyond Save is asserted.
- `60.10.020.400.730.200` Delete wave attributes — Prerequisite: open the committed Wave attributes surface in USMF and use the captured `Delete` control. Verify one concrete objective: The captured Delete control is invoked for a selected Wave attributes record; no uncaptured confirmation dialog or deletion outcome is asserted.
- `60.10.020.400.730.300` Update wave attributes — Prerequisite: open the committed Wave attributes surface in USMF and use the captured `Save` control. Verify one concrete objective: The captured Wave attributes fields are changed and the Save control is invoked; no uncaptured downstream outcome is asserted.

### Define warehouse zones in Dynamics 365 Business Central (60.10.020.401)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Set zones for efficient storage and easy put-aways/picking

### Define fleet storage locations in Dynamics 365 Supply Chain Management (60.10.020.700)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > On-hand inventory

## Define warehouse handling and shipping policies (60.10.030.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.4.3 Operate warehousing
- Functional area: Business process catalog > Inventory to deliver

Documenting warehouse policies in Dynamics 365 finance and operations apps means formalizing rules and procedures for inventory handling, quality checks, safety, compliance, and operational standards. These policies are reflected in system configurations, user roles, approval workflows, and audit trails to ensure consistent and compliant warehouse operations.

### Configure warehouse management integrations in Dynamics 365 Supply Chain Management (60.10.030.010)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Functional areas > Operations > Service operations > Service delivery

Configure external warehouse service definitions and instances together with the consignee reference data used to exchange and route warehouse management information with integrated systems.

#### Configure external service definitions in Dynamics 365 Supply Chain Management (60.10.030.010.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > External Services > External service definitions
- Menu item: &mi=Display:WhsExternalServiceDefinitions
- Functional area: Functional areas > Operations > Service operations > Service delivery

Configure and maintain Warehouse management > Setup > External Services > External service definitions for the parent scenario.

Test cases:

- `60.10.030.010.010.100` Create an external service definition — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.030.010.010.200` View an external service definition — ## Scoped inputs  Business identity strings are required and nonempty. Every other value assigned by an operation must be explicitly supplied in that operation's reviewed payload; descriptions are explicit strings (including an explicitly permitted empty value), references must already exist, and enum choices must be accepted by the exact target control. Read-only expected values are optional comparisons except the required record-selection key.  For the retained child requirement: required strings `@externalServiceOperation` and `@relativeURL` (a reviewed relative endpoint path, not a credential) and explicit child `@description`. Do not send a request or assume a service provider.  Exact field bindings for the operations above:  | Variable | Observed control or scoped visible label | Field | |---|---|---| | `@externalServiceDefinition` | `WHSExternalServiceDefinition_ExternalServiceDefinitionId1` | External service definition | | `@externalServiceDefinitionDescription` | `WHSExternalServiceDefinition_Description1` | Definition description |  `@externalServiceDefinition` is a nonempty string; Create's optional `@externalServiceDefinitionDescription` is an explicit string. Child comparisons require the exact `@externalServiceOperation` identifier within this definition; `@relativeURL` and child `@description` compare with that child only.  ### View External service definitions  Expected result: The exact requested record and displayed values are returned for explicit comparison, or a missing/ambiguous/mismatching result is reported without mutation.  - 1. Open Display menu item `WhsExternalServiceDefinitions` from `Warehouse management > Setup > External Services > External service definitions`. Confirm the explicitly supplied legal entity `@dataAreaId`; the capture company is not a default. - 2. Locate exactly `WHSExternalServiceDefinition_ExternalServiceDefinitionId1` (External service definition) equal to `@externalServiceDefinition`. Stop on no match, duplicate match or unauthorized access; never choose a nearby row. - 3. Read `WHSExternalServiceDefinition_ExternalServiceDefinitionId1` (External service definition) against `@externalServiceDefinition`, `WHSExternalServiceDefinition_Description1` (Definition description) against `@externalServiceDefinitionDescription` without editing the selected record. - 4. Expand External service operations. When a child comparison is requested, select exactly `WhsExternalServiceOperation_ExternalServiceOperationId` equal to `@externalServiceOperation` within this selected definition; report missing or duplicate matches rather than taking the first operation. Read `WhsExternalServiceOperation_ExternalServiceOperationId`, `WhsExternalServiceOperation_Description` and `WhsExternalServiceOperation_RelativeURL` under this exact definition. - 5. Return the exact record scope, displayed values and comparison with every explicitly supplied expected value. A visible column or an empty list is not proof of the requested record.
- `60.10.030.010.010.300` Delete an external service definition — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.030.010.010.400` Create external service operations for an existing definition — Create external service operations for an existing definition. Require explicit company, exact existing identity, complete reviewed inputs and fresh before-images; no defaults, unrelated changes or replay after uncertain effects.

#### Configure external service instances in Dynamics 365 Supply Chain Management (60.10.030.010.020)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > External Services > External service instances
- Menu item: &mi=Display:WhsExternalServiceInstances
- Functional area: Functional areas > Operations > Service operations > Service delivery

Configure and maintain Warehouse management > Setup > External Services > External service instances for the parent scenario.

Test cases:

- `60.10.030.010.020.100` Create an external service instance — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.030.010.020.200` View an external service instance — ## Scoped inputs  Business identity strings are required and nonempty. Every other value assigned by an operation must be explicitly supplied in that operation's reviewed payload; descriptions are explicit strings (including an explicitly permitted empty value), references must already exist, and enum choices must be accepted by the exact target control. Read-only expected values are optional comparisons except the required record-selection key.  `@baseURL` is an explicit HTTPS URL for comparison; authentication material is never embedded in Skill source or provenance. `@externalServiceDefinition` is an existing definition identifier, not a default provider.  Exact field bindings for the operations above:  | Variable | Observed control or scoped visible label | Field | |---|---|---| | `@externalServiceInstance` | `WhsExternalServiceInstance_ExternalServiceInstanceId` | External service instance | | `@description` | `WhsExternalServiceInstance_Description` | Description | | `@externalServiceDefinition` | `Identification_ExternalServiceDefinition1` | External service definition | | `@baseURL` | `Request_BaseURL` | Base URL |  For Create, `@externalServiceInstance` and `@externalServiceDefinition` are required nonempty identifiers. `@externalServiceBaseUrl` is the canonical explicit HTTPS URL, equal to retained `@baseURL` when both are supplied. Optional `@externalServiceInstanceDescription` is a string, equal to retained `@description` when both are supplied. A URL carries no embedded credentials.  ### View External service instances  Expected result: The exact requested record and displayed values are returned for explicit comparison, or a missing/ambiguous/mismatching result is reported without mutation.  - 1. Open Display menu item `WhsExternalServiceInstances` from `Warehouse management > Setup > External Services > External service instances`. Confirm the explicitly supplied legal entity `@dataAreaId`; the capture company is not a default. - 2. Locate exactly `WhsExternalServiceInstance_ExternalServiceInstanceId` (External service instance) equal to `@externalServiceInstance`. Stop on no match, duplicate match or unauthorized access; never choose a nearby row. - 3. Expand General and read the selected instance's definition and Base URL without following or editing either link. - 4. Read `WhsExternalServiceInstance_ExternalServiceInstanceId` (External service instance) against `@externalServiceInstance`, `WhsExternalServiceInstance_Description` (Description) against `@description`, `Identification_ExternalServiceDefinition1` (External service definition) against `@externalServiceDefinition`, `Request_BaseURL` (Base URL) against `@baseURL` without editing the selected record. - 5. Return the exact record scope, displayed values and comparison with every explicitly supplied expected value. A visible column or an empty list is not proof of the requested record.
- `60.10.030.010.020.300` Delete an external service instance — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.030.010.020.400` Update the endpoint and authentication binding of an existing service instance — Update the endpoint and authentication binding of an existing service instance. Require explicit company, exact existing identity, complete reviewed inputs and fresh before-images; no defaults, unrelated changes or replay after uncertain effects.

#### Configure consignee groups in Dynamics 365 Supply Chain Management (60.10.030.010.030)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Warehouse management integration > Consignee groups
- Menu item: &mi=Display:WHSConsigneeGroup
- Functional area: Functional areas > Operations > Service operations > Service delivery

Configure and maintain Warehouse management > Setup > Warehouse management integration > Consignee groups for the parent scenario.

#### Configure consignees in Dynamics 365 Supply Chain Management (60.10.030.010.040)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Warehouse management integration > Consignees
- Menu item: &mi=Display:WHSConsignee
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-exchange-data

Configure and maintain Warehouse management > Setup > Warehouse management integration > Consignees for the parent scenario.

#### Configure Inbound configuration wizard in Dynamics 365 Supply Chain Management (60.10.030.010.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Wizards > Inbound configuration wizard
- Menu item: &mi=Display:WHSInboundConfigurationWizard
- Functional area: Functional areas > Operations > Service operations > Service delivery

Configure the captured Warehouse management setup surface using only profile-confirmed actions and controls.

Test cases:

- `60.10.030.010.100.100` Start inbound configuration wizard — ### Start inbound configuration wizard  Expected result: One explicitly requested Next transition has its actual page/error retained in the same company; completion or generated setup is not asserted.  - 1. In the explicitly approved `@companyId`, navigate to the existing `Warehouse management > Setup > Wizards` menu and open Display menu `WHSInboundConfigurationWizard`. Confirm actual form `WHSInboundConfigurationWizard` and company; the historical USMF capture is not a default. - 2. Review the observed `Welcome` page and retain the company and initial page state. Do not enter warehouse policies, choose a sample warehouse or initialize shared base data implicitly. - 3. Choose the observed `Next` control once only when advancement is explicitly requested. Retain the actual resulting wizard page or validation error; do not infer completion from a tab caption. - 4. End this bounded advancement request at its returned surface. Do not advance again, select policy defaults, invoke a completion action or replay an uncertain effect. Generated warehouse records or initialized base data require their own exact approved procedure and independent persisted comparison.

#### Material handling equipment interface > Setup > Material handling equipment interface parameters (60.10.030.010.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Functional area: Functional areas > Operations > Service operations > Service delivery

Exact source-grounded definition owner; child cases distinguish typed Read from input preparation and do not infer a UI route.

Test cases:

- `60.10.030.010.110.100` Typed Read: Review one exact typed definition — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. Use the exact identity, fields and negative boundaries below; a source capture is not a certification of a future runtime result.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-material-handling-equipment-interface-parameters version: 2.0-typed-source description: Use for exact MaterialHandlingParameters definition-source review and explicitly supplied typed input preparation, retaining separate UI and runtime authority. metadata: kind: deliverable-skill schemaVersion: 2.0-typed-source microsoftId: d6689987c58816v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Supply Chain Management aliases: - d6689987c58816v0 ---  # Material handling equipment interface > Setup > Material handling equipment interface parameters  ## Description  Material handling equipment interface parameters define the general behavior used when an external material-handling system exchanges warehouse work events with Supply Chain Management. The setup controls how inbound work is executed, whether duplicate inbound message identifiers are rejected, whether users can create test messages manually, and how queue and work-line-pair identifiers are numbered.  Enable the Material handling equipment interface configuration key before configuring these settings. Map each integration user to the warehouse worker whose default warehouse and permissions should be used, and assign the system-wide number sequences for inbound queue, outbound queue, and work-line-pair records. Decide how duplicate-message protection and manual message creation fit the integration support model.  The parameters are consumed when external equipment confirms picks and puts, reports short picks, overrides locations, or submits license-plate receipts through the inbound queue. Validate them by sending a uniquely identified test event, confirming the expected warehouse worker processes it, and checking that the queue records the result. Re-test after changing worker mappings, number sequences, or message controls because those changes can interrupt warehouse automation or allow duplicate processing.  ## Execution contract  Menu path: `Material handling equipment interface > Setup > Material handling equipment interface parameters` Menu item: `&mi=Display:WMHEParameters`  ## Typed entity source alternative  Exact discovered entity set `MaterialHandlingParameters` / AOT `WMHEParametersEntity`. Accepted catalog menu `&mi=Display:WMHEParameters` is preserved as context, not a proved entity-to-UI alias or verified accessible route. Existing supported Create/Update/Delete, manuals, selectors, variables and readiness gates are not replaced. This source alternative does not enable an API route or substitute it for existing UI transport. Separate authority/transport review precedes any record access; public write contracts and native permissions are independent of metadata flags. No new BPC owner, process rows or graph edge is assigned.  Preserve requested product, configuration, localization and feature gates:  - Products MS BPC: `Supply Chain Management` - Configuration keys MS BPC: `WMSMaterialHandling`  This root is company-specific. Require explicit `@companyId` matching key `dataAreaId` (String maximum4), plus every other key below. For a future reviewed single-company SQL route bind the same companyId and do not project dataAreaId; no cross-company query is authorized. An absent company or key is not CCUS, an empty string, zero or first-row selection.  ### Typed key and requested-field contract  Input names below are SOURCE bindings, not discovered UI control IDs. Preserve omission versus intentionally blank/null/false/zero. Missing required/editable flags remain unknown, not false; IsReadOnly=true with IsEditableOnCreate=true preserves a create-only identity, not an update setter or a public-write grant. MaxLength0 is not a known business limit. A missing enum map is an unresolved domain, not NoYes.  | Exact field/input | Returned type and constraints | Identity | |---|---|---| | `dataAreaId` / `@dataAreaId` | Type="String"; MaxLength=4 | complete primary key |  ### Review one exact typed definition  Operation key: `source:d6689987c58816v0:typed-read`  Expected result: A separately authorized source-review plan resolves the full typed identity and compares only the caller-requested configuration projection, reporting missing/ambiguous/inaccessible outcomes without broadening. This operation is not an enabled API dispatcher or proof of values/persistence.  - 1. Obtain explicit approved definition intent, scope and every complete primary-key input: `dataAreaId`. Check the exact input types, lengths and returned enum domains; do not synthesize missing keys or choose first enum values. - 2. Reconcile the separately reviewed query transport with exact discovered entity set `MaterialHandlingParameters` and its current field contract. Retain the accepted menu independently; do not invent UI control IDs or use this as a route around a restricted form. - 3. Prepare a bounded equality predicate over ALL key inputs and project ONLY `EnableManualInboundMessageCreation`, `EnableMessageId`, `UserId` with explicit table/column aliases. For an authorized future data_find_entities_sql call, encode caller literals with the actual tool contract rather than unescaped concatenation. No SELECT *, broadening after a miss, secret/opaque-content projection or implicit cross-company access. - 4. Respect global versus company-specific identity above. Only after separate record-read authority, resolve the exact full identity and allowed requested fields; report zero, multiple, inaccessible or mismatching results explicitly, never select the first row or create a missing parameter singleton. - 5. Compare each explicitly requested value without coercing types, substituting names for internal references, assuming omitted flags, or treating labels as keys. Keep source field limits separate from valid business reference/domain rules. - 6. Return the exact identity, bounded requested comparisons and unresolved reference/domain/transport constraints. A definition comparison does not imply activation, synchronization, account provisioning, policy application, operational validity or write permission.  ### Subject-specific source procedure  - 1. Require explicit requested dataAreaId String<=4 and set the future query companyId to that same company; currentCompanyCCUS is not policy. The sole metadata key is dataAreaId, not a user/warehouse ID. - 2. Read EnableManualInboundMessageCreation and EnableMessageId independently as NoYes0/1; these are configuration fields, not commands to create messages or run inbound processing. - 3. UserId is String<=10 with an actual WHSWorkUser ZeroMore relationship UserId->UserId. Do not substitute AAD/SystemUsers, HR workers or claim an ExactlyOne lookup. - 4. A future update requires the same-company singleton before-image and only explicitly requested flags/UserId after real warehouse-work-user validation. Do not automatically create a missing parameter singleton, initialize it or run a queue.  ### Prepare explicit typed inputs without dispatch  Operation key: `source:d6689987c58816v0:prepare-typed-inputs`  Expected result: An omission-aware typed key/input worksheet ready for separate route/reference/owner review, with existing supported Create retained and no callable CUD shell, transport activation or record mutation.  - 1. Prepare only the complete typed key and requested comparison/input map above, preserving all create-only identity evidence. - 2. Separate any company singleton, allocated internal ID, packed query or XML/reference content from ordinary assignments; do not synthesize creation or initialization semantics. - 3. Resolve the named essential dependencies below before proposing a mutation route. This input worksheet does not remove any separately grounded existing Create, nor advertise a new generic Create/Update/Delete action.  ## Typed source continuation constraints  Singleton creation/initialization and actual work-user resolution/public update contract remain unverified.  Use the fresh exact identity/key/company/projection contract and field validation in case 60.10.030.010.110.110 before constructing a typed Read. The pinned futureQueryShape is illustrative, not runnable parameter syntax; do not execute it unchanged or infer absent metadata flags.
- `60.10.030.010.110.110` Prepare: Prepare explicit typed inputs without dispatch — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-material-handling-equipment-interface-parameters version: 2.0-typed-source description: Use for exact MaterialHandlingParameters definition-source review and explicitly supplied typed input preparation, retaining separate UI and runtime authority. metadata: kind: deliverable-skill schemaVersion: 2.0-typed-source microsoftId: d6689987c58816v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Supply Chain Management aliases: - d6689987c58816v0 ---  # Material handling equipment interface > Setup > Material handling equipment interface parameters  ## Description  Material handling equipment interface parameters define the general behavior used when an external material-handling system exchanges warehouse work events with Supply Chain Management. The setup controls how inbound work is executed, whether duplicate inbound message identifiers are rejected, whether users can create test messages manually, and how queue and work-line-pair identifiers are numbered.  Enable the Material handling equipment interface configuration key before configuring these settings. Map each integration user to the warehouse worker whose default warehouse and permissions should be used, and assign the system-wide number sequences for inbound queue, outbound queue, and work-line-pair records. Decide how duplicate-message protection and manual message creation fit the integration support model.  The parameters are consumed when external equipment confirms picks and puts, reports short picks, overrides locations, or submits license-plate receipts through the inbound queue. Validate them by sending a uniquely identified test event, confirming the expected warehouse worker processes it, and checking that the queue records the result. Re-test after changing worker mappings, number sequences, or message controls because those changes can interrupt warehouse automation or allow duplicate processing.  ## Execution contract  Menu path: `Material handling equipment interface > Setup > Material handling equipment interface parameters` Menu item: `&mi=Display:WMHEParameters`  ## Typed entity source alternative  Exact discovered entity set `MaterialHandlingParameters` / AOT `WMHEParametersEntity`. Accepted catalog menu `&mi=Display:WMHEParameters` is preserved as context, not a proved entity-to-UI alias or verified accessible route. Existing supported Create/Update/Delete, manuals, selectors, variables and readiness gates are not replaced. This source alternative does not enable an API route or substitute it for existing UI transport. Separate authority/transport review precedes any record access; public write contracts and native permissions are independent of metadata flags. No new BPC owner, process rows or graph edge is assigned.  Preserve requested product, configuration, localization and feature gates:  - Products MS BPC: `Supply Chain Management` - Configuration keys MS BPC: `WMSMaterialHandling`  This root is company-specific. Require explicit `@companyId` matching key `dataAreaId` (String maximum4), plus every other key below. For a future reviewed single-company SQL route bind the same companyId and do not project dataAreaId; no cross-company query is authorized. An absent company or key is not CCUS, an empty string, zero or first-row selection.  ### Typed key and requested-field contract  Input names below are SOURCE bindings, not discovered UI control IDs. Preserve omission versus intentionally blank/null/false/zero. Missing required/editable flags remain unknown, not false; IsReadOnly=true with IsEditableOnCreate=true preserves a create-only identity, not an update setter or a public-write grant. MaxLength0 is not a known business limit. A missing enum map is an unresolved domain, not NoYes.  | Exact field/input | Returned type and constraints | Identity | |---|---|---| | `dataAreaId` / `@dataAreaId` | Type="String"; MaxLength=4 | complete primary key |  ### Review one exact typed definition  Operation key: `source:d6689987c58816v0:typed-read`  Expected result: A separately authorized source-review plan resolves the full typed identity and compares only the caller-requested configuration projection, reporting missing/ambiguous/inaccessible outcomes without broadening. This operation is not an enabled API dispatcher or proof of values/persistence.  - 1. Obtain explicit approved definition intent, scope and every complete primary-key input: `dataAreaId`. Check the exact input types, lengths and returned enum domains; do not synthesize missing keys or choose first enum values. - 2. Reconcile the separately reviewed query transport with exact discovered entity set `MaterialHandlingParameters` and its current field contract. Retain the accepted menu independently; do not invent UI control IDs or use this as a route around a restricted form. - 3. Prepare a bounded equality predicate over ALL key inputs and project ONLY `EnableManualInboundMessageCreation`, `EnableMessageId`, `UserId` with explicit table/column aliases. For an authorized future data_find_entities_sql call, encode caller literals with the actual tool contract rather than unescaped concatenation. No SELECT *, broadening after a miss, secret/opaque-content projection or implicit cross-company access. - 4. Respect global versus company-specific identity above. Only after separate record-read authority, resolve the exact full identity and allowed requested fields; report zero, multiple, inaccessible or mismatching results explicitly, never select the first row or create a missing parameter singleton. - 5. Compare each explicitly requested value without coercing types, substituting names for internal references, assuming omitted flags, or treating labels as keys. Keep source field limits separate from valid business reference/domain rules. - 6. Return the exact identity, bounded requested comparisons and unresolved reference/domain/transport constraints. A definition comparison does not imply activation, synchronization, account provisioning, policy application, operational validity or write permission.  ### Subject-specific source procedure  - 1. Require explicit requested dataAreaId String<=4 and set the future query companyId to that same company; currentCompanyCCUS is not policy. The sole metadata key is dataAreaId, not a user/warehouse ID. - 2. Read EnableManualInboundMessageCreation and EnableMessageId independently as NoYes0/1; these are configuration fields, not commands to create messages or run inbound processing. - 3. UserId is String<=10 with an actual WHSWorkUser ZeroMore relationship UserId->UserId. Do not substitute AAD/SystemUsers, HR workers or claim an ExactlyOne lookup. - 4. A future update requires the same-company singleton before-image and only explicitly requested flags/UserId after real warehouse-work-user validation. Do not automatically create a missing parameter singleton, initialize it or run a queue.  ### Prepare explicit typed inputs without dispatch  Operation key: `source:d6689987c58816v0:prepare-typed-inputs`  Expected result: An omission-aware typed key/input worksheet ready for separate route/reference/owner review, with existing supported Create retained and no callable CUD shell, transport activation or record mutation.  - 1. Prepare only the complete typed key and requested comparison/input map above, preserving all create-only identity evidence. - 2. Separate any company singleton, allocated internal ID, packed query or XML/reference content from ordinary assignments; do not synthesize creation or initialization semantics. - 3. Resolve the named essential dependencies below before proposing a mutation route. This input worksheet does not remove any separately grounded existing Create, nor advertise a new generic Create/Update/Delete action.  ## Typed source continuation constraints  Singleton creation/initialization and actual work-user resolution/public update contract remain unverified.  Fresh exact metadata and typed Read shape (supersedes only older field observations, never grants execution authority): { "scope": { "entitySetName": "MaterialHandlingParameters", "entityName": "MaterialHandlingParameters", "aotName": "WMHEParametersEntity", "rootTableIsGlobal": false, "rootTableIdIsNotBusinessIdentity": 5625, "observedCompany": "CCUS", "requiredFields": [], "missingEnumDomains": [], "interpretation": "Absent flags are unknown, not false. MaxLength 0/2147483647 are literal observed metadata, not approved payload sizes. No returned domain is invented. RootTableId is never a reference resolver. Public inherited write acceptance was not fetched." }, "readCandidate": { "kind": "read-candidate", "enabled": false, "executed": false, "actualExplicitKeyFields": [ "dataAreaId" ], "keyTypes": { "dataAreaId": { "Type": "String", "Label": "Company", "MaxLength": 4 } }, "exactIdentityBindings": { "companyIdParameterFromInput": "dataAreaId", "nonCompanyPredicates": [], "everyKeyComponentRequiredForIdentity": true }, "projection": [ "dataAreaId", "EnableManualInboundMessageCreation", "UserId", "EnableMessageId" ], "excludedSecretFields": [], "futureQueryTool": "CXGFOMCP-data_find_entities_sql", "queryInvoked": false, "futureQueryShape": "SELECT TOP 2 e.EnableManualInboundMessageCreation AS [EnableManualInboundMessageCreation], e.UserId AS [UserId], e.EnableMessageId AS [EnableMessageId] FROM MaterialHandlingParameters e WHERE (companyId scopes singleton; no additional non-company key)", "futureQueryShapeIsExecutable": false, "placeholderPolicy": "Illustrative typed input markers only, not a parameter API or runnable SQL. Construct literal syntax only after separate authorization and current contract validation. Company-specific dataAreaId is bound through companyId; do not silently omit other keys. For Cross-company only, SELECT dataAreaId and filter its exact value. String/date/guid/enum literals require transport-specific validation.", "companyContext": "Explicit approved companyId must match dataAreaId key; CCUS is observed, never a default.", "resultHandling": "No match, denied access, multiple matches or incomplete identity remain explicit; never pick a first row or broaden the scope.", "gates": "Separate read authority, native access and verified source binding required. No business records were read for this research." }, "mutationResearch": { "candidateOnly": true, "enabled": false, "essentialMissingInputs": [ "Explicit dataAreaId singleton identity and separately approved UserId/EnableMessageId/EnableManualInboundMessageCreation values.", "Independently verified WHSWorkUser reference if requested; settings before-image and dependency scope.", "Native integration-owner authority and public-write contract; no message creation, dispatch, or integration test execution." ], "independentlyVerifiedPublicWriteContract": false, "mandatoryFieldsFromFreshMetadata": [], "fullKeyFieldsRequiredEvenWithoutIsRequiredFlag": [ "dataAreaId" ], "note": "Metadata-backed source/input drafting is not approval, dispatch, persistence evidence, readiness, native authority or a supported CRUD implementation." } }

#### Material handling equipment interface > Setup > Subscriptions (60.10.030.010.120)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Functional area: Functional areas > Operations > Service operations > Service delivery

Exact source-grounded definition owner; child cases distinguish typed Read from input preparation and do not infer a UI route.

Test cases:

- `60.10.030.010.120.100` Typed Read: Review one exact typed definition — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. Use the exact identity, fields and negative boundaries below; a source capture is not a certification of a future runtime result.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-subscriptions version: 2.0-typed-source description: Use for exact MaterialHandlingSubscriptions definition-source review and explicitly supplied typed input preparation, retaining separate UI and runtime authority. metadata: kind: deliverable-skill schemaVersion: 2.0-typed-source microsoftId: d6689987c58817v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Supply Chain Management aliases: - d6689987c58817v0 ---  # Material handling equipment interface > Setup > Subscriptions  ## Description  Material handling equipment interface subscriptions define which warehouse work events an external material-handling system receives and how each event is shaped. A subscription separates event streams by identifier, warehouse, and outbound transaction type so multiple equipment systems or automation areas can consume only the work events intended for them.  Before configuration, enable and parameterize the material handling equipment interface and establish the warehouses and work processes that will generate events. For each subscription, choose a unique identifier, event type, warehouse filter, optional work-header or work-line query, and the fields mapped into the outbound data slots. Use a payload generator only when a supported extension supplies additional content.  Subscriptions are evaluated when warehouse work is created, started, completed, cancelled, picked, or put, depending on the selected transaction type. Generated records are written to the outbound queue and retrieved by the external system using the subscription identifier. Validate each subscription with representative warehouse work and confirm that only the intended events, mapped fields, and payload appear. Govern mapping or filter changes carefully because they can alter equipment instructions or cause expected events to disappear.  ## Execution contract  Menu path: `Material handling equipment interface > Setup > Subscriptions` Menu item: `&mi=Display:WMHESubscription`  ## Typed entity source alternative  Exact discovered entity set `MaterialHandlingSubscriptions` / AOT `WMHESubscriptionEntity`. Accepted catalog menu `&mi=Display:WMHESubscription` is preserved as context, not a proved entity-to-UI alias or verified accessible route. Existing supported Create/Update/Delete, manuals, selectors, variables and readiness gates are not replaced. This source alternative does not enable an API route or substitute it for existing UI transport. Separate authority/transport review precedes any record access; public write contracts and native permissions are independent of metadata flags. No new BPC owner, process rows or graph edge is assigned.  Preserve requested product, configuration, localization and feature gates:  - Products MS BPC: `Supply Chain Management` - Configuration keys MS BPC: `WMSMaterialHandling`  This root is company-specific. Require explicit `@companyId` matching key `dataAreaId` (String maximum4), plus every other key below. For a future reviewed single-company SQL route bind the same companyId and do not project dataAreaId; no cross-company query is authorized. An absent company or key is not CCUS, an empty string, zero or first-row selection.  ### Typed key and requested-field contract  Input names below are SOURCE bindings, not discovered UI control IDs. Preserve omission versus intentionally blank/null/false/zero. Missing required/editable flags remain unknown, not false; IsReadOnly=true with IsEditableOnCreate=true preserves a create-only identity, not an update setter or a public-write grant. MaxLength0 is not a known business limit. A missing enum map is an unresolved domain, not NoYes.  | Exact field/input | Returned type and constraints | Identity | |---|---|---| | `dataAreaId` / `@dataAreaId` | Type="String"; MaxLength=4 | complete primary key | | `Subscription` / `@Subscription` | Type="Long"; IsRequired=true; IsReadOnly=true; IsEditableOnCreate=true | complete primary key |  ### Review one exact typed definition  Operation key: `source:d6689987c58817v0:typed-read`  Expected result: A separately authorized source-review plan resolves the full typed identity and compares only the caller-requested configuration projection, reporting missing/ambiguous/inaccessible outcomes without broadening. This operation is not an enabled API dispatcher or proof of values/persistence.  - 1. Obtain explicit approved definition intent, scope and every complete primary-key input: `dataAreaId`, `Subscription`. Check the exact input types, lengths and returned enum domains; do not synthesize missing keys or choose first enum values. - 2. Reconcile the separately reviewed query transport with exact discovered entity set `MaterialHandlingSubscriptions` and its current field contract. Retain the accepted menu independently; do not invent UI control IDs or use this as a route around a restricted form. - 3. Prepare a bounded equality predicate over ALL key inputs and project ONLY `Subscription`, `WarehouseId`, `SubscriptionId`, `DataFieldId`, `OutboundTransactionType`, `Description`, `PayloadGenerator`, `RefFieldName`, `RefTableName`, `DataFieldName`, `ReferenceTableID`, `RefFieldId`, `RunQuery` with explicit table/column aliases. For an authorized future data_find_entities_sql call, encode caller literals with the actual tool contract rather than unescaped concatenation. No SELECT *, broadening after a miss, secret/opaque-content projection or implicit cross-company access. - 4. Respect global versus company-specific identity above. Only after separate record-read authority, resolve the exact full identity and allowed requested fields; report zero, multiple, inaccessible or mismatching results explicitly, never select the first row or create a missing parameter singleton. - 5. Compare each explicitly requested value without coercing types, substituting names for internal references, assuming omitted flags, or treating labels as keys. Keep source field limits separate from valid business reference/domain rules. - 6. Return the exact identity, bounded requested comparisons and unresolved reference/domain/transport constraints. A definition comparison does not imply activation, synchronization, account provisioning, policy application, operational validity or write permission.  ### Subject-specific source procedure  - 1. Require explicit company dataAreaId<=4 plus exact Subscription Long for a bounded read; the primary key is NOT the display SubscriptionId. - 2. Required Subscription Long, WarehouseId String<=10, SubscriptionId String<=20 and DataFieldId Int are readonly-update/editable-create. This does not prove callers allocate Subscription/internal field IDs; never invent0, reuse an ID or use SubscriptionId alone as an OData key. - 3. Required OutboundTransactionType values are WorkCreation0/WorkInitiation1/PickCompletion2/PutCompletion3/WorkCompletion4/WorkCancel5. A selected enum is not execution of those warehouse events. - 4. Description<=60, PayloadGenerator<=81; RefFieldName/RefTableName/DataFieldName have returned max2147483647, not a verified business-domain limit. Relationships is empty; no warehouse/table/field resolver is proved. - 5. RunQuery is NoYes0/1; Query is Binary. Never select/decode Query, run its query, execute PayloadGenerator, create an inbound message or process subscriptions while reading this contract.  ### Prepare explicit typed inputs without dispatch  Operation key: `source:d6689987c58817v0:prepare-typed-inputs`  Expected result: An omission-aware typed key/input worksheet ready for separate route/reference/owner review, with existing supported Create retained and no callable CUD shell, transport activation or record mutation.  - 1. Prepare only the complete typed key and requested comparison/input map above, preserving all create-only identity evidence. - 2. Separate any company singleton, allocated internal ID, packed query or XML/reference content from ordinary assignments; do not synthesize creation or initialization semantics. - 3. Resolve the named essential dependencies below before proposing a mutation route. This input worksheet does not remove any separately grounded existing Create, nor advertise a new generic Create/Update/Delete action.  ## Typed source continuation constraints  Subscription allocation, real warehouse/table/field mapping, packed-query serialization, payload-generator domain and safe public creation/update contracts are essential unresolved dependencies.  Use the fresh exact identity/key/company/projection contract and field validation in case 60.10.030.010.120.110 before constructing a typed Read. The pinned futureQueryShape is illustrative, not runnable parameter syntax; do not execute it unchanged or infer absent metadata flags.
- `60.10.030.010.120.110` Prepare: Prepare explicit typed inputs without dispatch — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-subscriptions version: 2.0-typed-source description: Use for exact MaterialHandlingSubscriptions definition-source review and explicitly supplied typed input preparation, retaining separate UI and runtime authority. metadata: kind: deliverable-skill schemaVersion: 2.0-typed-source microsoftId: d6689987c58817v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Supply Chain Management aliases: - d6689987c58817v0 ---  # Material handling equipment interface > Setup > Subscriptions  ## Description  Material handling equipment interface subscriptions define which warehouse work events an external material-handling system receives and how each event is shaped. A subscription separates event streams by identifier, warehouse, and outbound transaction type so multiple equipment systems or automation areas can consume only the work events intended for them.  Before configuration, enable and parameterize the material handling equipment interface and establish the warehouses and work processes that will generate events. For each subscription, choose a unique identifier, event type, warehouse filter, optional work-header or work-line query, and the fields mapped into the outbound data slots. Use a payload generator only when a supported extension supplies additional content.  Subscriptions are evaluated when warehouse work is created, started, completed, cancelled, picked, or put, depending on the selected transaction type. Generated records are written to the outbound queue and retrieved by the external system using the subscription identifier. Validate each subscription with representative warehouse work and confirm that only the intended events, mapped fields, and payload appear. Govern mapping or filter changes carefully because they can alter equipment instructions or cause expected events to disappear.  ## Execution contract  Menu path: `Material handling equipment interface > Setup > Subscriptions` Menu item: `&mi=Display:WMHESubscription`  ## Typed entity source alternative  Exact discovered entity set `MaterialHandlingSubscriptions` / AOT `WMHESubscriptionEntity`. Accepted catalog menu `&mi=Display:WMHESubscription` is preserved as context, not a proved entity-to-UI alias or verified accessible route. Existing supported Create/Update/Delete, manuals, selectors, variables and readiness gates are not replaced. This source alternative does not enable an API route or substitute it for existing UI transport. Separate authority/transport review precedes any record access; public write contracts and native permissions are independent of metadata flags. No new BPC owner, process rows or graph edge is assigned.  Preserve requested product, configuration, localization and feature gates:  - Products MS BPC: `Supply Chain Management` - Configuration keys MS BPC: `WMSMaterialHandling`  This root is company-specific. Require explicit `@companyId` matching key `dataAreaId` (String maximum4), plus every other key below. For a future reviewed single-company SQL route bind the same companyId and do not project dataAreaId; no cross-company query is authorized. An absent company or key is not CCUS, an empty string, zero or first-row selection.  ### Typed key and requested-field contract  Input names below are SOURCE bindings, not discovered UI control IDs. Preserve omission versus intentionally blank/null/false/zero. Missing required/editable flags remain unknown, not false; IsReadOnly=true with IsEditableOnCreate=true preserves a create-only identity, not an update setter or a public-write grant. MaxLength0 is not a known business limit. A missing enum map is an unresolved domain, not NoYes.  | Exact field/input | Returned type and constraints | Identity | |---|---|---| | `dataAreaId` / `@dataAreaId` | Type="String"; MaxLength=4 | complete primary key | | `Subscription` / `@Subscription` | Type="Long"; IsRequired=true; IsReadOnly=true; IsEditableOnCreate=true | complete primary key |  ### Review one exact typed definition  Operation key: `source:d6689987c58817v0:typed-read`  Expected result: A separately authorized source-review plan resolves the full typed identity and compares only the caller-requested configuration projection, reporting missing/ambiguous/inaccessible outcomes without broadening. This operation is not an enabled API dispatcher or proof of values/persistence.  - 1. Obtain explicit approved definition intent, scope and every complete primary-key input: `dataAreaId`, `Subscription`. Check the exact input types, lengths and returned enum domains; do not synthesize missing keys or choose first enum values. - 2. Reconcile the separately reviewed query transport with exact discovered entity set `MaterialHandlingSubscriptions` and its current field contract. Retain the accepted menu independently; do not invent UI control IDs or use this as a route around a restricted form. - 3. Prepare a bounded equality predicate over ALL key inputs and project ONLY `Subscription`, `WarehouseId`, `SubscriptionId`, `DataFieldId`, `OutboundTransactionType`, `Description`, `PayloadGenerator`, `RefFieldName`, `RefTableName`, `DataFieldName`, `ReferenceTableID`, `RefFieldId`, `RunQuery` with explicit table/column aliases. For an authorized future data_find_entities_sql call, encode caller literals with the actual tool contract rather than unescaped concatenation. No SELECT *, broadening after a miss, secret/opaque-content projection or implicit cross-company access. - 4. Respect global versus company-specific identity above. Only after separate record-read authority, resolve the exact full identity and allowed requested fields; report zero, multiple, inaccessible or mismatching results explicitly, never select the first row or create a missing parameter singleton. - 5. Compare each explicitly requested value without coercing types, substituting names for internal references, assuming omitted flags, or treating labels as keys. Keep source field limits separate from valid business reference/domain rules. - 6. Return the exact identity, bounded requested comparisons and unresolved reference/domain/transport constraints. A definition comparison does not imply activation, synchronization, account provisioning, policy application, operational validity or write permission.  ### Subject-specific source procedure  - 1. Require explicit company dataAreaId<=4 plus exact Subscription Long for a bounded read; the primary key is NOT the display SubscriptionId. - 2. Required Subscription Long, WarehouseId String<=10, SubscriptionId String<=20 and DataFieldId Int are readonly-update/editable-create. This does not prove callers allocate Subscription/internal field IDs; never invent0, reuse an ID or use SubscriptionId alone as an OData key. - 3. Required OutboundTransactionType values are WorkCreation0/WorkInitiation1/PickCompletion2/PutCompletion3/WorkCompletion4/WorkCancel5. A selected enum is not execution of those warehouse events. - 4. Description<=60, PayloadGenerator<=81; RefFieldName/RefTableName/DataFieldName have returned max2147483647, not a verified business-domain limit. Relationships is empty; no warehouse/table/field resolver is proved. - 5. RunQuery is NoYes0/1; Query is Binary. Never select/decode Query, run its query, execute PayloadGenerator, create an inbound message or process subscriptions while reading this contract.  ### Prepare explicit typed inputs without dispatch  Operation key: `source:d6689987c58817v0:prepare-typed-inputs`  Expected result: An omission-aware typed key/input worksheet ready for separate route/reference/owner review, with existing supported Create retained and no callable CUD shell, transport activation or record mutation.  - 1. Prepare only the complete typed key and requested comparison/input map above, preserving all create-only identity evidence. - 2. Separate any company singleton, allocated internal ID, packed query or XML/reference content from ordinary assignments; do not synthesize creation or initialization semantics. - 3. Resolve the named essential dependencies below before proposing a mutation route. This input worksheet does not remove any separately grounded existing Create, nor advertise a new generic Create/Update/Delete action.  ## Typed source continuation constraints  Subscription allocation, real warehouse/table/field mapping, packed-query serialization, payload-generator domain and safe public creation/update contracts are essential unresolved dependencies.  Fresh exact metadata and typed Read shape (supersedes only older field observations, never grants execution authority): { "scope": { "entitySetName": "MaterialHandlingSubscriptions", "entityName": "MaterialHandlingSubscription", "aotName": "WMHESubscriptionEntity", "rootTableIsGlobal": false, "rootTableIdIsNotBusinessIdentity": 28198, "observedCompany": "CCUS", "requiredFields": [ "Subscription", "WarehouseId", "OutboundTransactionType", "SubscriptionId", "DataFieldId" ], "missingEnumDomains": [], "interpretation": "Absent flags are unknown, not false. MaxLength 0/2147483647 are literal observed metadata, not approved payload sizes. No returned domain is invented. RootTableId is never a reference resolver. Public inherited write acceptance was not fetched." }, "readCandidate": { "kind": "read-candidate", "enabled": false, "executed": false, "actualExplicitKeyFields": [ "dataAreaId", "Subscription" ], "keyTypes": { "dataAreaId": { "Type": "String", "Label": "Company", "MaxLength": 4 }, "Subscription": { "Type": "Long", "Label": "Subscription", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true } }, "exactIdentityBindings": { "companyIdParameterFromInput": "dataAreaId", "nonCompanyPredicates": [ { "field": "Subscription", "input": "@Subscription", "constraintSource": "fieldContract.fields.Subscription.observed" } ], "everyKeyComponentRequiredForIdentity": true }, "projection": [ "dataAreaId", "Subscription" ], "excludedSecretFields": [], "futureQueryTool": "CXGFOMCP-data_find_entities_sql", "queryInvoked": false, "futureQueryShape": "SELECT TOP 2 e.Subscription AS [Subscription] FROM MaterialHandlingSubscriptions e WHERE e.Subscription = @Subscription", "futureQueryShapeIsExecutable": false, "placeholderPolicy": "Illustrative typed input markers only, not a parameter API or runnable SQL. Construct literal syntax only after separate authorization and current contract validation. Company-specific dataAreaId is bound through companyId; do not silently omit other keys. For Cross-company only, SELECT dataAreaId and filter its exact value. String/date/guid/enum literals require transport-specific validation.", "companyContext": "Explicit approved companyId must match dataAreaId key; CCUS is observed, never a default.", "resultHandling": "No match, denied access, multiple matches or incomplete identity remain explicit; never pick a first row or broaden the scope.", "gates": "Separate read authority, native access and verified source binding required. No business records were read for this research." }, "mutationResearch": { "candidateOnly": true, "enabled": false, "essentialMissingInputs": [ "Explicit dataAreaId and independently verified Subscription Long; never derive from SubscriptionId String.", "Required WarehouseId, OutboundTransactionType, SubscriptionId and DataFieldId with approved exact typed values.", "Independent warehouse/table/field/payload-generator binding; exact Binary Query encoding and safe scope if requested.", "Before-image, native integration authority and public write/source contract; no RunQuery activation or outbound message dispatch inferred." ], "independentlyVerifiedPublicWriteContract": false, "mandatoryFieldsFromFreshMetadata": [ "Subscription", "WarehouseId", "OutboundTransactionType", "SubscriptionId", "DataFieldId" ], "fullKeyFieldsRequiredEvenWithoutIsRequiredFlag": [ "dataAreaId", "Subscription" ], "note": "Metadata-backed source/input drafting is not approval, dispatch, persistence evidence, readiness, native authority or a supported CRUD implementation." } }

#### Configure carrier groups in Dynamics 365 Supply Chain Management (60.10.030.010.710)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup >  Shipping > Carrier group
- Menu item: TMSCarrierGroup
- Functional area: Functional areas > Operations > Service operations > Service delivery

Configure the captured Carrier groups setup surface for the owning scenario. Use only the cached profile controls for `TMSCarrierGroup` and keep the task within configuration setup; transactional warehouse execution remains outside this system process.

Test cases:

- `60.10.030.010.710.100` Create carrier groups — Prerequisite: open the committed Carrier groups surface in USMF and use the captured `New` control. Verify one concrete objective: The captured New and Save controls are used to create a Carrier groups record; no uncaptured persistence outcome beyond Save is asserted.
- `60.10.030.010.710.200` Delete carrier groups — Prerequisite: open the committed Carrier groups surface in USMF and use the captured `Delete` control. Verify one concrete objective: The captured Delete control is invoked for a selected Carrier groups record; no uncaptured confirmation dialog or deletion outcome is asserted.
- `60.10.030.010.710.300` Update carrier groups — Prerequisite: open the committed Carrier groups surface in USMF and use the captured `Save` control. Verify one concrete objective: The captured Carrier groups fields are changed and the Save control is invoked; no uncaptured downstream outcome is asserted.

### Configure landed cost shipping information in Dynamics 365 Supply Chain Management (60.10.030.020)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Functional areas > Operations > Service operations > Service delivery

Configure the customs descriptions, exporters, and vessel reference data used to support landed cost shipping and voyage processing.

#### Configure customs descriptions for landed cost in Dynamics 365 Supply Chain Management (60.10.030.020.010)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Landed cost
- Products: Supply Chain Management
- Menu path: Landed cost > Shipping information setup > Customs description
- Menu item: &mi=Display:ITMCustomsDescription
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/shipping-information-setup

A landed-cost setup specialist maintains customs descriptions when the business introduces goods or reviews the wording used to identify them for customs purposes. In Dynamics 365 Supply Chain Management, use Landed cost > Shipping information setup > Customs description. Review the Customs description code that identifies the classification and the Description that explains its meaning to purchasing and import teams. Agree the terminology with the people responsible for customs information rather than treating a short internal label as a determination of the applicable duty or tariff. Users can select a customs description on Released products or purchase order lines, so coordinate reference-data changes with both product-data owners and purchasing. For example, a description used for a recurring type of imported goods should convey the same intended meaning when selected on a product and on a purchase order line. Distinguish this reference from the separate commodity-code setup and from the commercial and regulatory decisions made for a particular shipment. Maintaining a customs description does not calculate a duty rate or establish that a shipment meets customs requirements. Questions to ask include how wording is approved for imported goods, where product and purchasing descriptions diverge, and who reviews changes before teams reuse them. Listen for indicators such as multiple codes with indistinguishable descriptions, purchase-order wording that differs from product records, or customs terminology maintained without a clear business owner.

Test cases:

- `60.10.030.020.010.100` Create a customs description — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.030.020.010.200` View a customs description — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.030.020.010.300` Delete a customs description — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure exporters for landed cost (60.10.030.020.020)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Landed cost
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Menu path: Landed cost > Shipping information setup > Exporters
- Menu item: &mi=Display:ITMExporterTable
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/shipping-information-setup

A landed-cost setup specialist maintains exporter references when the business starts using a voyage party or needs consistent identification for voyage reporting. In Dynamics 365 Supply Chain Management, use Landed cost > Shipping information setup > Exporters. Review the Exporter identifier and Name so users can recognize the shipping company or agent represented by the reference. An exporter record identifies a vendor or exporter that can be defined as the vendor for a voyage; it can be associated with the voyage and used for reporting. For example, a recurring shipping agent should be recognizable through a consistent reference across voyages rather than several similar names that obscure reporting. Coordinate the identifier and naming convention with the people who prepare voyages and interpret their reports. Keep this landed-cost reference separate from the broader vendor-master process and from shipping-carrier configuration; its purpose is not to establish every purchasing or payment attribute of the party. Review the meaning of an existing reference before changing its name so voyage users and report owners understand the intended party. Questions to ask include how teams distinguish voyage parties with similar names, who owns their reporting identity, and how changes are communicated to voyage preparers. Listen for indicators such as duplicate exporter references, inconsistent party names across voyages, or reports that require manual reconciliation of the same shipping agent.

Test cases:

- `60.10.030.020.020.010` Create landed cost exporter — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.030.020.020.020` View landed cost exporter — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.030.020.020.030` Delete landed cost exporter — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure vessels for landed cost in Dynamics 365 Supply Chain Management (60.10.030.020.030)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Landed cost
- Products: Supply Chain Management
- Menu path: Landed cost > Shipping information setup > Vessels
- Menu item: &mi=Display:ITMVesselTable
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/shipping-information-setup

A landed-cost setup specialist maintains vessel references when the business repeatedly uses the same ships or other named transport references for its voyages. In Dynamics 365 Supply Chain Management, use Landed cost > Shipping information setup > Vessels. Review the Vessel identifier, its Description and its Mode of delivery so voyage preparers can recognize the intended transport reference. The description typically identifies the ship and the shipping company or agent, while Mode of delivery records the associated delivery mode. When preparing a voyage, users can select an existing vessel reference instead of repeatedly entering its name or number manually. For example, a frequently used vessel can have one recognizable reference that voyage preparers reuse rather than separate entries with spelling variations. Coordinate reference naming and delivery-mode choices with the people who prepare voyages, and review similar references before introducing another one. This setup supplies reusable voyage information; it does not book transport, create a voyage, or establish that every mode-specific field will default in every downstream process. Questions to ask include how teams identify frequently reused vessels, where names vary between shipping instructions and voyage records, and who reviews the associated delivery mode. Listen for indicators such as repetitive manual vessel entry, several references for the same ship, or delivery-mode terminology that voyage preparers interpret differently.

Test cases:

- `60.10.030.020.030.100` Create a vessel — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.030.020.030.200` View a vessel — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.030.020.030.300` Delete a vessel — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure transfer order cost groups in Dynamics 365 Supply Chain Management (60.10.030.020.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Landed cost
- Products: Supply Chain Management
- Menu path: Landed cost > Costing setup > Transfer order cost groups
- Menu item: &mi=Display:ITMCostTransferGroup
- Functional area: Functional areas > Operations > Service operations > Service delivery

Create and configure transfer order cost groups using only the captured Transfer order cost groups setup surface. During discovery, ask how Transfer order cost group and Description should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Transfer order cost group, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `60.10.030.020.100.100` Create a transfer order cost group — Use only captured New and Save controls; stop at every uncaptured continuation.

#### Inspect ITMArrivalGroupTable configuration (60.10.030.020.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Menu item: ITMArrivalGroupTable
- Functional area: Functional areas > Operations > Service operations > Service delivery

Actual Arrival groups, not the existing misbound landed-cost-parameter process. Fresh readonly form inspection; observed company is not a default. No mutation, secret retrieval or represented business operation.

Test cases:

- `60.10.030.020.110.100` Inspect an arrival-group definition, not landed-cost parameters. — Fresh readonly form inspection; observed company is not a default. No mutation, secret retrieval or represented business operation.  Inputs: [ "@company", "@recordKey", "@expectedValues" ]  Source restrictions: "Read-only form open/tab inspection and cancellation only. No New, Save, setter, Delete, Add, processing, business action, write or publication was performed. Observed CCUS is not a reusable input default. Server URL/version was not returned by these tools; no target-version certification is claimed."  Prohibited actions: []

#### Create and configure auto cost in Dynamics 365 Supply Chain Management (60.10.030.020.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Landed cost
- Products: Supply Chain Management
- Menu path: Landed cost > Costing setup > Auto costs
- Menu item: &mi=Display:ITMCostAutoSetup
- Functional area: Functional areas > Operations > Service operations > Service delivery

Auto costs define rules that calculate and add expected landed costs automatically for voyages, shipping containers, folios, purchase orders, items, and transfer-order lines. They reduce manual charge entry and apply consistent cost policy according to the business context of each record.

Design the rule hierarchy by account, shipping company, mode of delivery, origin and destination ports, and effective dates. For each line, select the cost type, apportionment method, currency, value, minimum, tax treatment, and any linked cost. Confirm that prerequisite cost type codes, currencies, ports, carriers, and allocation policies are available, and govern overlapping rules so the intended rule is selected.

The rules are consumed when qualifying Landed cost records are created and costs are estimated or allocated. Validate representative combinations for each cost area, including boundary dates and exceptions, and confirm the correct cost, currency, apportionment, and accounting treatment is produced without duplicate charges. Review rules when carrier contracts, duty rates, routes, currencies, allocation policy, or effective periods change, because stale or overlapping rules can misstate inventory landed cost, accruals, margins, and voyage estimates.

Test cases:

- `60.10.030.020.310.100` Create auto cost — Perform the profile-confirmed objective 'Create auto cost' on the captured Auto costs surface and stop at any uncaptured boundary.
- `60.10.030.020.310.200` View auto cost — Perform the profile-confirmed objective 'View auto cost' on the captured Auto costs surface and stop at any uncaptured boundary.
- `60.10.030.020.310.300` Copy from — Perform the profile-confirmed objective 'Copy from' on the captured Auto costs surface and stop at any uncaptured boundary.
- `60.10.030.020.310.400` Add — Perform the profile-confirmed objective 'Add' on the captured Auto costs surface and stop at any uncaptured boundary.
- `60.10.030.020.310.500` Remove — Perform the profile-confirmed objective 'Remove' on the captured Auto costs surface and stop at any uncaptured boundary.
- `60.10.030.020.310.600` Delete auto cost — Perform the profile-confirmed objective 'Delete auto cost' on the captured Auto costs surface and stop at any uncaptured boundary.

#### Create and configure cost template in Dynamics 365 Supply Chain Management (60.10.030.020.320)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Landed cost
- Products: Supply Chain Management
- Menu path: Landed cost > Costing setup > Cost templates
- Menu item: &mi=Display:ITMCostTemplateTable
- Functional area: Functional areas > Operations > Service operations > Service delivery

Cost templates define reusable defaults for estimating landed costs when the person requesting an estimate should not have to choose every costing option. A landed cost administrator maintains the templates in the Landed cost costing setup and aligns them with the organization’s approved estimation methods, currencies, cost types, and assumptions. The template reduces repeated selections and helps users produce comparable estimates for voyages or imported goods.

Use distinct templates where business units, routes, modes of transport, or estimation policies require materially different defaults. Validate each template with representative purchases and compare the estimate with the detailed cost assumptions before operational use. Changes should be governed because a revised default can alter later estimates without changing the underlying commercial agreement.

Questions to ask include which estimating decisions users can make, which assumptions must be standardized, and who approves exceptions. Listen for indicators such as inconsistent estimates, frequent manual overrides, unclear ownership of cost assumptions, or different practices by route and legal entity.

Test cases:

- `60.10.030.020.320.100` View cost template — Perform the profile-confirmed objective 'View cost template' on the captured Cost templates surface and stop at any uncaptured boundary.

#### Create and configure cost type code in Dynamics 365 Supply Chain Management (60.10.030.020.330)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Landed cost
- Products: Supply Chain Management
- Menu path: Landed cost > Costing setup > Cost type codes
- Menu item: &mi=Display:ITMCostTypeTable
- Functional area: Functional areas > Operations > Service operations > Service delivery

Cost type codes classify the charges that make up the landed cost of goods or a voyage, such as freight, duty, handling, and other adjustments. They determine how a charge is identified and support either capitalization into inventory value or accrual and clearing through the ledger.

Create a distinct code and description for each cost category, then define its posting treatment, including the clearing account and any ledger adjustments required by the accounting design. Coordinate the list with auto-cost rules, allocation methods, chart-of-accounts ownership, tax treatment, and financial reporting. Avoid duplicate codes with different posting intent, and document when a cost should increase inventory value versus be accrued or expensed.

Cost type codes are selected on manual and automatic voyage costs and flow through estimation, apportionment, receipt, invoice matching, and ledger posting. Validate each material code with a representative voyage or order, confirming the charge is allocated to the intended goods and posts to the expected inventory, expense, accrual, and clearing accounts. Review codes and posting setup when contracts, accounting policy, tax rules, or the chart of accounts changes, because incorrect treatment can distort inventory valuation and financial statements.

Test cases:

- `60.10.030.020.330.100` Create cost type code — Perform the profile-confirmed objective 'Create cost type code' on the captured Cost type codes surface and stop at any uncaptured boundary.
- `60.10.030.020.330.200` View cost type code — Perform the profile-confirmed objective 'View cost type code' on the captured Cost type codes surface and stop at any uncaptured boundary.
- `60.10.030.020.330.300` Delete cost type code — Perform the profile-confirmed objective 'Delete cost type code' on the captured Cost type codes surface and stop at any uncaptured boundary.

#### Create and configure vendor cost type group in Dynamics 365 Supply Chain Management (60.10.030.020.340)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Landed cost
- Products: Supply Chain Management
- Menu path: Landed cost > Costing setup > Vendor cost type groups
- Menu item: &mi=Display:ITMCostTypeGroup_Vend
- Functional area: Functional areas > Operations > Service operations > Service delivery

Vendor cost type groups classify vendors that share similar landed-cost charge characteristics. A landed cost administrator uses the groups when automatic cost rules should apply consistently to a vendor population instead of being maintained vendor by vendor. For example, vendors operating in a market with a common duty treatment can be grouped when the same type of purchased product attracts the same charge policy.

Define groups around genuine cost-rule differences and give each group a name that procurement and logistics users can interpret. Coordinate assignments with vendor master data and the automatic cost setup, and avoid overlapping classifications that make rule selection ambiguous. Validate the design with representative vendors and voyages, confirming that the intended charges are found without affecting vendors outside the group.

Questions to ask include what vendor characteristics drive shared import costs, where exceptions occur, and who owns group assignment. Listen for indicators such as duplicated charge rules, regional duty differences, vendor reclassification, or unexpected voyage costs caused by broad group membership.

Test cases:

- `60.10.030.020.340.100` View vendor cost type group — Perform the profile-confirmed objective 'View vendor cost type group' on the captured Vendor cost type groups surface and stop at any uncaptured boundary.

#### Create and configure item over/under tolerance group in Dynamics 365 Supply Chain Management (60.10.030.020.350)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Landed cost
- Products: Supply Chain Management
- Menu path: Landed cost > Over/under setup > Item over/under tolerance groups
- Menu item: &mi=Display:ITMOverUnderToleranceGroup_Invent
- Functional area: Functional areas > Operations > Service operations > Service delivery

Item over and under tolerance groups collect items that share acceptable receipt-quantity variance rules in Landed cost. Inventory or logistics administrators use the groups to maintain a common tolerance policy once and apply it consistently to similar items, rather than repeating the same limits item by item. The setup supports controlled handling of quantities received above or below the expected amount.

Define groups according to measurable business differences such as product characteristics, supplier practices, handling constraints, or regulatory controls. Assign items carefully, document who can approve exceptions, and avoid broad groups that hide materially different risk. Validate each group with representative over-receipt and under-receipt cases at and beyond the intended boundaries, confirming the operational response before rollout.

Questions to ask include what variance is commercially acceptable, which items require stricter control, and how exceptions are resolved. Listen for indicators such as frequent quantity disputes, variable bulk-material receipts, regulated products, manual overrides, or different tolerance ownership across warehouses and buying teams.

Test cases:

- `60.10.030.020.350.100` View item over/under tolerance group — Perform the profile-confirmed objective 'View item over/under tolerance group' on the captured Item over/under tolerance groups surface and stop at any uncaptured boundary.

#### Create and configure landed cost parameter in Dynamics 365 Supply Chain Management (60.10.030.020.360)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Landed cost
- Products: Supply Chain Management
- Menu path: Landed cost > Setup > Landed cost parameters
- Menu item: &mi=Display:ITMParameters
- Functional area: Functional areas > Operations > Service operations > Service delivery

Arrival groups are configured through Landed cost parameters to control the grouping used when inbound voyage goods are prepared for arrival processing. The setting helps receiving teams organize related inbound lines consistently and connect Landed cost activity with warehouse arrival work.

Within the legal-entity Landed cost parameter design, determine the arrival grouping policy, default behavior, and ownership alongside the module’s general, validation, defaulting, status-update, voyage-creation, costing, inventory-dimension, and numbering settings. Confirm the warehouses, arrival processes, voyage structures, and related inventory setup that will consume the group. Keep the design aligned with receiving operations rather than treating it as an isolated lookup.

The configured behavior is used when voyage lines progress toward warehouse receipt and arrival registration. Validate it with a representative voyage containing the intended purchase or transfer lines, then confirm that arrival work is grouped as expected and can proceed through receiving without losing voyage traceability. Regression-test related defaults, statuses, costing, and inventory dimensions when changing the parameter. Review the setting when warehouse operating models, inbound consolidation policy, voyage design, or receiving responsibilities change.

Test cases:

- `60.10.030.020.360.100` Update landed cost parameter — Perform the profile-confirmed objective 'Update landed cost parameter' on the captured Landed cost parameters surface and stop at any uncaptured boundary.
- `60.10.030.020.360.200` View landed cost parameter — Perform the profile-confirmed objective 'View landed cost parameter' on the captured Landed cost parameters surface and stop at any uncaptured boundary.

### Configure freight classification codes in Dynamics 365 Supply Chain Management (60.10.030.030)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Functional areas > Operations > Service operations > Service delivery

Configure less-than-truckload and National Motor Freight Classification codes used to classify freight commodities and support consistent warehouse shipping policies.

#### Configure lTL codes in Dynamics 365 Supply Chain Management (60.10.030.030.010)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Inventory > LTL codes
- Menu item: &mi=Display:WHSLTLClass
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/transportation/ltl-class

A transportation setup specialist maintains less-than-truckload classes when the company introduces or reviews the freight classifications used for its shipping commodities. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > Inventory > LTL classes, or Transportation management > Setup > Transportation standards > LTL classes. Distinguish the LTL class identifier used internally by the company from the Class field that represents the applicable official standard identifier. The Name should help the people maintaining NMFC codes recognize the intended classification. For example, an internal reference can be meaningful to company users while Class retains the approved standard identifier; the two fields should not be assumed to have different values or identical values in every organization. Establish the required LTL classes before mapping them to National Motor Freight Classification codes. An NMFC code links to an LTL class, and a product can reference that NMFC code, so review those consumers before changing the meaning of an existing class. Confirm classification choices against the current authoritative standard with the responsible freight-classification owner instead of selecting values from a generic software example. Maintaining this reference setup does not configure a carrier, assign classifications to every product, determine a contracted freight rate, or guarantee a shipping outcome. Questions to ask include who validates classification decisions, how internal references are reconciled with the governing standard, and how changes are communicated to product and shipping-data owners. Listen for indicators such as duplicate internal references, descriptions that hide different commodity meanings, or NMFC mappings that no longer match the approved classification.

Test cases:

- `60.10.030.030.010.100` Create an LTL code — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.030.030.010.200` View an LTL code — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.030.030.010.300` Delete an LTL code — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure nMFC codes in Dynamics 365 Supply Chain Management (60.10.030.030.020)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Inventory > NMFC codes
- Menu item: &mi=Display:WHSNMFC
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/transportation/nmfc-codes

A transportation setup specialist maintains National Motor Freight Classification codes when the company needs consistent commodity references for its less-than-truckload shipping data. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > Inventory > NMFC codes, or Transportation management > Setup > Transportation standards > NMFC codes. Review the NMFC code and Name, select the associated LTL class, and review the BOL handling unit that supplies a default handling type for the shipment. Set up the required LTL class before defining a code that references it. An NMFC code identifies a commodity classification and links it to a freight class; it is not simply another name for the LTL class identifier. Products can reference the NMFC code and thereby its associated LTL class, so coordinate code maintenance with the people who own product shipping data. For example, a change to an approved commodity mapping may require a review of product references and the linked class rather than a cosmetic rename of a reference record. Confirm the selected classification using the current authoritative standard and the responsible business owner, not a generic software example. Treat the BOL handling unit as a documented default to review, not a guarantee of how every shipment will be packed or printed. Maintaining this setup does not classify all products automatically, configure a carrier, post or print a bill of lading, or establish a freight-rate commitment. Questions to ask include how commodity classifications are approved, how product references stay aligned when a classification changes, and who reviews handling defaults used by shipping documentation. Listen for indicators such as codes used as free-text descriptions, missing LTL mappings, or product and bill-of-lading information that use conflicting commodity terminology.

Test cases:

- `60.10.030.030.020.100` Create an NMFC code — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.030.030.020.200` View an NMFC code — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.030.030.020.300` Delete an NMFC code — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Configure catch weight item handling policies in Dynamics 365 Supply Chain Management (60.10.030.040)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Functional areas > Operations > Service operations > Service delivery

Configure the quantity and handling policies that govern how catch weight items are processed in warehouse operations.

#### Configure catch weight item handling policies in Dynamics 365 Supply Chain Management (60.10.030.040.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Warehouse > Catch weight item handling policies
- Menu item: &mi=Display:WHSCatchWeightItemHandlingPolicy
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/catch-weight-processing

Configure and maintain Warehouse management > Setup > Warehouse > Catch weight item handling policies for the parent scenario.

### Define internal transportation capabilities in Dynamics 365 Supply Chain Management (60.10.030.125)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Engine > Rate engine
- Menu item: TMSEngine
- Functional area: Functional areas > Operations > Item management

Set up internal transportation capabilities in Dynamics 365 Supply Chain Management, including transportation modes, hubs, routes, and route plans used to move goods between the organization's own sites and warehouses.

#### Define internal transportation capabilities in Dynamics 365 Supply Chain Management (60.10.030.125.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Engine > Rate engine
- Menu item: TMSEngine
- Functional area: Functional areas > Operations > Item management

Set up the internal transportation method policy records used across warehouse operations. Questions to ask include which rules apply by warehouse and product, and how exceptions are handled. Listen for indicators such as hazardous handling, restricted storage, and carrier-specific requirements.

Test cases:

- `60.10.030.125.100.100` Create a internal transportation method — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.030.125.100.200` Update a internal transportation method — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Define external transportation capabilities in Dynamics 365 Supply Chain Management (60.10.030.150)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Carriers > Shipping carriers
- Menu item: TMSCarrier
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/transportation/tasks/set-up-shipping-carriers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/small-parcel-shipping

Set up external transportation capabilities in Dynamics 365 Supply Chain Management, including carriers, carrier services, rate structures, and engines used to plan and rate shipments handled by third-party freight providers.

#### Define external transportation capabilities in Dynamics 365 Supply Chain Management (60.10.030.150.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Carriers > Shipping carriers
- Menu item: TMSCarrier
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/transportation/tasks/set-up-shipping-carriers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/small-parcel-shipping

Set up the carrier and rating engine policy records used across warehouse operations. Questions to ask include which rules apply by warehouse and product, and how exceptions are handled. Listen for indicators such as hazardous handling, restricted storage, and carrier-specific requirements.

Test cases:

- `60.10.030.150.100.100` Create a carrier and rating engine — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.030.150.100.200` Update a carrier and rating engine — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Define packing materials in Dynamics 365 Supply Chain Management (60.10.030.500)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Containers > Packing materials
- Menu item: WHSPackingMaterial
- Functional area: Functional areas > Operations > Item management > Engineering

Packing materials are used during a packing process, where boxes, totes, pallets, fillers, and outside wrapping would be required when packing during releasing or after picking.

#### Configure packing groups in Dynamics 365 Supply Chain Management (60.10.030.500.050)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Packing material > Packing groups
- Menu item: &mi=Display:InventPackagingGroup
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/pack-materials-packing-material-fees

Configure and maintain Inventory management > Setup > Packing material > Packing groups for the parent scenario.

Test cases:

- `60.10.030.500.050.100` Create a packing group — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.030.500.050.200` View a packing group — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.030.500.050.300` Delete a packing group — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure packing material allocation in Dynamics 365 Supply Chain Management (60.10.030.500.060)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Packing material > Packing material allocation
- Menu item: &mi=Display:InventPackagingUnit
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/pack-materials-packing-material-fees

Configure and maintain Inventory management > Setup > Packing material > Packing material allocation for the parent scenario.

Test cases:

- `60.10.030.500.060.100` Create a packing material allocation — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.030.500.060.200` View a packing material allocation — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.030.500.060.300` Delete a packing material allocation — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.030.500.060.400` Add a packing material code to a packing material allocation — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.030.500.060.500` Remove a packing material code from a packing material allocation — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.030.500.060.600` Attempt to create a packing material allocation without a packing unit — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.

#### Configure packing material codes in Dynamics 365 Supply Chain Management (60.10.030.500.070)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Packing material > Packing material codes
- Menu item: &mi=Display:InventPackagingMaterialCode
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/pack-materials-packing-material-fees

Configure and maintain Inventory management > Setup > Packing material > Packing material codes for the parent scenario.

Test cases:

- `60.10.030.500.070.100` Create a packing material code — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.030.500.070.200` View a packing material code — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.030.500.070.300` Delete a packing material code — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure packing material fees in Dynamics 365 Supply Chain Management (60.10.030.500.080)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Packing material > Packing material fees
- Menu item: &mi=Display:InventPackagingMaterialFee
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/pack-materials-packing-material-fees

Configure and maintain Inventory management > Setup > Packing material > Packing material fees for the parent scenario.

Test cases:

- `60.10.030.500.080.100` Create packing material fee — Verify that a user can create packing material fee by using Packing material fees.
- `60.10.030.500.080.200` View packing material fee — Verify that a user can view packing material fee by using Packing material fees.
- `60.10.030.500.080.300` Delete packing material fee — Verify that a user can delete packing material fee by using Packing material fees.

#### Define packing materials in Dynamics 365 Supply Chain Management (60.10.030.500.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Containers > Packing materials
- Menu item: WHSPackingMaterial
- Functional area: Functional areas > Operations > Item management > Engineering

Set up the packing material policy records used across warehouse operations. Questions to ask include which rules apply by warehouse and product, and how exceptions are handled. Listen for indicators such as hazardous handling, restricted storage, and carrier-specific requirements.

Test cases:

- `60.10.030.500.100.100` Create a packing material — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.030.500.100.200` Update a packing material — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Define packing materials in Dynamics 365 Business Central (60.10.030.501)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Store packing materials in most efficient manner, to make packaging, storage and shipping efficient.

### Define shipping carriers in Dynamics 365 Supply Chain Management (60.10.030.600)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Carriers > Shipping carriers
- Menu item: TMSCarrier
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/supply-chain/transportation/tasks/set-up-shipping-carriers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/small-parcel-shipping

In Dynamics 365, defining a shipping carrier involves setting up a company that provides transportation services for your shipments. This includes configuring details like the carrier's name, mode of transport, vendor account, and other relevant information, ensuring your Dynamics 365 system can accurately calculate and manage shipping costs and track shipments. We will define a list of carriers to be used, including the services they provide such as overnight, ground, air, 2-day, and so forth.

#### Define shipping carriers in Dynamics 365 Supply Chain Management (60.10.030.600.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Carriers > Shipping carriers
- Menu item: TMSCarrier
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-tax-legal-attributes; https://learn.microsoft.com/dynamics365/supply-chain/transportation/tasks/set-up-shipping-carriers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/small-parcel-shipping

Set up the shipping carrier policy records used across warehouse operations. Questions to ask include which rules apply by warehouse and product, and how exceptions are handled. Listen for indicators such as hazardous handling, restricted storage, and carrier-specific requirements.

Test cases:

- `60.10.030.600.010.100` Create a shipping carrier — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.030.600.010.200` Update a shipping carrier — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Configure transportation methods in Dynamics 365 Supply Chain Management (60.10.030.600.070)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Shipping carrier > Transportation methods
- Menu item: &mi=Display:TMSMethod
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/supply-chain/transportation/sustainability-manager-integration-setup; https://learn.microsoft.com/dynamics365/supply-chain/transportation/transportation-management-modes-methods

Configure and maintain Inventory management > Setup > Shipping carrier > Transportation methods for the parent scenario.

Test cases:

- `60.10.030.600.070.100` Create transportation method — Verify that a user can create transportation method by using Transportation methods.
- `60.10.030.600.070.200` View transportation method — Verify that a user can view transportation method by using Transportation methods.
- `60.10.030.600.070.300` Update transportation method — Verify that a user can update transportation method by using Transportation methods.
- `60.10.030.600.070.400` Delete transportation method — Verify that a user can delete transportation method by using Transportation methods.
- `60.10.030.600.070.500` Start a transportation method setup record — Use only captured New and Save controls; stop at every uncaptured continuation.

#### Manage shipping carriers´ LATAM tax and legal attributes (60.10.030.600.100)

- Work item type: System process
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Shipping carrier > Shipping carriers
- Menu item: $mi=TMSCarrier
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-tax-legal-attributes

Managing shipping carrier tax and legal attributes in LATAM is essential to ensure compliance with local fiscal legislation. These attributes allow you to capture and maintain country-specific regulatory information, including tax identifications at different levels, taxpayer classifications, and additional configurable concepts that can be manually defined to meet local legal requirements.

Test cases:

- `60.10.030.600.100.100` Add a shipping carrier´s LATAM tax and legal attributes — Managing shipping carrier tax and legal attributes in LATAM is essential to ensure compliance with local fiscal legislation. These attributes allow you to capture and maintain country-specific regulatory information, including tax identifications at different levels, taxpayer classifications, and additional configurable concepts that can be manually defined to meet local legal requirements.
- `60.10.030.600.100.200` Edit a shipping carrier´s LATAM tax and legal attributes — Managing shipping carrier tax and legal attributes in LATAM is essential to ensure compliance with local fiscal legislation. These attributes allow you to capture and maintain country-specific regulatory information, including tax identifications at different levels, taxpayer classifications, and additional configurable concepts that can be manually defined to meet local legal requirements.

### Define shipping carriers in Dynamics 365 Business Central (60.10.030.601)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Sort inventory by transportation requirements, sizing and freight restrictions

### Define item restrictions in Dynamics 365 Supply Chain Management (60.10.030.700)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Warehouse > Reserved locations
- Menu item: WHSReservedLocation
- Functional area: Functional areas > Operations > Item management

In Dynamics 365, item restrictions are defined to limit the availability of specific items to particular customers or vendors, or to specific geographic regions. This can be done using features like Restricted Products Regional Lists, which allow you to block sales of certain items to specific countries, states, or regions. Item restrictions can also be implemented through inventory blocking, where items can be temporarily blocked for reasons like quality control or quarantine.

#### Configure blocking causes in Dynamics 365 Supply Chain Management (60.10.030.700.040)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Inventory > Blocking causes
- Menu item: &mi=Display:WMSBlockingCause
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-locations; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/configure-locations-wms-enabled-warehouse

Configure and maintain Warehouse management > Setup > Inventory > Blocking causes for the parent scenario.

Test cases:

- `60.10.030.700.040.100` Create blocking cause — Verify that a user can create blocking cause by using Blocking causes.
- `60.10.030.700.040.200` View blocking cause — Verify that a user can view blocking cause by using Blocking causes.
- `60.10.030.700.040.300` Update blocking cause — Verify that a user can update blocking cause by using Blocking causes.
- `60.10.030.700.040.400` Delete blocking cause — Verify that a user can delete blocking cause by using Blocking causes.

#### Configure default item status in Dynamics 365 Supply Chain Management (60.10.030.700.050)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Inventory > Default item status
- Menu item: &mi=Display:WHSAccountItemStatusDefault
- Functional area: Functional areas > Operations > Item management

Configure and maintain Warehouse management > Setup > Inventory > Default item status for the parent scenario.

Test cases:

- `60.10.030.700.050.100` Create default item status rule — Verify that a user can create default item status rule by using Default item status.
- `60.10.030.700.050.200` View default item status rule — Verify that a user can view default item status rule by using Default item status.
- `60.10.030.700.050.300` Update default item status rule — Verify that a user can update default item status rule by using Default item status.
- `60.10.030.700.050.400` Delete default item status rule — Verify that a user can delete default item status rule by using Default item status.

#### Define item restrictions in Dynamics 365 Supply Chain Management (60.10.030.700.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Warehouse > Reserved locations
- Menu item: WHSReservedLocation
- Functional area: Functional areas > Operations > Item management

Set up the item location restriction policy records used across warehouse operations. Questions to ask include which rules apply by warehouse and product, and how exceptions are handled. Listen for indicators such as hazardous handling, restricted storage, and carrier-specific requirements.

Test cases:

- `60.10.030.700.100.100` Create a item location restriction — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.030.700.100.200` Update a item location restriction — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Define item restrictions in Dynamics 365 Business Central (60.10.030.701)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Define characteristics including refrigeration, bin size and weight restrictions

### Define location restrictions in Dynamics 365 Supply Chain Management (60.10.030.800)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Warehouse > Location profiles
- Menu item: WHSLocationProfile
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/inbound-putaway-by-container-type; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-inventory-picking-aging; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-license-plate-positioning; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-product-dimension-mixing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/packing-containers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/prevent-multiple-owners-locations; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/put-to-wall-put-to-store; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/configure-locations-wms-enabled-warehouse; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/create-location-profile; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/upgrade-migration-warehouse-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-location-status

In Dynamics 365, we define location restrictions by work location directives, to direct workers on zones and locations where product should not be considered for system directed "PUT" of items.   Locations can be restricted not only by items, but also by the volume and weights of the item/container/pallet, including item codes that define attributes of the items such as Hazardous material, liquids, food, corrosive, and so forth.

#### Configure directive codes in Dynamics 365 Supply Chain Management (60.10.030.800.020)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Directive codes
- Menu item: &mi=Display:WHSLocDirHint
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/control-warehouse-location-directives; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/create-location-directive; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-slotting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/zone-threshold-replenishment

A warehouse process owner maintains directive codes when warehouse work must use an agreed location-directive route, or when that routing design changes. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > Directive codes to identify the shared routing references. Review Directive code and Directive description so that configuration owners can distinguish the intended routing purpose before reusing a code. Where supported for the work type and line, a code on a work-template line links that line to a location directive; the corresponding code on a location-directive header can link the directive to one or more work templates. For purchase-order work templates, the last Put line must leave Directive code blank; the matching location directive determines its put location. For example, an outbound work design can use a shared code to connect a particular work step with its intended put-location rules rather than relying on an ambiguous description. Agree the reference with the owners of both the work-template lines and the location-directive headers where it will be used. The location directives supply the applicable warehouse, work-type, query and location-selection rules; the shared code is not a substitute for reviewing those consumers together. Review affected consumers before changing a shared routing reference, because an unintended association can direct work toward the wrong area. Questions to ask include how different work steps are associated with their intended warehouse areas, who reviews references shared by several templates, and where routing exceptions are handled. Listen for indicators such as unclear code descriptions, shared references with conflicting routing intent, or work reaching an unexpected staging or put location.

Test cases:

- `60.10.030.800.020.100` Create directive code — Verify that a user can create directive code by using Directive codes.
- `60.10.030.800.020.200` View directive code — Verify that a user can view directive code by using Directive codes.
- `60.10.030.800.020.300` Update directive code — Verify that a user can update directive code by using Directive codes.
- `60.10.030.800.020.400` Delete directive code — Verify that a user can delete directive code by using Directive codes.

#### Define location restrictions in Dynamics 365 Supply Chain Management (60.10.030.800.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Warehouse > Location profiles
- Menu item: WHSLocationProfile
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/inbound-putaway-by-container-type; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-inventory-picking-aging; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-license-plate-positioning; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-product-dimension-mixing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/packing-containers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/prevent-multiple-owners-locations; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/put-to-wall-put-to-store; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/configure-locations-wms-enabled-warehouse; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/create-location-profile; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/upgrade-migration-warehouse-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-location-status

Set up the location restriction policy records used across warehouse operations. Questions to ask include which rules apply by warehouse and product, and how exceptions are handled. Listen for indicators such as hazardous handling, restricted storage, and carrier-specific requirements.

Test cases:

- `60.10.030.800.100.100` Create a location restriction — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.030.800.100.200` Update a location restriction — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Define location restrictions in Dynamics 365 Business Central (60.10.030.801)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Define characteristics including refrigeration, bin size and weight restrictions

### Define location volumetrics in Dynamics 365 Supply Chain Management (60.10.030.900)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Warehouse > Location profiles
- Menu item: WHSLocationProfile
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/inbound-putaway-by-container-type; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-inventory-picking-aging; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-license-plate-positioning; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-product-dimension-mixing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/packing-containers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/prevent-multiple-owners-locations; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/put-to-wall-put-to-store; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/configure-locations-wms-enabled-warehouse; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/create-location-profile; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/upgrade-migration-warehouse-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-location-status

Dynamics 365 allows location volumetrics on location profiles, where a group of locations who have the same volume to allow put of items based upon sizes of pallets, containers, and item dimensions of the product.

#### Define location volumetrics in Dynamics 365 Supply Chain Management (60.10.030.900.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Warehouse > Location profiles
- Menu item: WHSLocationProfile
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/inbound-putaway-by-container-type; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-inventory-picking-aging; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-license-plate-positioning; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-product-dimension-mixing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/packing-containers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/prevent-multiple-owners-locations; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/put-to-wall-put-to-store; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/configure-locations-wms-enabled-warehouse; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/create-location-profile; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/upgrade-migration-warehouse-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-location-status

Set up the location volumetric profile policy records used across warehouse operations. Questions to ask include which rules apply by warehouse and product, and how exceptions are handled. Listen for indicators such as hazardous handling, restricted storage, and carrier-specific requirements.

Test cases:

- `60.10.030.900.100.100` Create a location volumetric profile — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.030.900.100.200` Update a location volumetric profile — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Define location volumetrics in Dynamics 365 Business Central (60.10.030.901)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Establish capacity, sizes and dimentions of locations, bins and zones

## Manage work assignments (60.10.040.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.4.3 Operate warehousing
- Functional area: Business process catalog > Inventory to deliver

Managing work assignments in Dynamics 365 finance and operations apps involves allocating tasks such as picking, put-away, cycle counting, and replenishment to warehouse workers. The system supports work creation, assignment, tracking, and completion, with options for manual or automated assignment based on workload, location, or skill.

### Configure warehouse work policies and audit controls in Dynamics 365 Supply Chain Management (60.10.040.010)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Functional areas > Operations > Service operations > Service delivery

Configure the policies and audit templates that govern warehouse work creation, inventory-movement exceptions, and verification of assigned work.

#### Configure work audit template lines update in Dynamics 365 Supply Chain Management (60.10.040.010.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup >  Work > Work audit template lines update
- Menu item: &mi=Display:WHSWorkAuditTemplate
- Functional area: Functional areas > Operations > Service operations > Service delivery

Configure and maintain Warehouse management > Setup > Work > Work audit template lines update for the parent scenario.

Test cases:

- `60.10.040.010.010.100` Create work audit template — Test type: Create. Execute only the cached-profile actions; stop at every stated uncaptured boundary.
- `60.10.040.010.010.200` View work audit template — Verify that a user can view work audit template by using Work audit template lines update.
- `60.10.040.010.010.300` Update work audit template — Verify that a user can update work audit template by using Work audit template lines update.
- `60.10.040.010.010.400` Delete work audit template — Verify that a user can delete work audit template by using Work audit template lines update.
- `60.10.040.010.010.500` Attempt to create work audit template without audit trigger field — Verify that a user can attempt to create work audit template without audit trigger field by using Work audit template lines update.
- `60.10.040.010.010.600` Delete work audit template — Test type: Delete. Execute only the cached-profile actions; stop at every stated uncaptured boundary.

#### Configure work policies in Dynamics 365 Supply Chain Management (60.10.040.010.020)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup >  Work > Work policies
- Menu item: &mi=Display:WHSWorkPolicy
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-work-policies

A warehouse configuration specialist maintains work policies when receiving or manufacturing operations need to control whether warehouse work is created. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > Work > Work policies to name the policy and define its work order types, work processes, inventory locations, and product scope. For each applicable work process, choose the work creation method that matches the approved flow. Never prevents work creation, while Cross docking uses the specified cross-docking policy to create the corresponding work. For example, inventory received at the location where it will be consumed might not need a separate putaway task. A policy must include at least one inventory location before it applies, and the same location cannot be assigned to multiple work policies. Coordinate the location scope with the receiving location used by the relevant mobile device menu item, including any custom destination location. Review whether the policy applies to all products or only the selected products before handing the setup to the receiving or production team for testing. Maintaining the policy is separate from receiving goods or reporting production as finished. Questions to ask include where a physical movement is genuinely unnecessary, who approves the affected product and location scope, and how the team detects work that was unexpectedly created or suppressed. Listen for indicators such as redundant putaway tasks, shared receiving locations with conflicting policies, or manufacturing handoffs that consume inventory where it is reported as finished.

Test cases:

- `60.10.040.010.020.010` Remove work order type from work policy — Test type: Named action: Remove. Execute only the cached-profile actions; stop at every stated uncaptured boundary.
- `60.10.040.010.020.020` Edit work order type on work policy — Test type: Named action: Edit. Execute only the cached-profile actions; stop at every stated uncaptured boundary.
- `60.10.040.010.020.100` Create work policy — Test type: Create. Execute only the cached-profile actions; stop at every stated uncaptured boundary.
- `60.10.040.010.020.200` View work policy — Verify that a user can view work policy by using Work policies.
- `60.10.040.010.020.300` Update work policy — Verify that a user can update work policy by using Work policies.
- `60.10.040.010.020.400` Delete work policy — Verify that a user can delete work policy by using Work policies.
- `60.10.040.010.020.500` Add work order type to work policy — Verify that a user can add work order type to work policy by using Work policies.
- `60.10.040.010.020.600` Update work order type on work policy — Verify that a user can update work order type on work policy by using Work policies.
- `60.10.040.010.020.700` Remove work order type from work policy — Verify that a user can remove work order type from work policy by using Work policies.
- `60.10.040.010.020.800` Delete work policy — Test type: Delete. Execute only the cached-profile actions; stop at every stated uncaptured boundary.
- `60.10.040.010.020.900` Add work order type to work policy — Test type: Named action: Add. Execute only the cached-profile actions; stop at every stated uncaptured boundary.

#### Create and configure fulfillment policies in Dynamics 365 Supply Chain Management (60.10.040.010.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Release to warehouse > Fulfillment policies
- Menu item: $mi=Display:WHSFulfillmentPolicy
- Functional area: Functional areas > Operations > Service operations > Service delivery

Define fulfillment policy identity, rate, value type, and violation-message behavior. Ask how partial fulfillment is measured, which threshold should block or warn, and how warehouse users should receive violations; listen for channel, customer, or order-priority exceptions.

Test cases:

- `60.10.040.010.100.100` Create a fulfillment policy — Create a fulfillment policy using the captured grid and General fields.
- `60.10.040.010.100.200` Delete a fulfillment policy — Invoke Delete for the selected fulfillment policy.

#### Configure Outbound shipment processing policies in Dynamics 365 Supply Chain Management (60.10.040.010.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Shipping > Outbound shipment processing policies
- Menu item: &mi=Display:WHSOutboundShipmentProcessingPolicy
- Functional area: Functional areas > Operations > Service operations > Service delivery

Configure the captured Warehouse management setup surface using only profile-confirmed actions and controls.

Test cases:

- `60.10.040.010.200.100` Create outbound shipment processing policy — ### Create outbound shipment processing policy  Expected result: Save is invoked without a reported validation error and the requested displayed values match the supplied typed inputs. Independent persistence and downstream results are not assumed.  - 1. **Click Modules** From the Dynamics 365 home page, click Modules. - 2. **Expand Warehouse management** Expand Warehouse management in the module navigation pane. - 3. **Expand Setup** Expand Setup in the module navigation pane. - 4. **Expand Shipping** Expand Shipping in the module navigation pane. - 5. **Click Outbound shipment processing policies** Click Outbound shipment processing policies in the navigation pane. - 6. **Check the proposed identity** Compare existing displayed identities with Name = `@name` in the exact current company. Stop on a matching existing record or incomplete identity; do not overwrite or invent a new key. - 7. **Click New** Click New to add a record. - 8. **Enter Name** Set Name (the exact field label specified by the catalog task; no New-entry selector is inferred from a list column) to `@name`. Validate the supplied string before entry; do not invent a value. - 9. **Enter Description** Set Description (the exact field label specified by the catalog task; no New-entry selector is inferred from a list column) to `@description`. Validate the supplied string before entry; do not invent a value. - 10. **Click Save** Click the captured Save control only after all requested assignments and product-mandatory fields are satisfied. Stop on any validation error; do not claim independent persistence from invoking Save. - 11. **Compare the visible assigned values** For this exact selected record, compare Name = `@name`; Description = `@description`. Compare an optional field only when explicitly supplied for this operation; otherwise retain and compare its before-image. Preserve typed zero, false and a supported explicit null. Record the actual values and stop on a difference or validation error; Save invocation alone is not independent persistence or a downstream business result.
- `60.10.040.010.200.200` Update outbound shipment processing policy — ### Update outbound shipment processing policy  Expected result: Save is invoked without a reported validation error and the requested displayed values match the supplied typed inputs. Independent persistence and downstream results are not assumed.  - 1. **Click Modules** From the Dynamics 365 home page, click Modules. - 2. **Expand Warehouse management** Expand Warehouse management in the module navigation pane. - 3. **Expand Setup** Expand Setup in the module navigation pane. - 4. **Expand Shipping** Expand Shipping in the module navigation pane. - 5. **Click Outbound shipment processing policies** Click Outbound shipment processing policies in the navigation pane. - 6. **Select the Outbound shipment processing policie** Select the exact existing record by Name = `@name`. Stop if absent or ambiguous; never select by Description alone or alter identity fields. - 7. **Change Description** Set Description (the exact field label specified by the catalog task; no New-entry selector is inferred from a list column) to `@description`. Validate the supplied string before entry; do not invent a value. - 8. **Click Save** Click the captured Save control only after all requested assignments and product-mandatory fields are satisfied. Stop on any validation error; do not claim independent persistence from invoking Save. - 9. **Compare the visible assigned values** For this exact selected record, compare Description = `@description`. Compare an optional field only when explicitly supplied for this operation; otherwise retain and compare its before-image. Preserve typed zero, false and a supported explicit null. Record the actual values and stop on a difference or validation error; Save invocation alone is not independent persistence or a downstream business result.
- `60.10.040.010.200.300` Delete outbound shipment processing policy — Use the captured delete action on Outbound shipment processing policies.
- `60.10.040.010.200.400` View an existing outbound shipment processing policy — ### View an existing outbound shipment processing policy  Inputs: Require explicit nonempty strings `@company` and `@name`. For this read-only operation only, `@description` is an optional explicitly supplied string expectation, not an assignment and not a mandatory creation payload. Omission requests the actual displayed Description without a comparison; an explicitly supplied empty string requests an exact empty-string comparison. Do not coerce missing, null, false or zero into a string. No processing-behavior options or defaults are supplied by this operation.  Expected result: Return the existing policy's exact company, Name and displayed Description, with a separate comparison for each supplied expectation, or an explicit missing/ambiguous/unavailable/mismatching result. This independently reviews an existing policy without first creating or changing it; it does not certify processing settings, persistence of an earlier write or shipment execution.  - 1. From the Dynamics 365 home page, open Modules > Warehouse management > Setup > Shipping > Outbound shipment processing policies using the accepted Display menu item `WHSOutboundShipmentProcessingPolicy`. Compare the current legal entity with supplied `@company` before selecting a record; stop on a mismatch or denied access. The captured company is not a default and this procedure does not switch companies silently. - 2. In this company, locate Name exactly equal to `@name` using the captured Name column `WHSOutboundShipmentProcessingPolicy_Name`. Establish the exact-match result across the applicable loaded/paged scope. Zero matches means not found, one match permits selection, and multiple matches or incomplete result coverage means ambiguous/unresolved. Do not select by Description, choose the first row or create the missing policy. - 3. Select that one existing Name. Read its `WHSOutboundShipmentProcessingPolicy_Name` and `WHSOutboundShipmentProcessingPolicy_Description` grid values together; recheck the selected Name against `@name` before attributing the Description. These observed GridColumns are read bindings only, not setter authority. No child selector is asserted: this capture supplies only the policy header. - 4. Return actual Name and Description with `@company`. Always compare Name with its required selector. Compare Description byte-for-byte as displayed only if `@description` was explicitly supplied; preserve an explicit empty expectation and report any difference without changing it. If the Description is unavailable, report unavailable rather than substituting an empty value or claiming a match. - 5. End without New, Delete, Save or any field assignment. Preserve all prior Create/Update procedures and their gates. General behavior/settings and the concrete consuming shipment process remain the existing evidence hold; a matching header is not complete outbound-shipment processing configuration. No confirmation, refresh-persistence or business-effect continuation is invented.

#### Configure custom work types in Dynamics 365 Supply Chain Management (60.10.040.010.710)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup >  Work > Custom work types
- Menu item: WHSWorkTypeCustom
- Functional area: Functional areas > Operations > Service operations > Service delivery

Configure the captured Custom work types setup surface for the owning scenario. Use only the cached profile controls for `WHSWorkTypeCustom` and keep the task within configuration setup; transactional warehouse execution remains outside this system process.

Test cases:

- `60.10.040.010.710.010` Inspect visible Custom work types columns in Dynamics 365 Supply Chain Management — Prerequisite: the Custom work types page must display at least one record the tester is authorized to inspect. Supply this visible-record context before testing; stop if the list is empty or access is not authorized. This procedure does not select, filter, or open a specific record. Review only the displayed Custom work type, Description, Capture data, Mobile device menu label, Custom method columns without changing values or asserting a specific record identity.
- `60.10.040.010.710.100` Create custom work types — Prerequisite: open the committed Custom work types surface in USMF and use the captured `New` control. Verify one concrete objective: The captured New and Save controls are used to create a Custom work types record; no uncaptured persistence outcome beyond Save is asserted.
- `60.10.040.010.710.200` Delete custom work types — Prerequisite: open the committed Custom work types surface in USMF and use the captured `Delete` control. Verify one concrete objective: The captured Delete control is invoked for a selected Custom work types record; no uncaptured confirmation dialog or deletion outcome is asserted.
- `60.10.040.010.710.300` Update custom work types — Prerequisite: open the committed Custom work types surface in USMF and use the captured `Save` control. Verify one concrete objective: The captured Custom work types fields are changed and the Save control is invoked; no uncaptured downstream outcome is asserted.

#### Configure work classes in Dynamics 365 Supply Chain Management (60.10.040.010.720)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup >  Work > Work classes
- Menu item: WHSWorkClass
- Functional area: Functional areas > Operations > Service operations > Service delivery

A warehouse manager or configuration specialist maintains work classes when defining which kinds of warehouse work a mobile device flow can process. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > Work > Work classes to maintain a unique Work class ID, a clear description, and the appropriate Work order type. Work template lines assign a work class to the work they create, and mobile device menu items list the work classes they can process. Coordinate both sides of that relationship so workers can reach the intended picking, receiving, or counting work without mixing unrelated flows. The work order type also determines where the class is available for selection. On the Valid put location types tab, optionally list the types of locations that are allowed for Put work lines. Leaving that list empty applies no put-location restriction; adding a type excludes types that are not listed. For example, a class can restrict putaway to an agreed staging location type where the warehouse design requires that control. Review location profiles and dependent menu items before changing the class so that a location restriction does not block the intended operation. Questions to ask include how different teams are directed to the work they should perform, what business rule limits acceptable putaway locations, and who coordinates changes across templates and mobile menus. Listen for indicators such as work missing from a worker's menu, classes associated with the wrong work order type, or location-type errors after setup changes.

Test cases:

- `60.10.040.010.720.100` Create work classes — Prerequisite: open the committed Work classes surface in USMF and use the captured `New` control. Verify one concrete objective: The captured New and Save controls are used to create a Work classes record; no uncaptured persistence outcome beyond Save is asserted.
- `60.10.040.010.720.200` Delete work classes — Prerequisite: open the committed Work classes surface in USMF and use the captured `Delete` control. Verify one concrete objective: The captured Delete control is invoked for a selected Work classes record; no uncaptured confirmation dialog or deletion outcome is asserted.
- `60.10.040.010.720.300` Update work classes — Prerequisite: open the committed Work classes surface in USMF and use the captured `Save` control. Verify one concrete objective: The captured Work classes fields are changed and the Save control is invoked; no uncaptured downstream outcome is asserted.

#### Configure work exceptions in Dynamics 365 Supply Chain Management (60.10.040.010.730)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup >  Work > Work exceptions
- Menu item: WHSWorkException
- Functional area: Functional areas > Operations > Service operations > Service delivery

A warehouse configuration specialist maintains work exception setup when the warehouse needs consistent responses to problems encountered during work, such as missing goods or inventory discrepancies. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > Work > Work exceptions to identify an exception code, describe its intended meaning, and review the relevant exception type and handling behavior. Agree that meaning with warehouse supervisors and inventory-control owners so that exception choices support a controlled operational response rather than becoming interchangeable reasons for bypassing a problem. Depending on the relevant exception type and settings, handling can include adjusting inventory at an affected license plate or allowing automatic item reallocation. These are potentially material inventory and fulfillment consequences, not recommendations to enable either behavior for every exception. Review each applicable setting and its product guidance before choosing values; a visible column does not mean that it applies identically to all types. Maintaining this setup is separate from performing a short pick, creating an operational exception, viewing the work exceptions log, or deleting log entries. For example, a recurring missing-stock condition may require a shared reason and an agreed investigation path, not an automatic assumption that all shortages should adjust inventory. Questions to ask include which exceptions workers must distinguish, who approves any inventory or reallocation consequence, and how supervisors investigate recurring causes. Listen for indicators such as overlapping codes, inconsistent worker choices, unexplained stock changes, or repeated shortages without an accountable follow-up.

Test cases:

- `60.10.040.010.730.100` Create work exceptions — Prerequisite: open the committed Work exceptions surface in USMF and use the captured `New` control. Verify one concrete objective: The captured New and Save controls are used to create a Work exceptions record; no uncaptured persistence outcome beyond Save is asserted.
- `60.10.040.010.730.200` Delete work exceptions — Prerequisite: open the committed Work exceptions surface in USMF and use the captured `Delete` control. Verify one concrete objective: The captured Delete control is invoked for a selected Work exceptions record; no uncaptured confirmation dialog or deletion outcome is asserted.
- `60.10.040.010.730.300` Update work exceptions — Prerequisite: open the committed Work exceptions surface in USMF and use the captured `Save` control. Verify one concrete objective: The captured Work exceptions fields are changed and the Save control is invoked; no uncaptured downstream outcome is asserted.

#### Configure quality check template in Dynamics 365 Supply Chain Management (60.10.040.010.740)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup >  Work > Quality check template
- Menu item: WHSQualityCheckTemplate
- Functional area: Functional areas > Operations > Service operations > Service delivery

A warehouse configuration specialist maintains a quality check template when inbound workers need a quick quality decision before inventory is put away. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > Work > Quality check template to name the template and define its acceptance and quality processing policies. The Acceptance policy determines whether the worker is prompted to accept or reject the inventory or the inventory is automatically rejected. The Quality processing policy distinguishes creating movement work only from creating a quality order for further tests. Review the Test group when the process calls for a quality order, and coordinate that choice with the team responsible for quality management. For example, visibly damaged packaging can lead to rejection at receiving and a separate inspection flow rather than normal putaway. Coordinate the template with the relevant work template, work class, location directives, and mobile device menu item. In the receiving work template, the Quality check line must follow a Pick line; the quality check template alone does not establish a complete receiving flow. Keep this setup task separate from performing a check, moving rejected inventory, or completing a quality order. Questions to ask include what workers can reliably assess at the dock, which failures require a quality order rather than movement alone, and who owns the next decision for rejected inventory. Listen for indicators such as damaged packaging reaching normal storage, unclear handling of a failed spot check, or mismatches between dock checks and the tests performed by the quality team.

Test cases:

- `60.10.040.010.740.010` Inspect visible Quality check template columns in Dynamics 365 Supply Chain Management — Prerequisite: the Quality check template page must display at least one record the tester is authorized to inspect. Supply this visible-record context before testing; stop if the list is empty or access is not authorized. This procedure does not select, filter, or open a specific record. Review only the displayed Quality check template name, Acceptance policy, Quality processing policy, Test group columns without changing values or asserting a specific record identity.
- `60.10.040.010.740.100` Create quality check template — Prerequisite: open the committed Quality check template surface in USMF and use the captured `New` control. Verify one concrete objective: The captured New and Save controls are used to create a Quality check template record; no uncaptured persistence outcome beyond Save is asserted.
- `60.10.040.010.740.200` Delete quality check template — Prerequisite: open the committed Quality check template surface in USMF and use the captured `Delete` control. Verify one concrete objective: The captured Delete control is invoked for a selected Quality check template record; no uncaptured confirmation dialog or deletion outcome is asserted.
- `60.10.040.010.740.300` Update quality check template — Prerequisite: open the committed Quality check template surface in USMF and use the captured `Save` control. Verify one concrete objective: The captured Quality check template fields are changed and the Save control is invoked; no uncaptured downstream outcome is asserted.

#### Configure work processing policies in Dynamics 365 Supply Chain Management (60.10.040.010.750)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup >  Work > Work processing policies
- Menu item: WHSWorkProcessingPolicy
- Functional area: Functional areas > Operations > Service operations > Service delivery

A warehouse configuration specialist maintains work processing policies when supported warehouse put operations may need background processing so that workers can continue with other work. In Dynamics 365 Supply Chain Management, review the policy name and description on Work processing policies, then its Processing rules: work order type, operation, work processing method, deferred processing threshold, and deferred processing batch group. Immediate processing resembles processing without a deferred policy; Deferred processing uses the batch framework when supported. A threshold applies only to the Deferred method. Zero means no threshold; below a nonzero threshold the operation uses Immediate processing, otherwise it uses Deferred processing if possible. The counted quantity depends on the work type: associated source load lines for sales and transfer work, work lines replenished by replenishment work, and work inventory transactions for the final put line for sorted inventory picking. Do not treat these as one generic work-line count. Deferred put supports sales orders, transfer order issue, replenishment, sorted inventory picking from version 10.0.32, and packed container picking from version 10.0.45. Check the deployed version and supported operation before applying that scope. Warehouse-level and global policy assignments, a mobile-menu synchronous override, and restrictions such as manual completion, auto-completion, or audit templates can affect whether deferred processing is used. Coordinate the design with warehouse supervisors and batch administration; a policy alone does not guarantee background completion or adequate batch capacity. Maintaining this setup does not process, cancel, delete, or reprocess deferred tasks. Questions to ask include which supported flows experience processing delays, how each threshold quantity is understood, and who monitors batch availability and failures. Listen for indicators such as thresholds based on the wrong count, unexpected synchronous completion, or deferred work awaiting operational follow-up.

Test cases:

- `60.10.040.010.750.100` Create work processing policies — Prerequisite: open the committed Work processing policies surface in USMF and use the captured `New` control. Verify one concrete objective: The captured New and Save controls are used to create a Work processing policies record; no uncaptured persistence outcome beyond Save is asserted.
- `60.10.040.010.750.200` Delete work processing policies — Prerequisite: open the committed Work processing policies surface in USMF and use the captured `Delete` control. Verify one concrete objective: The captured Delete control is invoked for a selected Work processing policies record; no uncaptured confirmation dialog or deletion outcome is asserted.
- `60.10.040.010.750.300` Update work processing policies — Prerequisite: open the committed Work processing policies surface in USMF and use the captured `Save` control. Verify one concrete objective: The captured Work processing policies fields are changed and the Save control is invoked; no uncaptured downstream outcome is asserted.

### Configure warehouse mobile app presentation and fields in Dynamics 365 Supply Chain Management (60.10.040.020)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Functional areas > Operations > Service operations > Service delivery

Configure shared warehouse mobile app text colors, field names, and field priorities to provide a consistent worker experience across mobile work assignments.

#### Configure mobile device text colors in Dynamics 365 Supply Chain Management (60.10.040.020.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Mobile device > Mobile device brands
- Menu item: &mi=Display:WHSMobileAppDeviceBrand
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/mobile-device-user-settings

Configure and maintain Warehouse management > Setup > Mobile device > Mobile device text colors for the parent scenario.

Test cases:

- `60.10.040.020.010.100` Create mobile device brand — Verify that a user can create mobile device brand by using Mobile device brands.
- `60.10.040.020.010.200` View mobile device brand — Verify that a user can view mobile device brand by using Mobile device brands.
- `60.10.040.020.010.300` Update mobile device brand — Verify that a user can update mobile device brand by using Mobile device brands.
- `60.10.040.020.010.400` Delete mobile device brand — Verify that a user can delete mobile device brand by using Mobile device brands.

#### Configure warehouse app field names in Dynamics 365 Supply Chain Management (60.10.040.020.020)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Mobile device > Warehouse app field names
- Menu item: &mi=Display:WHSMobileAppField
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-app-field-names-priorities-warehouse; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/install-configure-warehouse-management-app; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/scan-bar-codes-using-a-camera; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-app-authenticate-user-based

Configure and maintain Warehouse management > Setup > Mobile device > Warehouse app field names for the parent scenario.

Test cases:

- `60.10.040.020.020.010` View warehouse app field names — ### View warehouse app field names  Description: View a warehouse app field name and verify the profile-confirmed grid columns.  Expected result: The exact selected identity and captured values match the expected inputs, or an explicit discrepancy is recorded; no data is changed.  - 1. **Click Modules** From the Dynamics 365 home page (Default dashboard), click Modules. - 2. **Expand Warehouse management** Expand Warehouse management in the Modules navigation pane. - 3. **Expand Setup** Expand Setup in the Modules navigation pane. - 4. **Expand Mobile device** Expand Mobile device in the Modules navigation pane. - 5. **Click Warehouse app field names** Click Warehouse app field names to open the Warehouse app field names page. - 6. **Select the matched warehouse app field name** Select the exact existing record by Warehouse app field names = `@warehouseAppFieldName`. Stop if absent or ambiguous; never select by Description alone or alter identity fields. - 7. **Confirm Warehouse app field names** Compare Warehouse app field names with `@warehouseAppFieldName` for the selected record; record the actual value and stop on a mismatch. - 8. **Confirm Preferred input mode** Compare Preferred input mode with `@preferredInputMode` for the selected record; record the actual value and stop on a mismatch. - 9. **Confirm Input type** Compare Input type with `@inputType` for the selected record; record the actual value and stop on a mismatch.
- `60.10.040.020.020.020` Create default warehouse app field name setup — ### Create default warehouse app field name setup  Expected result: The resulting field-name rows are compared with the explicitly approved expected setup; an unexpected dialog or mismatch stops the procedure.  - 1. **Verify the company** Require the supplied string `@company` and compare the current legal entity before proceeding. Stop on a mismatch. - 2. **Open Warehouse app field names** From the home page, click Modules and follow `Warehouse management > Setup > Mobile device > Warehouse app field names`. - 3. **Retain the current field setup** Read the existing MainGrid rows using FieldName, InputMode and InputType; retain the exact before-image. Require explicit authority for this exact shared setup change and the complete `@expectedFieldSetup`. - 4. **Click Create default setup** Invoke Create default setup (`CreateDefaultButton`) once. Stop at an unexpected confirmation instead of guessing its controls or accepting it. - 5. **Compare the exact resulting rows** Read MainGrid after the action. Match each expected Warehouse app field names/Preferred input mode/Input type tuple with `@expectedFieldSetup`, and retain unexpected, missing and different rows. Compare the full before/after set; never claim that a button click alone proves persistence or mobile-device behavior.

#### Configure warehouse app field priority in Dynamics 365 Supply Chain Management (60.10.040.020.030)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Mobile device > Warehouse app field priority
- Menu item: &mi=Display:WHSMobileAppFieldPriority
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-app-field-names-priorities-warehouse; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/install-configure-warehouse-management-app; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-app-authenticate-user-based

Configure and maintain Warehouse management > Setup > Mobile device > Warehouse app field priority for the parent scenario.

Test cases:

- `60.10.040.020.030.100` View warehouse app field priorities — Verify that a user can view warehouse app field priorities by using Warehouse app field priority.
- `60.10.040.020.030.200` Update warehouse app field priority configuration — Verify that a user can update warehouse app field priority configuration by using Warehouse app field priority.
- `60.10.040.020.030.300` Add warehouse app field priority — Verify that a user can add warehouse app field priority by using Warehouse app field priority.
- `60.10.040.020.030.400` Create default warehouse app field priority setup — Verify that a user can create default warehouse app field priority setup by using Warehouse app field priority.
- `60.10.040.020.030.500` Set warehouse app field priority — ### Set warehouse app field priority  Expected result: The selected field's visible priority or resulting order matches the approved expectation after Save.  - 1. **Verify the company** Require the supplied string `@company` and compare the current legal entity before proceeding. Stop on a mismatch. - 2. **Open Warehouse app field priority** From the home page, click Modules and follow `Warehouse management > Setup > Mobile device > Warehouse app field priority`. - 3. **Select the exact priority row** Select the visible warehouse app field priority for `@warehouseAppField`; require one exact match and retain its current Priority and complete visible ordering. Stop if the field cannot be identified; do not invent a grid selector. - 4. **Apply Priority** Click Priority (`Priority`) and select the exact approved `@priorityValue`; stop if the supplied option is unavailable. - 5. **Click Save** Click Save (`SystemDefinedSaveButton`) and stop on a validation error or unexpected dialog. - 6. **Compare the priority result** For a Priority change, compare the selected field's displayed Priority with `@priorityValue`. For a move, compare the entire visible ordering with `@expectedPriorityOrder`, including the selected field and its neighbors. Retain actual values and any mismatch; no default setup is generated.
- `60.10.040.020.030.600` Move warehouse app field priority up — ### Move warehouse app field priority up  Expected result: The selected field's visible priority or resulting order matches the approved expectation after Save.  - 1. **Verify the company** Require the supplied string `@company` and compare the current legal entity before proceeding. Stop on a mismatch. - 2. **Open Warehouse app field priority** From the home page, click Modules and follow `Warehouse management > Setup > Mobile device > Warehouse app field priority`. - 3. **Select the exact priority row** Select the visible warehouse app field priority for `@warehouseAppField`; require one exact match and retain its current Priority and complete visible ordering. Stop if the field cannot be identified; do not invent a grid selector. - 4. **Apply Move up** Click Move up (`MoveUp`) exactly once for the selected row. Do not infer the resulting order or repeat until a target rank is reached. - 5. **Click Save** Click Save (`SystemDefinedSaveButton`) and stop on a validation error or unexpected dialog. - 6. **Compare the priority result** For a Priority change, compare the selected field's displayed Priority with `@priorityValue`. For a move, compare the entire visible ordering with `@expectedPriorityOrder`, including the selected field and its neighbors. Retain actual values and any mismatch; no default setup is generated.
- `60.10.040.020.030.700` Move warehouse app field priority down — ### Move warehouse app field priority down  Expected result: The selected field's visible priority or resulting order matches the approved expectation after Save.  - 1. **Verify the company** Require the supplied string `@company` and compare the current legal entity before proceeding. Stop on a mismatch. - 2. **Open Warehouse app field priority** From the home page, click Modules and follow `Warehouse management > Setup > Mobile device > Warehouse app field priority`. - 3. **Select the exact priority row** Select the visible warehouse app field priority for `@warehouseAppField`; require one exact match and retain its current Priority and complete visible ordering. Stop if the field cannot be identified; do not invent a grid selector. - 4. **Apply Move down** Click Move down (`MoveDown`) exactly once for the selected row. Do not infer the resulting order or repeat until a target rank is reached. - 5. **Click Save** Click Save (`SystemDefinedSaveButton`) and stop on a validation error or unexpected dialog. - 6. **Compare the priority result** For a Priority change, compare the selected field's displayed Priority with `@priorityValue`. For a move, compare the entire visible ordering with `@expectedPriorityOrder`, including the selected field and its neighbors. Retain actual values and any mismatch; no default setup is generated.

### Define worker parameters in Dynamics 365 Supply Chain Management (60.10.040.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Worker
- Menu item: WHSWorker
- Functional area: Functional areas > Human resources > Human resources
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/install-configure-warehouse-management-app; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/manage-warehouse-workers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/move-inventory-associated-work; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-short-picking-item-reallocation; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-app-authenticate-user-based; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-app-pack-containers-scenario; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-app-packing-containers

In Dynamics 365, worker parameters dictate various functions of what a worker is allowed to accomplish during pick, put and counting work being performed.  Also defaults to specific packing policies and locations, including login to handheld app devices with default and secondary warehouse selections.

#### Configure mobile device display settings in Dynamics 365 Supply Chain Management (60.10.040.100.070)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Mobile device > Mobile device user settings
- Menu item: &mi=Display:WHSMobileAppUserDisplaySettings
- Functional area: Functional areas > Human resources > Human resources
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/mobile-device-user-settings

Configure and maintain Warehouse management > Setup > Mobile device > Mobile device display settings for the parent scenario.

Test cases:

- `60.10.040.100.070.100` Create mobile device user display setting — ## Scoped inputs  Business identity strings are required and nonempty. Every other value assigned by an operation must be explicitly supplied in that operation's reviewed payload; descriptions are explicit strings (including an explicitly permitted empty value), references must already exist, and enum choices must be accepted by the exact target control. Read-only expected values are optional comparisons except the required record-selection key.  Exact field bindings for the operations above:  | Variable | Observed control or scoped visible label | Field | |---|---|---| | `@devicebranddisplay` | `deviceBrandDisplay` | deviceBrandDisplay | | `@devicemodeldisplay` | `deviceModelDisplay` | deviceModelDisplay | | `@userdisplay` | `userDisplay` | userDisplay |  Canonical strings `@deviceBrandDisplay`, `@deviceModelDisplay` and `@userDisplay` correspond respectively to retained `@devicebranddisplay`, `@devicemodeldisplay` and `@userdisplay`. Require matching values when both spellings are supplied; none is a display-style default. Use all three explicit values for the same-row Create read-back.  ### Create mobile device user display setting  Expected result: The explicitly supplied setup values match the same-identity reopened row; downstream service calls, posting and warehouse execution are not implied.  - 1. Open Display menu item `WHSMobileAppUserDisplaySettings` from `Warehouse management > Setup > Mobile device > Mobile device user settings`. Confirm the explicitly supplied legal entity `@dataAreaId`; the capture company is not a default. - 2. Check the complete deviceBrandDisplay equal to `@deviceBrandDisplay`, deviceModelDisplay equal to `@deviceModelDisplay` and userDisplay equal to `@userDisplay` scope for an existing row; stop on a collision, duplicate or uncertain identity without editing an existing record. - 3. Select `SystemDefinedNewButton` (New) once for this header. - 4. Enter explicit string `@deviceBrandDisplay` in the field labelled deviceBrandDisplay, as the owning Create procedure requires. - 5. Enter explicit string `@deviceModelDisplay` in deviceModelDisplay and explicit string `@userDisplay` in userDisplay. Use the exact source spellings, not an assumed style or color control; retain the corresponding lower-case compatibility inputs. - 6. Select `SystemDefinedSaveButton` (Save) once. Preserve the exact validation error or unexpected prompt; do not substitute a value or repeat the write. - 7. Leave and reopen this same page in the same legal entity. Locate exactly deviceBrandDisplay equal to `@deviceBrandDisplay`, deviceModelDisplay equal to `@deviceModelDisplay` and userDisplay equal to `@userDisplay`. Compare every supplied assignment with the corresponding displayed value, preserving explicit false, zero and permitted empty strings. Report missing, ambiguous or mismatching values without another write. Only this same-identity read-back satisfies persistence; Save alone is not success.
- `60.10.040.100.070.200` View mobile device user display setting — Verify that a user can view mobile device user display setting by using Mobile device user settings.
- `60.10.040.100.070.300` Update mobile device user display setting — Verify that a user can update mobile device user display setting by using Mobile device user settings.
- `60.10.040.100.070.400` Delete mobile device user display setting — Verify that a user can delete mobile device user display setting by using Mobile device user settings.

#### Define worker parameters in Dynamics 365 Supply Chain Management (60.10.040.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Worker
- Menu item: WHSWorker
- Functional area: Functional areas > Human resources > Human resources
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/install-configure-warehouse-management-app; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/manage-warehouse-workers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/move-inventory-associated-work; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-short-picking-item-reallocation; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-app-authenticate-user-based; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-app-pack-containers-scenario; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-app-packing-containers

Set up the warehouse worker used to direct warehouse work to the right people. Questions to ask include how work is allocated to workers and whether pools or user directed selection is used. Listen for indicators such as shift-based staffing, mobile device menu profiles, and work priority overrides.

Test cases:

- `60.10.040.100.100.100` Create a warehouse worker — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.040.100.100.200` Update a warehouse worker — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Assign picking work to a specific user in Dynamics 365 Supply Chain Management (60.10.040.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Work > All work
- Menu item: WHSWorkTable
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/report-finished-non-license-plate-controlled-location-2016-11; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-task-based-wave-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-inventory-picking-aging; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/manage-warehouse-workers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/work-blocking-reasons

In Dynamics 365 Supply Chain Management, you can assign picking work to a specific user through the "Manually Assigned User" field on the work detail page. This allows you to assign a specific warehouse worker to a piece of work, preventing it from being picked by another user.

#### Assign picking work to a specific user in Dynamics 365 Supply Chain Management (60.10.040.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Work > All work
- Menu item: WHSWorkTable
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/report-finished-non-license-plate-controlled-location-2016-11; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-task-based-wave-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-inventory-picking-aging; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/manage-warehouse-workers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/work-blocking-reasons

Set up the user-directed work assignment used to direct warehouse work to the right people. Questions to ask include how work is allocated to workers and whether pools or user directed selection is used. Listen for indicators such as shift-based staffing, mobile device menu profiles, and work priority overrides.

Test cases:

- `60.10.040.200.100.100` Create a user-directed work assignment — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.040.200.100.200` Update a user-directed work assignment — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Assign picking work to a specific user in Dynamics 365 Business Central (60.10.040.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Assign warehouse picking activities to a specific user in Dynamics 365 Business Central so that pick instructions are directed to a named worker for execution.

### Assign picking work to worker pools in Dynamics 365 Supply Chain Management (60.10.040.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Work > Work pools
- Menu item: WHSWorkPool
- Functional area: Functional areas > Human resources > Human resources
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/change-work-pool-on-work; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/control-warehouse-location-directives; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-management-overview

In Dynamics 365, picking work can be assigned to specific worker pools by first creating work pools and then associating them with work templates. This allows for grouping of work based on specific zones or other criteria, ensuring that the correct workers are assigned to the appropriate tasks.

#### Assign picking work to worker pools in Dynamics 365 Supply Chain Management (60.10.040.300.100)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Work > Work pools
- Menu item: WHSWorkPool
- Functional area: Functional areas > Human resources > Human resources
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/change-work-pool-on-work; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/control-warehouse-location-directives; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-management-overview

Configure Work pool ID and Description on Work pools to define the grouping used by warehouse-work design. This setup page maintains the pool list; assigning workers and executing warehouse work remain separate downstream processes. Agree operational grouping purpose and ownership before creating or changing a pool.

Test cases:

- `60.10.040.300.100.100` Create work pool — Create one work-pool grouping in the caller-authorized company, using Work pool ID and Description only. The initial list inspection is a nonmutating eligibility check; an existing/ambiguous ID stops Create. Execute only the later retained New/field/Save sequence once, then verify saved ID/Description. Worker assignment and work execution are separate consumers, not results of this page.
- `60.10.040.300.100.200` Update a work pool assignment — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.040.300.100.300` Delete work pool — Test type: Delete. Execute only the cached-profile actions; stop at every stated uncaptured boundary.

### Assign picking work to worker pools in Dynamics 365 Business Central (60.10.040.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Human resources > Human resources

Assign warehouse picking activities to a pool of workers in Dynamics 365 Business Central so that available team members can take and complete pick instructions from a shared queue.

## Define warehouse management KPIs (60.10.050.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Business process catalog > Inventory to deliver

In base Dynamics 365 finance and operations apps, users can define warehouse management KPIs (Key Performance Indicators) such as inventory accuracy, order picking accuracy, put-away efficiency, and cycle count compliance. These KPIs are typically configured using Power BI, embedded analytics, or custom reports, leveraging transactional data from warehouse operations.

### Define key performance indicators for warehouse operations in Dynamics 365 Supply Chain Management (60.10.050.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Inquiries and reports > Warehouse management workspace
- Menu item: WHSWorkspace
- Functional area: Functional areas > Operations > Item management

Key Performance Indicators (KPIs) in Dynamics 365 Supply Chain Management for warehouse operations help track efficiency and effectiveness. Examples include order fill rate, on-time shipments, order fulfillment timeliness, picks per hour, inventory turnover, and inventory accuracy. These metrics provide insights into inventory performance, demand management, and overall operational efficiency.

#### Define key performance indicators for warehouse operations in Dynamics 365 Supply Chain Management (60.10.050.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Inquiries and reports > Warehouse management workspace
- Menu item: WHSWorkspace
- Functional area: Functional areas > Operations > Item management

Use defining warehouse KPIs and targets in Dynamics 365 Supply Chain Management. Questions to ask include which metrics and exceptions matter most and who reviews them, and how often. Listen for indicators such as service-level targets, aging thresholds, capacity limits, and audit needs.

Test cases:

- `60.10.050.100.100.100` Open and review warehouse KPI — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.050.100.100.200` Filter warehouse KPI for analysis — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.10.050.100.100.300` Export or act on warehouse KPI — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
