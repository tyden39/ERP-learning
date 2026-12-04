# Manage freight and transportation (60.60.000.000)

End-to-end process: **Inventory to deliver** (60.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.4 Manage logistics and warehousing
- Functional area: Business process catalog > Inventory to deliver
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/inventory-to-deliver-manage-freight-transportation

The Manage freight and transportation business process area encompasses the activities that are done in an organization's transportation management process. All distribution organizations must be able to track and manage transportation costs and operations so that they can optimize this critical part of the supply chain. Meeting this goal requires cross-organization collaboration among departments such as Logistics, Procurement, Planning, Sales, and Operations.

The exact process for the Manage freight and transportation area varies from business to business and depends on the industry. However, the basic steps are the same: The need for transportation is identified. Identification of this need triggers planning activities, including rating and routing operations. Dock appointments can then be scheduled for pickup and/or delivery, and necessary logistics paperwork can be generated. After transportation is completed, freight invoices can be processed and reconciled against estimates. The definition of these steps is done as part of the Inventory to deliver end-to-end business processes and refined in the Define and manage warehouse operations business process area.

It's essential that you define and establish the business process for Managing freight and transportation when you first begin to implement Dynamics 365 Supply Chain Management. This process is a fundamental element for any distribution company, because it forms the backbone of efficient supply chain operation


## Plan loads (60.60.010.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 4.4.4.1 Plan, transport, and deliver outbound product
- Functional area: Business process catalog > Inventory to deliver

The Manage freight and transportation business process area encompasses the activities that are done in an organization's transportation management process. All distribution organizations must be able to track and manage transportation costs and operations so that they can optimize this critical part of the supply chain. Meeting this goal requires cross-organization collaboration among departments such as Logistics, Procurement, Planning, Sales, and Operations. The exact process for the Manage freight and transportation area varies from business to business and depends on the industry. However, the basic steps are the same: The need for transportation is identified. Identification of this need triggers planning activities, including rating and routing operations. Dock appointments can then be scheduled for pickup and/or delivery, and necessary logistics paperwork can be generated. After transportation is completed, freight invoices can be processed and reconciled against estimates. The definition of these steps is done as part of the Inventory to deliver end-to-end business processes and refined in the Define and manage warehouse operations business process area. It's essential that you define and establish the business process for Managing freight and transportation when you first begin to implement Dynamics 365 Supply Chain Management. This process is a fundamental element for any distribution company, because it forms the backbone of efficient supply chain operations.

### Plan outbound transportation loads in Dynamics 365 Supply Chain Management (60.60.010.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Planning > Load planning workbench
- Menu item: WHSLoadPlanningWorkbench
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/supply-chain/transportation/create-bill-of-lading; https://learn.microsoft.com/dynamics365/supply-chain/transportation/plan-loads-hub-consolidation; https://learn.microsoft.com/dynamics365/supply-chain/transportation/reconcile-freight-transportation-management; https://learn.microsoft.com/dynamics365/supply-chain/transportation/tasks/set-up-appointment-load; https://learn.microsoft.com/dynamics365/supply-chain/transportation/tasks/set-up-transportation-tender; https://learn.microsoft.com/dynamics365/supply-chain/transportation/transportation-management-overview; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/batch-release-of-partially-reserved-transfer-orders; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/confirm-and-transfer; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/inbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/load-receive-complete; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/release-to-warehouse-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/use-load-planning-workbench-plan-loads-shipments

Planning transportation loads involves grouping sales, purchase, or transfer order lines into loads for efficient transportation. This process leverages the Outbound load planning workbench to consolidate items based on various criteria, optimize routes, and manage shipment execution.

#### Plan outbound transportation loads in Dynamics 365 Supply Chain Management (60.60.010.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Planning > Load planning workbench
- Menu item: WHSLoadPlanningWorkbench
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/supply-chain/transportation/create-bill-of-lading; https://learn.microsoft.com/dynamics365/supply-chain/transportation/plan-loads-hub-consolidation; https://learn.microsoft.com/dynamics365/supply-chain/transportation/reconcile-freight-transportation-management; https://learn.microsoft.com/dynamics365/supply-chain/transportation/tasks/set-up-appointment-load; https://learn.microsoft.com/dynamics365/supply-chain/transportation/tasks/set-up-transportation-tender; https://learn.microsoft.com/dynamics365/supply-chain/transportation/transportation-management-overview; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/batch-release-of-partially-reserved-transfer-orders; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/confirm-and-transfer; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/inbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/load-receive-complete; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/release-to-warehouse-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/use-load-planning-workbench-plan-loads-shipments

Set up and use planning outbound transportation loads on the load planning workbench in Dynamics 365 Supply Chain Management. Questions to ask include how loads are planned, rated, and routed and which carriers are used. Listen for indicators such as multi-stop routes, appointment scheduling, freight audit, and accessorial charges.

Test cases:

- `60.60.010.100.100.100` Create a outbound load — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.60.010.100.100.200` View a outbound load — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.60.010.100.100.300` Update a outbound load — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Review transportation tender information in Dynamics 365 Supply Chain Management (60.60.010.100.410)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Planning > Transportation tenders
- Menu item: TMSTransportationTender
- Functional area: Functional areas > Operations > Item management > Product information management

Use the cached Transportation tenders page to review captured transportation tender information without inferring uninspected maintenance actions. Questions to ask include who relies on this information, what status or exception details must be visible, and where downstream transportation planning or reconciliation is affected when values are incomplete or late.

Test cases:

- `60.60.010.100.410.100` View transportation tender — Open the cached Transportation tenders page and complete one profile-supported objective: View transportation tender. Stay within captured controls and stop at any uninspected dialog or confirmation boundary.

#### Create and configure transit time engine in Dynamics 365 Supply Chain Management (60.60.010.100.420)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Engines > Transit time engine
- Menu item: TMSTransitTimeEngine
- Functional area: Functional areas > Operations > Item management > Product information management

Use the cached Transit time engines page to create, inspect, and maintain the captured transit time engine setup fields. Questions to ask include how transportation teams decide when this setup value applies, what exceptions or ownership rules require review, and which downstream planning, rating, routing, or reconciliation work depends on accurate values.

Test cases:

- `60.60.010.100.420.100` Create transit time engine — ## Scoped inputs  Required context: `@companyId` is a nonempty legal-entity string and `@recordIdentity` carries the complete business identity stated in the chosen operation. Identity/reference strings must be nonempty and references must already exist. Every value assigned by an operation must be explicitly present in its reviewed payload. Descriptions/names are strings; permitted blank strings must be intentional. Expected read-only values are comparisons, not assignments. Preserve false, zero and explicitly permitted null; absence is never an empty string.  Engine code/name, assembly and class are explicit strings from an already deployed approved implementation, never generated code or a provider default. `@default` is a required boolean where assigned; review existing defaults before changing it. Engine type/source type/zone type are explicit control-accepted enum tokens. `@ratingMetadataID` and `@zoneEngine` are existing compatible references. No engine calculation or external provider call is included.  Detail comparison inputs retained: @service is an existing service string; @pickupCity/@pickupState/@pickupPostalCode/@pickupCountry and @dropoffCity/@dropoffState/@dropoffPostalCode/@dropoffCountry are exact strings; @days is an explicit nonnegative numeric value in the displayed field units. Preserve the existing variable spelling.  Exact operation bindings (a named grid/field label is not an invented selector ID):  | Variable | Captured control or scoped visible label | Field | |---|---|---| | `@transitTimeEngine` | `TMSTransitTimeEngine_TransitTimeEngineCode` | Transit time engine | | `@name` | `TMSTransitTimeEngine_Name_Edit` | Name | | `@engineAssembly` | `TMSTransitTimeEngine_EngineAssembly_Edit` | Engine assembly | | `@engineClass` | `TMSTransitTimeEngine_EngineType_Edit` | Engine class |  ### Create Transit time engines  Expected result: The newly requested setup record is read back by its business identity with all supplied values; dependent transaction or calculation success is not implied.  - 1. Open Display menu item `TMSTransitTimeEngine` from `Transportation management > Setup > Engines > Transit time engine`. Verify the explicitly supplied `@companyId`; a captured company is not a default. - 2. Check the requested business identity before creating: `TMSTransitTimeEngine_TransitTimeEngineCode` (Transit time engine) equals `@transitTimeEngine`. Stop on a collision or uncertain identity without modifying an existing row. - 3. Select `SystemDefinedNewButton` (New) for a new header row. - 4. Set `TMSTransitTimeEngine_TransitTimeEngineCode` (Transit time engine) to the explicitly supplied `@transitTimeEngine`. - 5. Expand the captured General FastTab before entering its detail-form fields. Grid identifiers select the header; the explicitly named Input controls are used only on the opened General form. - 6. Set `TMSTransitTimeEngine_Name_Edit` (Name) to the explicitly supplied `@name`. - 7. Set `TMSTransitTimeEngine_EngineAssembly_Edit` (Engine assembly) to the explicitly supplied `@engineAssembly`. - 8. Set `TMSTransitTimeEngine_EngineType_Edit` (Engine class) to the explicitly supplied `@engineClass`. - 9. Select `SystemDefinedSaveButton` (Save) once. Report any validation error without changing the reviewed payload or repeating the write. - 10. Leave and reopen this same page in the same company. Locate exactly `TMSTransitTimeEngine_TransitTimeEngineCode` (Transit time engine) equals `@transitTimeEngine` and compare `TMSTransitTimeEngine_TransitTimeEngineCode` (Transit time engine) with `@transitTimeEngine`, `TMSTransitTimeEngine_Name_Edit` (Name) with `@name`, `TMSTransitTimeEngine_EngineAssembly_Edit` (Engine assembly) with `@engineAssembly`, `TMSTransitTimeEngine_EngineType_Edit` (Engine class) with `@engineClass` with the reviewed input values. Count only a same-key matching read-back as persistence; Save alone is not success. Report missing, ambiguous or mismatching records without another write.
- `60.60.010.100.420.200` View transit time engine — ## Scoped inputs  Required context: `@companyId` is a nonempty legal-entity string and `@recordIdentity` carries the complete business identity stated in the chosen operation. Identity/reference strings must be nonempty and references must already exist. Every value assigned by an operation must be explicitly present in its reviewed payload. Descriptions/names are strings; permitted blank strings must be intentional. Expected read-only values are comparisons, not assignments. Preserve false, zero and explicitly permitted null; absence is never an empty string.  Engine code/name, assembly and class are explicit strings from an already deployed approved implementation, never generated code or a provider default. `@default` is a required boolean where assigned; review existing defaults before changing it. Engine type/source type/zone type are explicit control-accepted enum tokens. `@ratingMetadataID` and `@zoneEngine` are existing compatible references. No engine calculation or external provider call is included.  Detail comparison inputs retained: @service is an existing service string; @pickupCity/@pickupState/@pickupPostalCode/@pickupCountry and @dropoffCity/@dropoffState/@dropoffPostalCode/@dropoffCountry are exact strings; @days is an explicit nonnegative numeric value in the displayed field units. Preserve the existing variable spelling.  Exact operation bindings (a named grid/field label is not an invented selector ID):  | Variable | Captured control or scoped visible label | Field | |---|---|---| | `@transitTimeEngine` | `TMSTransitTimeEngine_TransitTimeEngineCode` | Transit time engine | | `@name` | `TMSTransitTimeEngine_Name_Edit` | Name | | `@engineAssembly` | `TMSTransitTimeEngine_EngineAssembly_Edit` | Engine assembly | | `@engineClass` | `TMSTransitTimeEngine_EngineType_Edit` | Engine class |  ### View Transit time engines  Expected result: The requested record and displayed values are identified and compared, or an exact missing/ambiguous/mismatching result is returned without mutation.  - 1. Open Display menu item `TMSTransitTimeEngine` from `Transportation management > Setup > Engines > Transit time engine`. Verify the explicitly supplied `@companyId`; a captured company is not a default. - 2. Locate exactly the record where `TMSTransitTimeEngine_TransitTimeEngineCode` (Transit time engine) equals `@transitTimeEngine`. Stop on no match, duplicate match or denied access. Read-only inspection never creates or selects a substitute record. - 3. Expand Details under this exact header. Read each detail row using its complete displayed geography/service tuple, not a postal code alone: `TMSTransitTimeDetail_Dimension1` (PickUp City), `TMSTransitTimeDetail_Dimension2` (PickUp State), `TMSTransitTimeDetail_Dimension3` (PickUp PostalCode), `TMSTransitTimeDetail_Dimension4` (PickUp Country), `TMSTransitTimeDetail_Dimension5` (DropOff City), `TMSTransitTimeDetail_Dimension6` (DropOff State), `TMSTransitTimeDetail_Dimension7` (DropOff PostalCode), `TMSTransitTimeDetail_Dimension8` (DropOff Country), `TMSTransitTimeDetail_Dimension9` (Days), `TMSTransitTimeDetail_Service` (Service). Compare every explicitly supplied expected row and report overlaps, missing rows or conflicting values without writing. - 4. Read `TMSTransitTimeEngine_TransitTimeEngineCode` (Transit time engine) with `@transitTimeEngine`, `TMSTransitTimeEngine_Name_Edit` (Name) with `@name`, `TMSTransitTimeEngine_EngineAssembly_Edit` (Engine assembly) with `@engineAssembly`, `TMSTransitTimeEngine_EngineType_Edit` (Engine class) with `@engineClass` without editing the record. - 5. Return the exact scope, displayed values and comparison with every explicitly supplied expected value. Visibility of a column or an empty list is not proof of the requested record.
- `60.60.010.100.420.300` Metadata — ## Scoped inputs  Required context: `@companyId` is a nonempty legal-entity string and `@recordIdentity` carries the complete business identity stated in the chosen operation. Identity/reference strings must be nonempty and references must already exist. Every value assigned by an operation must be explicitly present in its reviewed payload. Descriptions/names are strings; permitted blank strings must be intentional. Expected read-only values are comparisons, not assignments. Preserve false, zero and explicitly permitted null; absence is never an empty string.  Engine code/name, assembly and class are explicit strings from an already deployed approved implementation, never generated code or a provider default. `@default` is a required boolean where assigned; review existing defaults before changing it. Engine type/source type/zone type are explicit control-accepted enum tokens. `@ratingMetadataID` and `@zoneEngine` are existing compatible references. No engine calculation or external provider call is included.  Detail comparison inputs retained: @service is an existing service string; @pickupCity/@pickupState/@pickupPostalCode/@pickupCountry and @dropoffCity/@dropoffState/@dropoffPostalCode/@dropoffCountry are exact strings; @days is an explicit nonnegative numeric value in the displayed field units. Preserve the existing variable spelling.  Exact operation bindings (a named grid/field label is not an invented selector ID):  | Variable | Captured control or scoped visible label | Field | |---|---|---| | `@transitTimeEngine` | `TMSTransitTimeEngine_TransitTimeEngineCode` | Transit time engine | | `@name` | `TMSTransitTimeEngine_Name_Edit` | Name | | `@engineAssembly` | `TMSTransitTimeEngine_EngineAssembly_Edit` | Engine assembly | | `@engineClass` | `TMSTransitTimeEngine_EngineType_Edit` | Engine class |  ### Open transit time engines metadata  Expected result: The actual Metadata command response is recorded for the exact parent record; no parameter value, metadata change or calculation outcome is asserted.  - 1. Open Display `TMSTransitTimeEngine` in explicit `@companyId`. Locate exactly `TMSTransitTimeEngine_TransitTimeEngineCode` = `@transitTimeEngine`; stop on no match, multiple matches or denied access. - 2. Read the selected parent identity and its displayed Name before opening Metadata. Confirm this is the intended existing setup record, not another engine with a similar name. - 3. Select the captured `TMSTransitTimeField` (Metadata) command once for that parent. - 4. Record the actual returned Metadata surface/caption or native error and the parent identity carried into it. If the context does not identify the intended parent unambiguously, do not continue on a different record. - 5. Return that navigation result without entering values, answering a guessed dialog, selecting an inferred Save/OK command, deploying an implementation or invoking an engine calculation. Parameter or metadata maintenance is a separate procedure with its own exact field bindings and reviewed inputs.
- `60.60.010.100.420.400` Parameters — ## Scoped inputs  Required context: `@companyId` is a nonempty legal-entity string and `@recordIdentity` carries the complete business identity stated in the chosen operation. Identity/reference strings must be nonempty and references must already exist. Every value assigned by an operation must be explicitly present in its reviewed payload. Descriptions/names are strings; permitted blank strings must be intentional. Expected read-only values are comparisons, not assignments. Preserve false, zero and explicitly permitted null; absence is never an empty string.  Engine code/name, assembly and class are explicit strings from an already deployed approved implementation, never generated code or a provider default. `@default` is a required boolean where assigned; review existing defaults before changing it. Engine type/source type/zone type are explicit control-accepted enum tokens. `@ratingMetadataID` and `@zoneEngine` are existing compatible references. No engine calculation or external provider call is included.  Detail comparison inputs retained: @service is an existing service string; @pickupCity/@pickupState/@pickupPostalCode/@pickupCountry and @dropoffCity/@dropoffState/@dropoffPostalCode/@dropoffCountry are exact strings; @days is an explicit nonnegative numeric value in the displayed field units. Preserve the existing variable spelling.  Exact operation bindings (a named grid/field label is not an invented selector ID):  | Variable | Captured control or scoped visible label | Field | |---|---|---| | `@transitTimeEngine` | `TMSTransitTimeEngine_TransitTimeEngineCode` | Transit time engine | | `@name` | `TMSTransitTimeEngine_Name_Edit` | Name | | `@engineAssembly` | `TMSTransitTimeEngine_EngineAssembly_Edit` | Engine assembly | | `@engineClass` | `TMSTransitTimeEngine_EngineType_Edit` | Engine class |  ### Open transit time engines parameters  Expected result: The actual Parameters command response is recorded for the exact parent record; no parameter value, metadata change or calculation outcome is asserted.  - 1. Open Display `TMSTransitTimeEngine` in explicit `@companyId`. Locate exactly `TMSTransitTimeEngine_TransitTimeEngineCode` = `@transitTimeEngine`; stop on no match, multiple matches or denied access. - 2. Read the selected parent identity and its displayed Name before opening Parameters. Confirm this is the intended existing setup record, not another engine with a similar name. - 3. Select the captured `TMSEngineParameters` (Parameters) command once for that parent. - 4. Record the actual returned Parameters surface/caption or native error and the parent identity carried into it. If the context does not identify the intended parent unambiguously, do not continue on a different record. - 5. Return that navigation result without entering values, answering a guessed dialog, selecting an inferred Save/OK command, deploying an implementation or invoking an engine calculation. Parameter or metadata maintenance is a separate procedure with its own exact field bindings and reviewed inputs.
- `60.60.010.100.420.500` Delete transit time engine — Open the cached Transit time engines page and complete one profile-supported objective: Delete transit time engine. Stay within captured controls and stop at any uninspected dialog or confirmation boundary.

#### Create and configure zone engine in Dynamics 365 Supply Chain Management (60.60.010.100.430)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Engines > Zone engine
- Menu item: TMSZoneEngine
- Functional area: Functional areas > Operations > Item management > Product information management

Use the cached Zone engines page to create, inspect, and maintain the captured zone engine setup fields. Questions to ask include how transportation teams decide when this setup value applies, what exceptions or ownership rules require review, and which downstream planning, rating, routing, or reconciliation work depends on accurate values.

Test cases:

- `60.60.010.100.430.100` Create zone engine — ## Scoped inputs  Required context: `@companyId` is a nonempty legal-entity string and `@recordIdentity` carries the complete business identity stated in the chosen operation. Identity/reference strings must be nonempty and references must already exist. Every value assigned by an operation must be explicitly present in its reviewed payload. Descriptions/names are strings; permitted blank strings must be intentional. Expected read-only values are comparisons, not assignments. Preserve false, zero and explicitly permitted null; absence is never an empty string.  Engine code/name, assembly and class are explicit strings from an already deployed approved implementation, never generated code or a provider default. `@default` is a required boolean where assigned; review existing defaults before changing it. Engine type/source type/zone type are explicit control-accepted enum tokens. `@ratingMetadataID` and `@zoneEngine` are existing compatible references. No engine calculation or external provider call is included.  Exact operation bindings (a named grid/field label is not an invented selector ID):  | Variable | Captured control or scoped visible label | Field | |---|---|---| | `@zoneEngine` | `TMSZoneEngine_ZoneEngineCode` | Zone engine | | `@name` | `TMSZoneEngine_Name` | Name | | `@engineAssembly` | `TMSZoneEngine_EngineAssembly` | Engine assembly | | `@engineClass` | `TMSZoneEngine_EngineType` | Engine class |  ### Create Zone engines  Expected result: The newly requested setup record is read back by its business identity with all supplied values; dependent transaction or calculation success is not implied.  - 1. Open Display menu item `TMSZoneEngine` from `Transportation management > Setup > Engines > Zone engine`. Verify the explicitly supplied `@companyId`; a captured company is not a default. - 2. Check the requested business identity before creating: `TMSZoneEngine_ZoneEngineCode` (Zone engine) equals `@zoneEngine`. Stop on a collision or uncertain identity without modifying an existing row. - 3. Select `SystemDefinedNewButton` (New) for a new header row. - 4. Set `TMSZoneEngine_ZoneEngineCode` (Zone engine) to the explicitly supplied `@zoneEngine`. - 5. Set `TMSZoneEngine_Name` (Name) to the explicitly supplied `@name`. - 6. Set `TMSZoneEngine_EngineAssembly` (Engine assembly) to the explicitly supplied `@engineAssembly`. - 7. Set `TMSZoneEngine_EngineType` (Engine class) to the explicitly supplied `@engineClass`. - 8. Select `SystemDefinedSaveButton` (Save) once. Report any validation error without changing the reviewed payload or repeating the write. - 9. Leave and reopen this same page in the same company. Locate exactly `TMSZoneEngine_ZoneEngineCode` (Zone engine) equals `@zoneEngine` and compare `TMSZoneEngine_ZoneEngineCode` (Zone engine) with `@zoneEngine`, `TMSZoneEngine_Name` (Name) with `@name`, `TMSZoneEngine_EngineAssembly` (Engine assembly) with `@engineAssembly`, `TMSZoneEngine_EngineType` (Engine class) with `@engineClass` with the reviewed input values. Count only a same-key matching read-back as persistence; Save alone is not success. Report missing, ambiguous or mismatching records without another write.
- `60.60.010.100.430.200` View zone engine — ## Scoped inputs  Required context: `@companyId` is a nonempty legal-entity string and `@recordIdentity` carries the complete business identity stated in the chosen operation. Identity/reference strings must be nonempty and references must already exist. Every value assigned by an operation must be explicitly present in its reviewed payload. Descriptions/names are strings; permitted blank strings must be intentional. Expected read-only values are comparisons, not assignments. Preserve false, zero and explicitly permitted null; absence is never an empty string.  Engine code/name, assembly and class are explicit strings from an already deployed approved implementation, never generated code or a provider default. `@default` is a required boolean where assigned; review existing defaults before changing it. Engine type/source type/zone type are explicit control-accepted enum tokens. `@ratingMetadataID` and `@zoneEngine` are existing compatible references. No engine calculation or external provider call is included.  Exact operation bindings (a named grid/field label is not an invented selector ID):  | Variable | Captured control or scoped visible label | Field | |---|---|---| | `@zoneEngine` | `TMSZoneEngine_ZoneEngineCode` | Zone engine | | `@name` | `TMSZoneEngine_Name` | Name | | `@engineAssembly` | `TMSZoneEngine_EngineAssembly` | Engine assembly | | `@engineClass` | `TMSZoneEngine_EngineType` | Engine class |  ### View Zone engines  Expected result: The requested record and displayed values are identified and compared, or an exact missing/ambiguous/mismatching result is returned without mutation.  - 1. Open Display menu item `TMSZoneEngine` from `Transportation management > Setup > Engines > Zone engine`. Verify the explicitly supplied `@companyId`; a captured company is not a default. - 2. Locate exactly the record where `TMSZoneEngine_ZoneEngineCode` (Zone engine) equals `@zoneEngine`. Stop on no match, duplicate match or denied access. Read-only inspection never creates or selects a substitute record. - 3. Read `TMSZoneEngine_ZoneEngineCode` (Zone engine) with `@zoneEngine`, `TMSZoneEngine_Name` (Name) with `@name`, `TMSZoneEngine_EngineAssembly` (Engine assembly) with `@engineAssembly`, `TMSZoneEngine_EngineType` (Engine class) with `@engineClass` without editing the record. - 4. Return the exact scope, displayed values and comparison with every explicitly supplied expected value. Visibility of a column or an empty list is not proof of the requested record.
- `60.60.010.100.430.300` Parameters — ## Scoped inputs  Required context: `@companyId` is a nonempty legal-entity string and `@recordIdentity` carries the complete business identity stated in the chosen operation. Identity/reference strings must be nonempty and references must already exist. Every value assigned by an operation must be explicitly present in its reviewed payload. Descriptions/names are strings; permitted blank strings must be intentional. Expected read-only values are comparisons, not assignments. Preserve false, zero and explicitly permitted null; absence is never an empty string.  Engine code/name, assembly and class are explicit strings from an already deployed approved implementation, never generated code or a provider default. `@default` is a required boolean where assigned; review existing defaults before changing it. Engine type/source type/zone type are explicit control-accepted enum tokens. `@ratingMetadataID` and `@zoneEngine` are existing compatible references. No engine calculation or external provider call is included.  Exact operation bindings (a named grid/field label is not an invented selector ID):  | Variable | Captured control or scoped visible label | Field | |---|---|---| | `@zoneEngine` | `TMSZoneEngine_ZoneEngineCode` | Zone engine | | `@name` | `TMSZoneEngine_Name` | Name | | `@engineAssembly` | `TMSZoneEngine_EngineAssembly` | Engine assembly | | `@engineClass` | `TMSZoneEngine_EngineType` | Engine class |  ### Open zone engines parameters  Expected result: The actual Parameters command response is recorded for the exact parent record; no parameter value, metadata change or calculation outcome is asserted.  - 1. Open Display `TMSZoneEngine` in explicit `@companyId`. Locate exactly `TMSZoneEngine_ZoneEngineCode` = `@zoneEngine`; stop on no match, multiple matches or denied access. - 2. Read the selected parent identity and its displayed Name before opening Parameters. Confirm this is the intended existing setup record, not another engine with a similar name. - 3. Select the captured `TMSEngineParameters` (Parameters) command once for that parent. - 4. Record the actual returned Parameters surface/caption or native error and the parent identity carried into it. If the context does not identify the intended parent unambiguously, do not continue on a different record. - 5. Return that navigation result without entering values, answering a guessed dialog, selecting an inferred Save/OK command, deploying an implementation or invoking an engine calculation. Parameter or metadata maintenance is a separate procedure with its own exact field bindings and reviewed inputs.
- `60.60.010.100.430.400` Delete zone engine — Open the cached Zone engines page and complete one profile-supported objective: Delete zone engine. Stay within captured controls and stop at any uninspected dialog or confirmation boundary.

#### Create and configure zone master in Dynamics 365 Supply Chain Management (60.60.010.100.440)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Engines > Zone master
- Menu item: TMSZoneMaster
- Functional area: Functional areas > Operations > Item management > Product information management

Use the cached Zone masters page to create, inspect, and maintain the captured zone master setup fields. Questions to ask include how transportation teams decide when this setup value applies, what exceptions or ownership rules require review, and which downstream planning, rating, routing, or reconciliation work depends on accurate values.

Test cases:

- `60.60.010.100.440.100` Create zone master — ## Scoped inputs  Required context: `@companyId` is a nonempty legal-entity string and `@recordIdentity` carries the complete business identity stated in the chosen operation. Identity/reference strings must be nonempty and references must already exist. Every value assigned by an operation must be explicitly present in its reviewed payload. Descriptions/names are strings; permitted blank strings must be intentional. Expected read-only values are comparisons, not assignments. Preserve false, zero and explicitly permitted null; absence is never an empty string.  Engine code/name, assembly and class are explicit strings from an already deployed approved implementation, never generated code or a provider default. `@default` is a required boolean where assigned; review existing defaults before changing it. Engine type/source type/zone type are explicit control-accepted enum tokens. `@ratingMetadataID` and `@zoneEngine` are existing compatible references. No engine calculation or external provider call is included.  Detail comparison inputs retained: existing string @service, exact strings @originalPostalCode, @destinationPostalCodeFrom, @destinationPostalCodeTo, @country and @zone. Never derive postal-range ordering from numeric coercion or invent geographic defaults.  Exact operation bindings (a named grid/field label is not an invented selector ID):  | Variable | Captured control or scoped visible label | Field | |---|---|---| | `@zoneMaster` | `TMSZoneMaster_ZoneMasterCode` | Zone master | | `@name` | `TMSZoneMaster_Name_Edit` | Name | | `@zoneEngine` | `TMSZoneMaster_ZoneEngineCode_Edit` | Zone engine | | `@zoneType` | `TMSZoneMaster_ZoneType` | Zone type |  ### Create Zone masters  Expected result: The newly requested setup record is read back by its business identity with all supplied values; dependent transaction or calculation success is not implied.  - 1. Open Display menu item `TMSZoneMaster` from `Transportation management > Setup > Engines > Zone master`. Verify the explicitly supplied `@companyId`; a captured company is not a default. - 2. Check the requested business identity before creating: `TMSZoneMaster_ZoneMasterCode` (Zone master) equals `@zoneMaster`. Stop on a collision or uncertain identity without modifying an existing row. - 3. Select `SystemDefinedNewButton` (New) for a new header row. - 4. Set `TMSZoneMaster_ZoneMasterCode` (Zone master) to the explicitly supplied `@zoneMaster`. - 5. Expand the captured General FastTab before entering its detail-form fields. Grid identifiers select the header; the explicitly named Input controls are used only on the opened General form. - 6. Set `TMSZoneMaster_Name_Edit` (Name) to the explicitly supplied `@name`. - 7. Set `TMSZoneMaster_ZoneEngineCode_Edit` (Zone engine) to the explicitly supplied `@zoneEngine`. - 8. Set `TMSZoneMaster_ZoneType` (Zone type) to the explicitly supplied `@zoneType`. - 9. Select `SystemDefinedSaveButton` (Save) once. Report any validation error without changing the reviewed payload or repeating the write. - 10. Leave and reopen this same page in the same company. Locate exactly `TMSZoneMaster_ZoneMasterCode` (Zone master) equals `@zoneMaster` and compare `TMSZoneMaster_ZoneMasterCode` (Zone master) with `@zoneMaster`, `TMSZoneMaster_Name_Edit` (Name) with `@name`, `TMSZoneMaster_ZoneEngineCode_Edit` (Zone engine) with `@zoneEngine`, `TMSZoneMaster_ZoneType` (Zone type) with `@zoneType` with the reviewed input values. Count only a same-key matching read-back as persistence; Save alone is not success. Report missing, ambiguous or mismatching records without another write.
- `60.60.010.100.440.200` View zone master — ## Scoped inputs  Required context: `@companyId` is a nonempty legal-entity string and `@recordIdentity` carries the complete business identity stated in the chosen operation. Identity/reference strings must be nonempty and references must already exist. Every value assigned by an operation must be explicitly present in its reviewed payload. Descriptions/names are strings; permitted blank strings must be intentional. Expected read-only values are comparisons, not assignments. Preserve false, zero and explicitly permitted null; absence is never an empty string.  Engine code/name, assembly and class are explicit strings from an already deployed approved implementation, never generated code or a provider default. `@default` is a required boolean where assigned; review existing defaults before changing it. Engine type/source type/zone type are explicit control-accepted enum tokens. `@ratingMetadataID` and `@zoneEngine` are existing compatible references. No engine calculation or external provider call is included.  Detail comparison inputs retained: existing string @service, exact strings @originalPostalCode, @destinationPostalCodeFrom, @destinationPostalCodeTo, @country and @zone. Never derive postal-range ordering from numeric coercion or invent geographic defaults.  Exact operation bindings (a named grid/field label is not an invented selector ID):  | Variable | Captured control or scoped visible label | Field | |---|---|---| | `@zoneMaster` | `TMSZoneMaster_ZoneMasterCode` | Zone master | | `@name` | `TMSZoneMaster_Name_Edit` | Name | | `@zoneEngine` | `TMSZoneMaster_ZoneEngineCode_Edit` | Zone engine | | `@zoneType` | `TMSZoneMaster_ZoneType` | Zone type |  ### View Zone masters  Expected result: The requested record and displayed values are identified and compared, or an exact missing/ambiguous/mismatching result is returned without mutation.  - 1. Open Display menu item `TMSZoneMaster` from `Transportation management > Setup > Engines > Zone master`. Verify the explicitly supplied `@companyId`; a captured company is not a default. - 2. Locate exactly the record where `TMSZoneMaster_ZoneMasterCode` (Zone master) equals `@zoneMaster`. Stop on no match, duplicate match or denied access. Read-only inspection never creates or selects a substitute record. - 3. Expand Details under this exact header. Read each detail row using its complete displayed geography/service tuple, not a postal code alone: `TMSZoneMasterDetail_Dimension1` (Service), `TMSZoneMasterDetail_Dimension2` (Original Postal Code), `TMSZoneMasterDetail_Dimension3` (Destination Postal Code From), `TMSZoneMasterDetail_Dimension4` (Destination Postal Code To), `TMSZoneMasterDetail_Dimension5` (Country), `TMSZoneMasterDetail_Zone` (Zone). Compare every explicitly supplied expected row and report overlaps, missing rows or conflicting values without writing. - 4. Read `TMSZoneMaster_ZoneMasterCode` (Zone master) with `@zoneMaster`, `TMSZoneMaster_Name_Edit` (Name) with `@name`, `TMSZoneMaster_ZoneEngineCode_Edit` (Zone engine) with `@zoneEngine`, `TMSZoneMaster_ZoneType` (Zone type) with `@zoneType` without editing the record. - 5. Return the exact scope, displayed values and comparison with every explicitly supplied expected value. Visibility of a column or an empty list is not proof of the requested record.
- `60.60.010.100.440.300` Metadata — ## Scoped inputs  Required context: `@companyId` is a nonempty legal-entity string and `@recordIdentity` carries the complete business identity stated in the chosen operation. Identity/reference strings must be nonempty and references must already exist. Every value assigned by an operation must be explicitly present in its reviewed payload. Descriptions/names are strings; permitted blank strings must be intentional. Expected read-only values are comparisons, not assignments. Preserve false, zero and explicitly permitted null; absence is never an empty string.  Engine code/name, assembly and class are explicit strings from an already deployed approved implementation, never generated code or a provider default. `@default` is a required boolean where assigned; review existing defaults before changing it. Engine type/source type/zone type are explicit control-accepted enum tokens. `@ratingMetadataID` and `@zoneEngine` are existing compatible references. No engine calculation or external provider call is included.  Detail comparison inputs retained: existing string @service, exact strings @originalPostalCode, @destinationPostalCodeFrom, @destinationPostalCodeTo, @country and @zone. Never derive postal-range ordering from numeric coercion or invent geographic defaults.  Exact operation bindings (a named grid/field label is not an invented selector ID):  | Variable | Captured control or scoped visible label | Field | |---|---|---| | `@zoneMaster` | `TMSZoneMaster_ZoneMasterCode` | Zone master | | `@name` | `TMSZoneMaster_Name_Edit` | Name | | `@zoneEngine` | `TMSZoneMaster_ZoneEngineCode_Edit` | Zone engine | | `@zoneType` | `TMSZoneMaster_ZoneType` | Zone type |  ### Open zone masters metadata  Expected result: The actual Metadata command response is recorded for the exact parent record; no parameter value, metadata change or calculation outcome is asserted.  - 1. Open Display `TMSZoneMaster` in explicit `@companyId`. Locate exactly `TMSZoneMaster_ZoneMasterCode` = `@zoneMaster`; stop on no match, multiple matches or denied access. - 2. Read the selected parent identity and its displayed Name before opening Metadata. Confirm this is the intended existing setup record, not another engine with a similar name. - 3. Select the captured `TMSZoneMasterField` (Metadata) command once for that parent. - 4. Record the actual returned Metadata surface/caption or native error and the parent identity carried into it. If the context does not identify the intended parent unambiguously, do not continue on a different record. - 5. Return that navigation result without entering values, answering a guessed dialog, selecting an inferred Save/OK command, deploying an implementation or invoking an engine calculation. Parameter or metadata maintenance is a separate procedure with its own exact field bindings and reviewed inputs.
- `60.60.010.100.440.400` Delete zone master — Open the cached Zone masters page and complete one profile-supported objective: Delete zone master. Stay within captured controls and stop at any uninspected dialog or confirmation boundary.

#### Create and configure equipment record in Dynamics 365 Supply Chain Management (60.60.010.100.450)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Load building > Equipment
- Menu item: TMSEquipment
- Functional area: Functional areas > Operations > Item management > Product information management

Use the cached Equipment page to create, inspect, and maintain the captured equipment record setup fields. Questions to ask include how transportation teams decide when this setup value applies, what exceptions or ownership rules require review, and which downstream planning, rating, routing, or reconciliation work depends on accurate values.

Test cases:

- `60.60.010.100.450.100` Create equipment record — Open the cached Equipment page and complete one profile-supported objective: Create equipment record. Stay within captured controls and stop at any uninspected dialog or confirmation boundary.
- `60.60.010.100.450.200` View equipment record — Open the cached Equipment page and complete one profile-supported objective: View equipment record. Stay within captured controls and stop at any uninspected dialog or confirmation boundary.
- `60.60.010.100.450.300` Delete equipment record — Open the cached Equipment page and complete one profile-supported objective: Delete equipment record. Stay within captured controls and stop at any uninspected dialog or confirmation boundary.

#### Create and configure load building strategy in Dynamics 365 Supply Chain Management (60.60.010.100.460)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Load building > Load building strategies
- Menu item: TMSLoadBuildStrategy
- Functional area: Functional areas > Operations > Item management > Product information management

Use the cached Load building strategies page to create, inspect, and maintain the captured load building strategy setup fields. Questions to ask include how transportation teams decide when this setup value applies, what exceptions or ownership rules require review, and which downstream planning, rating, routing, or reconciliation work depends on accurate values.

Test cases:

- `60.60.010.100.460.100` Create load building strategy — Open the cached Load building strategies page and complete one profile-supported objective: Create load building strategy. Stay within captured controls and stop at any uninspected dialog or confirmation boundary.
- `60.60.010.100.460.200` View load building strategy — Review an approved existing load-building strategy by its displayed Name and Load building strategy class, then compare its derived Description. Respect Grid marking guidance and report absent or ambiguous matches without generating classes or editing the strategy.
- `60.60.010.100.460.300` Generate class list — Open the cached Load building strategies page and complete one profile-supported objective: Generate class list. Stay within captured controls and stop at any uninspected dialog or confirmation boundary.
- `60.60.010.100.460.400` Parameters — Open the cached Load building strategies page and complete one profile-supported objective: Parameters. Stay within captured controls and stop at any uninspected dialog or confirmation boundary.
- `60.60.010.100.460.500` Delete load building strategy — Open the cached Load building strategies page and complete one profile-supported objective: Delete load building strategy. Stay within captured controls and stop at any uninspected dialog or confirmation boundary.

#### Create and configure load building template in Dynamics 365 Supply Chain Management (60.60.010.100.470)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Load building > Load building templates
- Menu item: TMSLoadBuildTemplates
- Functional area: Functional areas > Operations > Item management > Product information management

Use the cached Load building templates page to create, inspect, and maintain the captured load building template setup fields. Questions to ask include how transportation teams decide when this setup value applies, what exceptions or ownership rules require review, and which downstream planning, rating, routing, or reconciliation work depends on accurate values.

Test cases:

- `60.60.010.100.470.100` Create load building template — ## Scoped typed inputs  `@companyId`: required nonempty legal-entity string. Every assignment requires an explicit supplied value of the stated type; omitted values are not cleared or replaced by samples. Preserve zero, false and deliberately allowed null. Reference IDs are exact existing compatible strings; enum inputs must be explicitly selected accepted tokens, never the first option. Code and postal strings retain leading zeros. Profile required:false flags are captured presentation state, not permission to omit a business identity.  Template name and description are strings; `@queryCriteria` is a required typed collection of approved table/field/operator/value/range predicates when query setup is requested, not free-form executable code. Strategy/equipment references and sequence choices are explicit existing values.  Exact writable create/header bindings:  | Supplied variable | Captured control | Field | |---|---|---| | `@loadBuildingTemplateName` | `TMSLoadBuildTemplate_LoadBuildTemplateName` | Load building template name | | `@description` | `TMSLoadBuildTemplate_Description` | Description |  ### Create load building template  BPC L6 sequence ID: `60.60.010.100.470.100` Operation symbolic key: `d6689987c58046v0|60.60.010.100.470.100|create-load-building-template`  Expected result: After an authorized create and independent reopen, the requested header/list row is identified and every supplied header value matches. Child policies, integrations, calculations and downstream business effects are not inferred.  - 1. Open Display menu item `TMSLoadBuildTemplates` from `Transportation management > Setup > Load building > Load building templates` in the explicitly supplied `@companyId`. Confirm the company and page caption before continuing. - 2. Review the complete intended record identity/scope before writing: `TMSLoadBuildTemplate_LoadBuildTemplateName` (Load building template name) = `@loadBuildingTemplateName`. Inspect all matching rows in this company; an exact existing match is a collision, not permission to overwrite or create a duplicate. Resolve ambiguous scope before New. - 3. Review the explicit typed payload and referenced prerequisites; retain existing shared-setting/dependency context. Requiredness and native permissions must be satisfied without invented values or implicit clearing. - 4. Select captured `SystemDefinedNewButton` (New) once for the current header/list scope. Confirm that the intended new row is active before entering its fields; do not reuse a row index from another view. - 5. Set **Load building template name** through `TMSLoadBuildTemplate_LoadBuildTemplateName` to supplied `@loadBuildingTemplateName` in the intended new row. Use the accepted reference/enum value where applicable; if unavailable or read-only in this context, retain the native message rather than substituting a value or Edit route. - 6. Set **Description** through `TMSLoadBuildTemplate_Description` to supplied `@description` in the intended new row. Use the accepted reference/enum value where applicable; if unavailable or read-only in this context, retain the native message rather than substituting a value or Edit route. - 7. Select captured `SystemDefinedSaveButton` (Save) once after reviewing the complete entered payload. Retain any validation or dependency message; do not infer successful persistence from the click or repeat an uncertain save. - 8. Reopen Display menu `TMSLoadBuildTemplates` in the same `@companyId`; identify exactly the requested row/scope using `TMSLoadBuildTemplate_LoadBuildTemplateName` (Load building template name) = `@loadBuildingTemplateName`. Compare every supplied header value through its stated control, including explicit zero/false/allowed null. A missing, ambiguous or different row is a failed comparison, not success.
- `60.60.010.100.470.200` View load building template — ## Scoped typed inputs  `@companyId`: required nonempty legal-entity string. Every assignment requires an explicit supplied value of the stated type; omitted values are not cleared or replaced by samples. Preserve zero, false and deliberately allowed null. Reference IDs are exact existing compatible strings; enum inputs must be explicitly selected accepted tokens, never the first option. Code and postal strings retain leading zeros. Profile required:false flags are captured presentation state, not permission to omit a business identity.  Template name and description are strings; `@queryCriteria` is a required typed collection of approved table/field/operator/value/range predicates when query setup is requested, not free-form executable code. Strategy/equipment references and sequence choices are explicit existing values.  Exact writable create/header bindings:  | Supplied variable | Captured control | Field | |---|---|---| | `@loadBuildingTemplateName` | `TMSLoadBuildTemplate_LoadBuildTemplateName` | Load building template name | | `@description` | `TMSLoadBuildTemplate_Description` | Description |  ### View load building template  BPC L6 sequence ID: `60.60.010.100.470.200` Operation symbolic key: `d6689987c58046v0|60.60.010.100.470.200|view-load-building-template`  Expected result: A same-company, exact-scope field comparison is returned without mutation.  - 1. Open Display menu item `TMSLoadBuildTemplates` from `Transportation management > Setup > Load building > Load building templates` in the explicitly supplied `@companyId`. Confirm the company and page caption before continuing. - 2. Identify exactly the supplied scope using `TMSLoadBuildTemplate_LoadBuildTemplateName` (Load building template name) = `@loadBuildingTemplateName`; compare all returned matches and reject missing/ambiguous targets. - 3. Read without changing the controls: `TMSLoadBuildTemplate_LoadBuildTemplateName` (Load building template name) = `@loadBuildingTemplateName`, `TMSLoadBuildTemplate_Description` (Description) = `@description`. Report field-by-field matches, mismatches and unavailable values; do not invoke New, Save or any action.
- `60.60.010.100.470.300` Edit query — Open the cached Load building templates page and complete one profile-supported objective: Edit query. Stay within captured controls and stop at any uninspected dialog or confirmation boundary.
- `60.60.010.100.470.400` Delete load building template — Open the cached Load building templates page and complete one profile-supported objective: Delete load building template. Stay within captured controls and stop at any uninspected dialog or confirmation boundary.

#### Create and configure transportation status master in Dynamics 365 Supply Chain Management (60.60.010.100.480)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Transportation status masters
- Menu item: TMSTransportationStatusMaster
- Functional area: Functional areas > Operations > Item management > Product information management

Use the cached Transportation status masters page to create, inspect, and maintain the captured transportation status master setup fields. Questions to ask include how transportation teams decide when this setup value applies, what exceptions or ownership rules require review, and which downstream planning, rating, routing, or reconciliation work depends on accurate values.

Test cases:

- `60.60.010.100.480.100` Create transportation status master — Open the cached Transportation status masters page and complete one profile-supported objective: Create transportation status master. Stay within captured controls and stop at any uninspected dialog or confirmation boundary.
- `60.60.010.100.480.200` View transportation status master — Open the cached Transportation status masters page and complete one profile-supported objective: View transportation status master. Stay within captured controls and stop at any uninspected dialog or confirmation boundary.
- `60.60.010.100.480.300` Delete transportation status master — Open the cached Transportation status masters page and complete one profile-supported objective: Delete transportation status master. Stay within captured controls and stop at any uninspected dialog or confirmation boundary.

### Plan inbound transportation loads in Dynamics 365 Supply Chain Management (60.60.010.125)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Planning > Load planning workbench
- Menu item: WHSLoadPlanningWorkbench
- Functional area: Functional areas > Operations > Procurement > Procurement planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/transportation/create-bill-of-lading; https://learn.microsoft.com/dynamics365/supply-chain/transportation/plan-loads-hub-consolidation; https://learn.microsoft.com/dynamics365/supply-chain/transportation/reconcile-freight-transportation-management; https://learn.microsoft.com/dynamics365/supply-chain/transportation/tasks/set-up-appointment-load; https://learn.microsoft.com/dynamics365/supply-chain/transportation/tasks/set-up-transportation-tender; https://learn.microsoft.com/dynamics365/supply-chain/transportation/transportation-management-overview; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/batch-release-of-partially-reserved-transfer-orders; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/confirm-and-transfer; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/inbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/load-receive-complete; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/release-to-warehouse-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/use-load-planning-workbench-plan-loads-shipments

Planning transportation loads involves grouping sales, purchase, or transfer order lines into loads for efficient transportation. This process leverages the Inbound load planning workbench to consolidate items based on various criteria, optimize routes, and manage shipment execution.

#### Plan inbound transportation loads in Dynamics 365 Supply Chain Management (60.60.010.125.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Planning > Load planning workbench
- Menu item: WHSLoadPlanningWorkbench
- Functional area: Functional areas > Operations > Procurement > Procurement planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/transportation/create-bill-of-lading; https://learn.microsoft.com/dynamics365/supply-chain/transportation/plan-loads-hub-consolidation; https://learn.microsoft.com/dynamics365/supply-chain/transportation/reconcile-freight-transportation-management; https://learn.microsoft.com/dynamics365/supply-chain/transportation/tasks/set-up-appointment-load; https://learn.microsoft.com/dynamics365/supply-chain/transportation/tasks/set-up-transportation-tender; https://learn.microsoft.com/dynamics365/supply-chain/transportation/transportation-management-overview; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/batch-release-of-partially-reserved-transfer-orders; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/confirm-and-transfer; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/inbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/load-receive-complete; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/release-to-warehouse-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/use-load-planning-workbench-plan-loads-shipments

Set up and use planning inbound transportation loads in Dynamics 365 Supply Chain Management. Questions to ask include how loads are planned, rated, and routed and which carriers are used. Listen for indicators such as multi-stop routes, appointment scheduling, freight audit, and accessorial charges.

Test cases:

- `60.60.010.125.100.100` Create a inbound load — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.60.010.125.100.200` View a inbound load — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.60.010.125.100.300` Update a inbound load — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure carrier transportation status in Dynamics 365 Supply Chain Management (60.60.010.125.410)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Carriers > Carrier transportation status
- Menu item: TMSCarrierTransportationStatus
- Functional area: Functional areas > Operations > Procurement > Procurement planning

Use the cached Carrier transportation statuses page to create, inspect, and maintain the captured carrier transportation status setup fields. Questions to ask include how transportation teams decide when this setup value applies, what exceptions or ownership rules require review, and which downstream planning, rating, routing, or reconciliation work depends on accurate values.

Test cases:

- `60.60.010.125.410.100` Create carrier transportation status — Open the cached Carrier transportation statuses page and complete one profile-supported objective: Create carrier transportation status. Stay within captured controls and stop at any uninspected dialog or confirmation boundary.
- `60.60.010.125.410.200` View carrier transportation status — Open the cached Carrier transportation statuses page and complete one profile-supported objective: View carrier transportation status. Stay within captured controls and stop at any uninspected dialog or confirmation boundary.
- `60.60.010.125.410.300` Delete carrier transportation status — Open the cached Carrier transportation statuses page and complete one profile-supported objective: Delete carrier transportation status. Stay within captured controls and stop at any uninspected dialog or confirmation boundary.

#### Create and configure transportation template in Dynamics 365 Supply Chain Management (60.60.010.125.420)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Carriers > Transportation templates
- Menu item: TMSTransportationTemplate
- Functional area: Functional areas > Operations > Procurement > Procurement planning

Use the cached Transportation templates page to create, inspect, and maintain the captured transportation template setup fields. Questions to ask include how transportation teams decide when this setup value applies, what exceptions or ownership rules require review, and which downstream planning, rating, routing, or reconciliation work depends on accurate values.

Test cases:

- `60.60.010.125.420.100` Create transportation template — ## Scoped inputs  Required context: `@companyId` is a nonempty legal-entity string and `@recordIdentity` carries the complete business identity stated in the chosen operation. Identity/reference strings must be nonempty and references must already exist. Every value assigned by an operation must be explicitly present in its reviewed payload. Descriptions/names are strings; permitted blank strings must be intentional. Expected read-only values are comparisons, not assignments. Preserve false, zero and explicitly permitted null; absence is never an empty string.  Retained applicability requirements `@shippingCarrier`, `@carrierGroup`, `@carrierService` and `@routePlan` are explicit existing strings used only for comparison with the observed links. They are not written to links.  Exact operation bindings (a named grid/field label is not an invented selector ID):  | Variable | Captured control or scoped visible label | Field | |---|---|---| | `@transportationTemplateID` | `TMSTransportationTemplate_TransportationTemplateId` | Transportation template ID | | `@name` | `TMSTransportationTemplate_Name` | Name |  ### Create Transportation templates  Expected result: The newly requested setup record is read back by its business identity with all supplied values; dependent transaction or calculation success is not implied.  - 1. Open Display menu item `TMSTransportationTemplate` from `Transportation management > Setup > Carriers > Transportation templates`. Verify the explicitly supplied `@companyId`; a captured company is not a default. - 2. Check the requested business identity before creating: `TMSTransportationTemplate_TransportationTemplateId` (Transportation template ID) equals `@transportationTemplateID`. Stop on a collision or uncertain identity without modifying an existing row. - 3. Select `SystemDefinedNewButton` (New) for a new header row. - 4. Set `TMSTransportationTemplate_TransportationTemplateId` (Transportation template ID) to the explicitly supplied `@transportationTemplateID`. - 5. Set `TMSTransportationTemplate_Name` (Name) to the explicitly supplied `@name`. - 6. Select `SystemDefinedSaveButton` (Save) once. Report any validation error without changing the reviewed payload or repeating the write. - 7. Leave and reopen this same page in the same company. Locate exactly `TMSTransportationTemplate_TransportationTemplateId` (Transportation template ID) equals `@transportationTemplateID` and compare `TMSTransportationTemplate_TransportationTemplateId` (Transportation template ID) with `@transportationTemplateID`, `TMSTransportationTemplate_Name` (Name) with `@name` with the reviewed input values. Count only a same-key matching read-back as persistence; Save alone is not success. Report missing, ambiguous or mismatching records without another write.
- `60.60.010.125.420.200` View transportation template — ## Scoped inputs  Required context: `@companyId` is a nonempty legal-entity string and `@recordIdentity` carries the complete business identity stated in the chosen operation. Identity/reference strings must be nonempty and references must already exist. Every value assigned by an operation must be explicitly present in its reviewed payload. Descriptions/names are strings; permitted blank strings must be intentional. Expected read-only values are comparisons, not assignments. Preserve false, zero and explicitly permitted null; absence is never an empty string.  Retained applicability requirements `@shippingCarrier`, `@carrierGroup`, `@carrierService` and `@routePlan` are explicit existing strings used only for comparison with the observed links. They are not written to links.  Exact operation bindings (a named grid/field label is not an invented selector ID):  | Variable | Captured control or scoped visible label | Field | |---|---|---| | `@transportationTemplateID` | `TMSTransportationTemplate_TransportationTemplateId` | Transportation template ID | | `@name` | `TMSTransportationTemplate_Name` | Name |  ### View Transportation templates  Expected result: The requested record and displayed values are identified and compared, or an exact missing/ambiguous/mismatching result is returned without mutation.  - 1. Open Display menu item `TMSTransportationTemplate` from `Transportation management > Setup > Carriers > Transportation templates`. Verify the explicitly supplied `@companyId`; a captured company is not a default. - 2. Locate exactly the record where `TMSTransportationTemplate_TransportationTemplateId` (Transportation template ID) equals `@transportationTemplateID`. Stop on no match, duplicate match or denied access. Read-only inspection never creates or selects a substitute record. - 3. Expand Shipper. Read Shipping carrier, Carrier group, Carrier service and Route plan using TMSTransportationTemplate_ShipCarrierCode, _ShipCarrierGroupCode, _ShipCarrierServiceCode and _ShipRoutePlanCode link values without assigning to or following the links. Compare `TMSTransportationTemplate_ShipCarrierCode` with `@shippingCarrier`, `TMSTransportationTemplate_ShipCarrierGroupCode` with `@carrierGroup`, `TMSTransportationTemplate_ShipCarrierServiceCode` with `@carrierService` and `TMSTransportationTemplate_ShipRoutePlanCode` with `@routePlan` only for explicitly supplied expectations. Resolve each displayed identity under this exact template; a matching display caption alone is not proof of the reference. Return every requested unmatched or unavailable reference, rather than inheriting the carrier/service from another template. - 4. Read `TMSTransportationTemplate_TransportationTemplateId` (Transportation template ID) with `@transportationTemplateID`, `TMSTransportationTemplate_Name` (Name) with `@name` without editing the record. - 5. Return the exact scope, displayed values and comparison with every explicitly supplied expected value. Visibility of a column or an empty list is not proof of the requested record.
- `60.60.010.125.420.300` Delete transportation template — Open the cached Transportation templates page and complete one profile-supported objective: Delete transportation template. Stay within captured controls and stop at any uninspected dialog or confirmation boundary.

#### Create and configure generic engine in Dynamics 365 Supply Chain Management (60.60.010.125.430)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Engines > Generic engine
- Menu item: TMSGenericEngine
- Functional area: Functional areas > Operations > Procurement > Procurement planning

Use the cached Generic engines page to create, inspect, and maintain the captured generic engine setup fields. Questions to ask include how transportation teams decide when this setup value applies, what exceptions or ownership rules require review, and which downstream planning, rating, routing, or reconciliation work depends on accurate values.

Test cases:

- `60.60.010.125.430.100` Create generic engine — ## Scoped inputs  Required context: `@companyId` is a nonempty legal-entity string and `@recordIdentity` carries the complete business identity stated in the chosen operation. Identity/reference strings must be nonempty and references must already exist. Every value assigned by an operation must be explicitly present in its reviewed payload. Descriptions/names are strings; permitted blank strings must be intentional. Expected read-only values are comparisons, not assignments. Preserve false, zero and explicitly permitted null; absence is never an empty string.  Engine code/name, assembly and class are explicit strings from an already deployed approved implementation, never generated code or a provider default. `@default` is a required boolean where assigned; review existing defaults before changing it. Engine type/source type/zone type are explicit control-accepted enum tokens. `@ratingMetadataID` and `@zoneEngine` are existing compatible references. No engine calculation or external provider call is included.  Exact operation bindings (a named grid/field label is not an invented selector ID):  | Variable | Captured control or scoped visible label | Field | |---|---|---| | `@genericEngine` | `TMSGenericEngine_GenericEngineCode` | Generic engine | | `@name` | `TMSGenericEngine_Name` | Name | | `@engineType` | `TMSGenericEngine_Engine` | Engine type | | `@default` | `TMSGenericEngine_Default` | Default | | `@engineAssembly` | `TMSGenericEngine_EngineAssembly` | Engine assembly | | `@engineClass` | `TMSGenericEngine_EngineType` | Engine class | | `@sourceType` | `TMSGenericEngine_EngineTypeSource` | Source Type |  ### Create Generic engines  Expected result: The newly requested setup record is read back by its business identity with all supplied values; dependent transaction or calculation success is not implied.  - 1. Open Display menu item `TMSGenericEngine` from `Transportation management > Setup > Engines > Generic engine`. Verify the explicitly supplied `@companyId`; a captured company is not a default. - 2. Check the requested business identity before creating: `TMSGenericEngine_GenericEngineCode` (Generic engine) equals `@genericEngine`. Stop on a collision or uncertain identity without modifying an existing row. - 3. Select `SystemDefinedNewButton` (New) for a new header row. - 4. Set `TMSGenericEngine_GenericEngineCode` (Generic engine) to the explicitly supplied `@genericEngine`. - 5. Set `TMSGenericEngine_Name` (Name) to the explicitly supplied `@name`. - 6. Set `TMSGenericEngine_Engine` (Engine type) to the explicitly supplied `@engineType`. - 7. Set `TMSGenericEngine_Default` (Default) to the explicitly supplied `@default`. - 8. Set `TMSGenericEngine_EngineAssembly` (Engine assembly) to the explicitly supplied `@engineAssembly`. - 9. Set `TMSGenericEngine_EngineType` (Engine class) to the explicitly supplied `@engineClass`. - 10. Set `TMSGenericEngine_EngineTypeSource` (Source Type) to the explicitly supplied `@sourceType`. - 11. Select `SystemDefinedSaveButton` (Save) once. Report any validation error without changing the reviewed payload or repeating the write. - 12. Leave and reopen this same page in the same company. Locate exactly `TMSGenericEngine_GenericEngineCode` (Generic engine) equals `@genericEngine` and compare `TMSGenericEngine_GenericEngineCode` (Generic engine) with `@genericEngine`, `TMSGenericEngine_Name` (Name) with `@name`, `TMSGenericEngine_Engine` (Engine type) with `@engineType`, `TMSGenericEngine_Default` (Default) with `@default`, `TMSGenericEngine_EngineAssembly` (Engine assembly) with `@engineAssembly`, `TMSGenericEngine_EngineType` (Engine class) with `@engineClass`, `TMSGenericEngine_EngineTypeSource` (Source Type) with `@sourceType` with the reviewed input values. Count only a same-key matching read-back as persistence; Save alone is not success. Report missing, ambiguous or mismatching records without another write.
- `60.60.010.125.430.200` View generic engine — ## Scoped inputs  Required context: `@companyId` is a nonempty legal-entity string and `@recordIdentity` carries the complete business identity stated in the chosen operation. Identity/reference strings must be nonempty and references must already exist. Every value assigned by an operation must be explicitly present in its reviewed payload. Descriptions/names are strings; permitted blank strings must be intentional. Expected read-only values are comparisons, not assignments. Preserve false, zero and explicitly permitted null; absence is never an empty string.  Engine code/name, assembly and class are explicit strings from an already deployed approved implementation, never generated code or a provider default. `@default` is a required boolean where assigned; review existing defaults before changing it. Engine type/source type/zone type are explicit control-accepted enum tokens. `@ratingMetadataID` and `@zoneEngine` are existing compatible references. No engine calculation or external provider call is included.  Exact operation bindings (a named grid/field label is not an invented selector ID):  | Variable | Captured control or scoped visible label | Field | |---|---|---| | `@genericEngine` | `TMSGenericEngine_GenericEngineCode` | Generic engine | | `@name` | `TMSGenericEngine_Name` | Name | | `@engineType` | `TMSGenericEngine_Engine` | Engine type | | `@default` | `TMSGenericEngine_Default` | Default | | `@engineAssembly` | `TMSGenericEngine_EngineAssembly` | Engine assembly | | `@engineClass` | `TMSGenericEngine_EngineType` | Engine class | | `@sourceType` | `TMSGenericEngine_EngineTypeSource` | Source Type |  ### View Generic engines  Expected result: The requested record and displayed values are identified and compared, or an exact missing/ambiguous/mismatching result is returned without mutation.  - 1. Open Display menu item `TMSGenericEngine` from `Transportation management > Setup > Engines > Generic engine`. Verify the explicitly supplied `@companyId`; a captured company is not a default. - 2. Locate exactly the record where `TMSGenericEngine_GenericEngineCode` (Generic engine) equals `@genericEngine`. Stop on no match, duplicate match or denied access. Read-only inspection never creates or selects a substitute record. - 3. Read `TMSGenericEngine_GenericEngineCode` (Generic engine) with `@genericEngine`, `TMSGenericEngine_Name` (Name) with `@name`, `TMSGenericEngine_Engine` (Engine type) with `@engineType`, `TMSGenericEngine_Default` (Default) with `@default`, `TMSGenericEngine_EngineAssembly` (Engine assembly) with `@engineAssembly`, `TMSGenericEngine_EngineType` (Engine class) with `@engineClass`, `TMSGenericEngine_EngineTypeSource` (Source Type) with `@sourceType` without editing the record. - 4. Return the exact scope, displayed values and comparison with every explicitly supplied expected value. Visibility of a column or an empty list is not proof of the requested record.
- `60.60.010.125.430.300` Parameters — ## Scoped inputs  Required context: `@companyId` is a nonempty legal-entity string and `@recordIdentity` carries the complete business identity stated in the chosen operation. Identity/reference strings must be nonempty and references must already exist. Every value assigned by an operation must be explicitly present in its reviewed payload. Descriptions/names are strings; permitted blank strings must be intentional. Expected read-only values are comparisons, not assignments. Preserve false, zero and explicitly permitted null; absence is never an empty string.  Engine code/name, assembly and class are explicit strings from an already deployed approved implementation, never generated code or a provider default. `@default` is a required boolean where assigned; review existing defaults before changing it. Engine type/source type/zone type are explicit control-accepted enum tokens. `@ratingMetadataID` and `@zoneEngine` are existing compatible references. No engine calculation or external provider call is included.  Exact operation bindings (a named grid/field label is not an invented selector ID):  | Variable | Captured control or scoped visible label | Field | |---|---|---| | `@genericEngine` | `TMSGenericEngine_GenericEngineCode` | Generic engine | | `@name` | `TMSGenericEngine_Name` | Name | | `@engineType` | `TMSGenericEngine_Engine` | Engine type | | `@default` | `TMSGenericEngine_Default` | Default | | `@engineAssembly` | `TMSGenericEngine_EngineAssembly` | Engine assembly | | `@engineClass` | `TMSGenericEngine_EngineType` | Engine class | | `@sourceType` | `TMSGenericEngine_EngineTypeSource` | Source Type |  ### Open generic engines parameters  Expected result: The actual Parameters command response is recorded for the exact parent record; no parameter value, metadata change or calculation outcome is asserted.  - 1. Open Display `TMSGenericEngine` in explicit `@companyId`. Locate exactly `TMSGenericEngine_GenericEngineCode` = `@genericEngine`; stop on no match, multiple matches or denied access. - 2. Read the selected parent identity and its displayed Name before opening Parameters. Confirm this is the intended existing setup record, not another engine with a similar name. - 3. Select the captured `TMSEngineParameters` (Parameters) command once for that parent. - 4. Record the actual returned Parameters surface/caption or native error and the parent identity carried into it. If the context does not identify the intended parent unambiguously, do not continue on a different record. - 5. Return that navigation result without entering values, answering a guessed dialog, selecting an inferred Save/OK command, deploying an implementation or invoking an engine calculation. Parameter or metadata maintenance is a separate procedure with its own exact field bindings and reviewed inputs.
- `60.60.010.125.430.400` Delete generic engine — Open the cached Generic engines page and complete one profile-supported objective: Delete generic engine. Stay within captured controls and stop at any uninspected dialog or confirmation boundary.

### Dispatch inbound loads for purchased fleet equipment in NAXT365 (60.60.010.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > Transportation management
- References: https://marketplace.microsoft.com/en-us/product/xapt.16ef281f-c220-4739-b8e9-7f45644b419c?tab=overview
- Partner references: https://xapt.com/our-solutions/naxt-features/rental/

### Dispatch loads for fleet equipment supplier returns in NAXT365 (60.60.010.701)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > Transportation management
- References: https://marketplace.microsoft.com/en-us/product/xapt.16ef281f-c220-4739-b8e9-7f45644b419c?tab=overview
- Partner references: https://xapt.com/our-solutions/naxt-features/rental/

### Dispatch loads for internal fleet equipment transfers in NAXT365 (60.60.010.702)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > Transportation management
- References: https://marketplace.microsoft.com/en-us/product/xapt.16ef281f-c220-4739-b8e9-7f45644b419c?tab=overview
- Partner references: https://xapt.com/our-solutions/naxt-features/rental/

### Dispatch loads for fleet equipment sales in NAXT365 (60.60.010.703)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > Transportation management
- References: https://marketplace.microsoft.com/en-us/product/xapt.16ef281f-c220-4739-b8e9-7f45644b419c?tab=overview
- Partner references: https://xapt.com/our-solutions/naxt-features/rental/

### Dispatch collection loads for fleet equipment sales returns in NAXT365 (60.60.010.704)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > Transportation management
- References: https://marketplace.microsoft.com/en-us/product/xapt.16ef281f-c220-4739-b8e9-7f45644b419c?tab=overview
- Partner references: https://xapt.com/our-solutions/naxt-features/rental/

## Rate loads (60.60.020.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 4.4.4.1 Plan, transport, and deliver outbound product
- Functional area: Business process catalog > Inventory to deliver

Determine transportation charges for loads by applying rate engines, rating profiles, and carrier contracts so that freight cost is calculated and available for planning, customer charges, and freight reconciliation.

### Rate transportation loads in Dynamics 365 Supply Chain Management (60.60.020.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Planning > Load planning workbench
- Menu item: WHSLoadPlanningWorkbench
- Functional area: Functional areas > Operations > Service operations > Service planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/transportation/create-bill-of-lading; https://learn.microsoft.com/dynamics365/supply-chain/transportation/plan-loads-hub-consolidation; https://learn.microsoft.com/dynamics365/supply-chain/transportation/reconcile-freight-transportation-management; https://learn.microsoft.com/dynamics365/supply-chain/transportation/tasks/set-up-appointment-load; https://learn.microsoft.com/dynamics365/supply-chain/transportation/tasks/set-up-transportation-tender; https://learn.microsoft.com/dynamics365/supply-chain/transportation/transportation-management-overview; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/batch-release-of-partially-reserved-transfer-orders; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/confirm-and-transfer; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/inbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/load-receive-complete; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/release-to-warehouse-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/use-load-planning-workbench-plan-loads-shipments

Rate transportation loads in Dynamics 365 Supply Chain Management by applying rate engines and carrier contracts to calculate freight cost for planned loads.

#### Create and configure carrier accessorial charges in Dynamics 365 Supply Chain Management (60.60.020.100.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Rating > Carrier accessorial charges
- Menu item: &mi=Display:TMSCarrierAccessorial
- Functional area: Functional areas > Operations > Service operations > Service planning

Create and configure carrier accessorial charges using only the captured Carrier accessorial charges setup surface. During discovery, ask who owns the captured values, when changes are approved, and which combinations are permitted. Listen for duplicate records, conflicting values, unclear ownership, and changes maintained outside the application.

Test cases:

- `60.60.020.100.010.100` Create a carrier accessorial charge — From the Dynamics 365 home page, create the approved carrier accessorial mapping in the supplied legal entity. Confirm the new identifier and referenced carrier/service/master context, use actual New and seven captured header controls, Save once and reopen to compare every supplied value. Creating this mapping does not create accessorial assignments, master charges or freight transactions.

#### Create and configure carrier service accounts in Dynamics 365 Supply Chain Management (60.60.020.100.020)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Rating > Carrier service account
- Menu item: &mi=Display:TMSShippingCarrierCustomerAccountCriteria
- Functional area: Functional areas > Operations > Service operations > Service planning

Create and configure carrier service accounts using only the captured Carrier service account setup surface. During discovery, ask who owns the captured values, when changes are approved, and which combinations are permitted. Listen for duplicate records, conflicting values, unclear ownership, and changes maintained outside the application.

Test cases:

- `60.60.020.100.020.100` Create a carrier service account — ## Scoped typed inputs  `@companyId`: required nonempty legal-entity string. Every assignment requires an explicit supplied value of the stated type; omitted values are not cleared or replaced by samples. Preserve zero, false and deliberately allowed null. Reference IDs are exact existing compatible strings; enum inputs must be explicitly selected accepted tokens, never the first option. Code and postal strings retain leading zeros. Profile required:false flags are captured presentation state, not permission to omit a business identity.  Carrier and service are exact existing references; `@site`/`@warehouse` are comparison strings for captured Link controls, not editable bindings. Account number is a supplied string, never inferred credentials; its owning input is required to complete the service-account setup.  Exact writable create/header bindings:  | Supplied variable | Captured control | Field | |---|---|---| | `@shippingCarrier` | `TMSShippingCarrierCustomerAccountCriteria_CarrierCode` | Shipping carrier | | `@carrierService` | `TMSShippingCarrierCustomerAccountCriteria_CarrierServiceCode` | Carrier service |  Retained child/display comparison bindings; not header assignments:  | Supplied variable | Captured control | Field | |---|---|---| | `@site` | `TMSShippingCarrierCustomerAccountCriteria_InventSiteId` | Site | | `@warehouse` | `TMSShippingCarrierCustomerAccountCriteria_InventLocationId` | Warehouse |  ### Create a carrier service account  Compatibility selector: `create-carrier-service-account` BPC L6 sequence ID: `60.60.020.100.020.100` Operation symbolic key: `d6689987c58060v0|60.60.020.100.1100.100|create-a-carrier-service-account`  Expected result: After an authorized create and independent reopen, the requested header/list row is identified and every supplied header value matches. Child policies, integrations, calculations and downstream business effects are not inferred.  - 1. Open Display menu item `TMSShippingCarrierCustomerAccountCriteria` from `Transportation management > Setup > Rating > Carrier service account` in the explicitly supplied `@companyId`. Confirm the company and page caption before continuing. - 2. Review the complete intended record identity/scope before writing: `TMSShippingCarrierCustomerAccountCriteria_CarrierCode` (Shipping carrier) = `@shippingCarrier`, `TMSShippingCarrierCustomerAccountCriteria_CarrierServiceCode` (Carrier service) = `@carrierService`. Inspect all matching rows in this company; an exact existing match is a collision, not permission to overwrite or create a duplicate. Resolve ambiguous scope before New. - 3. Review the explicit typed payload and referenced prerequisites; retain existing shared-setting/dependency context. Requiredness and native permissions must be satisfied without invented values or implicit clearing. - 4. Select captured `SystemDefinedNewButton` (New) once for the current header/list scope. Confirm that the intended new row is active before entering its fields; do not reuse a row index from another view. - 5. Set **Shipping carrier** through `TMSShippingCarrierCustomerAccountCriteria_CarrierCode` to supplied `@shippingCarrier` in the intended new row. Use the accepted reference/enum value where applicable; if unavailable or read-only in this context, retain the native message rather than substituting a value or Edit route. - 6. Set **Carrier service** through `TMSShippingCarrierCustomerAccountCriteria_CarrierServiceCode` to supplied `@carrierService` in the intended new row. Use the accepted reference/enum value where applicable; if unavailable or read-only in this context, retain the native message rather than substituting a value or Edit route. - 7. Select captured `SystemDefinedSaveButton` (Save) once after reviewing the complete entered payload. Retain any validation or dependency message; do not infer successful persistence from the click or repeat an uncertain save. - 8. Reopen Display menu `TMSShippingCarrierCustomerAccountCriteria` in the same `@companyId`; identify exactly the requested row/scope using `TMSShippingCarrierCustomerAccountCriteria_CarrierCode` (Shipping carrier) = `@shippingCarrier`, `TMSShippingCarrierCustomerAccountCriteria_CarrierServiceCode` (Carrier service) = `@carrierService`. Compare every supplied header value through its stated control, including explicit zero/false/allowed null. A missing, ambiguous or different row is a failed comparison, not success. - 9. Keep the required child/detail values separate from the header. Inspect the captured detail/display controls under the selected header for comparison: `TMSShippingCarrierCustomerAccountCriteria_InventSiteId` (Site) = `@site`, `TMSShippingCarrierCustomerAccountCriteria_InventLocationId` (Warehouse) = `@warehouse`. Header registration does not create child rows or prove their values were saved.

#### Create and configure transportation discount rates in Dynamics 365 Supply Chain Management (60.60.020.100.030)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Rating > Discounts
- Menu item: &mi=Display:TMSDiscountTable
- Functional area: Functional areas > Operations > Service operations > Service planning

Create and configure transportation discount rates using only the captured Transportation discount rates setup surface. During discovery, ask who owns the captured values, when changes are approved, and which combinations are permitted. Listen for duplicate records, conflicting values, unclear ownership, and changes maintained outside the application.

Test cases:

- `60.60.020.100.030.100` Create a transportation discount rate — ## Scoped typed inputs  `@companyId`: required nonempty legal-entity string. Every assignment requires an explicit supplied value of the stated type; omitted values are not cleared or replaced by samples. Preserve zero, false and deliberately allowed null. Reference IDs are exact existing compatible strings; enum inputs must be explicitly selected accepted tokens, never the first option. Code and postal strings retain leading zeros. Profile required:false flags are captured presentation state, not permission to omit a business identity.  Direction/discount type are explicit accepted enums; remaining fields are existing reference strings. A supplied discount decimal must declare percentage or fixed-amount basis and currency where applicable; zero is valid. Customer/date/dimension/destination criteria are explicit typed requirements, not default all-customer scope.  Exact writable create/header bindings:  | Supplied variable | Captured control | Field | |---|---|---| | `@direction` | `TMSDiscountTable_Direction` | Direction | | `@discountType` | `TMSDiscountTable_DiscountType` | Discount type | | `@shippingCarrier` | `TMSDiscountTable_CarrierCode` | Shipping carrier | | `@carrierService` | `TMSDiscountTable_CarrierServiceCode` | Carrier service | | `@deliveryTerms` | `TMSDiscountTable_FreightTermCode` | Delivery terms | | `@site` | `TMSDiscountTable_InventSiteId` | Site | | `@warehouse` | `TMSDiscountTable_InventLocationId` | Warehouse |  ### Create a transportation discount rate  Compatibility selector: `create-transportation-discount-rates` BPC L6 sequence ID: `60.60.020.100.030.100` Operation symbolic key: `d6689987c58061v0|60.60.020.100.1200.100|create-a-transportation-discount-rate`  Expected result: After an authorized create and independent reopen, the requested header/list row is identified and every supplied header value matches. Child policies, integrations, calculations and downstream business effects are not inferred.  - 1. Open Display menu item `TMSDiscountTable` from `Transportation management > Setup > Rating > Discounts` in the explicitly supplied `@companyId`. Confirm the company and page caption before continuing. - 2. Review the complete intended record identity/scope before writing: `TMSDiscountTable_Direction` (Direction) = `@direction`, `TMSDiscountTable_DiscountType` (Discount type) = `@discountType`, `TMSDiscountTable_CarrierCode` (Shipping carrier) = `@shippingCarrier`, `TMSDiscountTable_CarrierServiceCode` (Carrier service) = `@carrierService`, `TMSDiscountTable_FreightTermCode` (Delivery terms) = `@deliveryTerms`, `TMSDiscountTable_InventSiteId` (Site) = `@site`, `TMSDiscountTable_InventLocationId` (Warehouse) = `@warehouse`. Inspect all matching rows in this company; an exact existing match is a collision, not permission to overwrite or create a duplicate. Resolve ambiguous scope before New. - 3. Review the explicit typed payload and referenced prerequisites; retain existing shared-setting/dependency context. Requiredness and native permissions must be satisfied without invented values or implicit clearing. - 4. Select captured `SystemDefinedNewButton` (New) once for the current header/list scope. Confirm that the intended new row is active before entering its fields; do not reuse a row index from another view. - 5. Set **Direction** through `TMSDiscountTable_Direction` to supplied `@direction` in the intended new row. Use the accepted reference/enum value where applicable; if unavailable or read-only in this context, retain the native message rather than substituting a value or Edit route. - 6. Set **Discount type** through `TMSDiscountTable_DiscountType` to supplied `@discountType` in the intended new row. Use the accepted reference/enum value where applicable; if unavailable or read-only in this context, retain the native message rather than substituting a value or Edit route. - 7. Set **Shipping carrier** through `TMSDiscountTable_CarrierCode` to supplied `@shippingCarrier` in the intended new row. Use the accepted reference/enum value where applicable; if unavailable or read-only in this context, retain the native message rather than substituting a value or Edit route. - 8. Set **Carrier service** through `TMSDiscountTable_CarrierServiceCode` to supplied `@carrierService` in the intended new row. Use the accepted reference/enum value where applicable; if unavailable or read-only in this context, retain the native message rather than substituting a value or Edit route. - 9. Set **Delivery terms** through `TMSDiscountTable_FreightTermCode` to supplied `@deliveryTerms` in the intended new row. Use the accepted reference/enum value where applicable; if unavailable or read-only in this context, retain the native message rather than substituting a value or Edit route. - 10. Set **Site** through `TMSDiscountTable_InventSiteId` to supplied `@site` in the intended new row. Use the accepted reference/enum value where applicable; if unavailable or read-only in this context, retain the native message rather than substituting a value or Edit route. - 11. Set **Warehouse** through `TMSDiscountTable_InventLocationId` to supplied `@warehouse` in the intended new row. Use the accepted reference/enum value where applicable; if unavailable or read-only in this context, retain the native message rather than substituting a value or Edit route. - 12. Select captured `SystemDefinedSaveButton` (Save) once after reviewing the complete entered payload. Retain any validation or dependency message; do not infer successful persistence from the click or repeat an uncertain save. - 13. Reopen Display menu `TMSDiscountTable` in the same `@companyId`; identify exactly the requested row/scope using `TMSDiscountTable_Direction` (Direction) = `@direction`, `TMSDiscountTable_DiscountType` (Discount type) = `@discountType`, `TMSDiscountTable_CarrierCode` (Shipping carrier) = `@shippingCarrier`, `TMSDiscountTable_CarrierServiceCode` (Carrier service) = `@carrierService`, `TMSDiscountTable_FreightTermCode` (Delivery terms) = `@deliveryTerms`, `TMSDiscountTable_InventSiteId` (Site) = `@site`, `TMSDiscountTable_InventLocationId` (Warehouse) = `@warehouse`. Compare every supplied header value through its stated control, including explicit zero/false/allowed null. A missing, ambiguous or different row is a failed comparison, not success.

#### Create and configure hub accessorial charges in Dynamics 365 Supply Chain Management (60.60.020.100.040)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Rating > Hub accessorial charges
- Menu item: &mi=Display:TMSHubAccessorial
- Functional area: Functional areas > Operations > Service operations > Service planning

Create and configure hub accessorial charges using only the captured Hub accessorial charges setup surface. During discovery, ask who owns the captured values, when changes are approved, and which combinations are permitted. Listen for duplicate records, conflicting values, unclear ownership, and changes maintained outside the application.

Test cases:

- `60.60.020.100.040.100` Create a hub accessorial charge — - 1. Open Hub accessorial charges in the requested company: Open Display TMSHubAccessorial from Transportation management > Setup > Rating > Hub accessorial charges in the explicitly supplied company, not captured USMF by default. - 2. Check the requested hub accessorial identity: Compare TMSHubAccessorial_HubAccessorialId with @hubAccessorialID in the requested company; resolve an existing/ambiguous match before duplicate creation. - 3. Start the requested hub accessorial row: Select captured SystemDefinedNewButton (New) once for header/list scope. - 4. Enter hub accessorial identity and route position: Enter TMSHubAccessorial_HubAccessorialId=@hubAccessorialID, TMSHubAccessorial_HubMasterCode=@hub and TMSHubAccessorial_HubPosition=@hubPosition from the actual request. Do not select an arbitrary hub/position. - 5. Associate the supplied accessorial and billing identifiers: Set TMSHubAccessorial_AccessorialMasterCode=@accessorialMaster; apply separately supplied TMSHubAccessorial_BillingGroupId=@billingGroupID and TMSHubAccessorial_ExternalCode=@externalCode without inventing defaults. - 6. Save and compare the same hub accessorial row: Use SystemDefinedSaveButton once; retain validation messages. Reopen in the same company, resolve @hubAccessorialID and compare hub, position, accessorial, billing and external-code values. No freight-charge calculation is implied.

#### Create and configure miscellaneous charges in Dynamics 365 Supply Chain Management (60.60.020.100.050)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Rating > Miscellaneous charges
- Menu item: &mi=Display:TMSMiscellaneousCharge
- Functional area: Functional areas > Operations > Service operations > Service planning

Create and configure miscellaneous charges using only the captured Miscellaneous charges setup surface. During discovery, ask who owns the captured values, when changes are approved, and which combinations are permitted. Listen for duplicate records, conflicting values, unclear ownership, and changes maintained outside the application.

Test cases:

- `60.60.020.100.050.100` Create a miscellaneous charge — - 1. Resolve miscellaneous charge scope: Open TMSMiscellaneousCharge in the supplied company; review charge/module/type and all supplied criteria/date dimensions together. Charges code alone is not assumed to be a unique database key. - 2. Start a miscellaneous charge configuration: Select captured SystemDefinedNewButton once after resolving an existing/ambiguous matching combination. - 3. Enter the charge classification: Set TMSMiscellaneousCharge_MiscellaneousChargeCode=@chargesCode, TMSMiscellaneousCharge_ModuleType=@chargesModule, TMSMiscellaneousCharge_MiscChargeType=@miscellaneousChargeType and TMSMiscellaneousCharge_MarkupCategory=@category from the explicit request. - 4. Enter applicable service and account criteria: Use the exact supplied values for TMSMiscellaneousCharge_AccessorialMasterCode, TMSMiscellaneousCharge_CarrierCode, TMSMiscellaneousCharge_CarrierServiceCode and TMSMiscellaneousCharge_CustomerInvoiceCode (@accessorialMaster/@shippingCarrier/@carrierService/@invoiceAccount). Native reference errors do not authorize substitution. - 5. Enter location and transport criteria: Use TMSMiscellaneousCharge_InventSiteId=@site, TMSMiscellaneousCharge_InventLocationId=@warehouse, TMSMiscellaneousCharge_FreightTermCode=@deliveryTerms, TMSMiscellaneousCharge_MethodCode=@transportationMethod and TMSMiscellaneousCharge_ModeCode=@mode only for supplied criteria; omissions are not blank/default assignments. - 6. Enter effective dates and the explicit Ignore choice: Use TMSMiscellaneousCharge_EffectiveUTCDateTimeFrom=@effectiveStartDateAndTime, TMSMiscellaneousCharge_EffectiveUTCDateTimeTo=@effectiveEndDateAndTime and boolean TMSMiscellaneousCharge_Ignore=@ignore. Preserve explicit false and requested date-time scope. - 7. Save and compare the complete charge combination: Use SystemDefinedSaveButton once, reopen the same company/menu and resolve the complete requested combination. Compare every supplied classification, criterion, date and Ignore value. Do not infer accounting, automatic-charge or freight-reconciliation results.

#### Create and configure override charges in Dynamics 365 Supply Chain Management (60.60.020.100.060)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Rating > Override charges
- Menu item: &mi=Display:TMSChargeOverride
- Functional area: Functional areas > Operations > Service operations > Service planning

Create and configure override charges using only the captured Override charges setup surface. During discovery, ask who owns the captured values, when changes are approved, and which combinations are permitted. Listen for duplicate records, conflicting values, unclear ownership, and changes maintained outside the application.

Test cases:

- `60.60.020.100.060.100` Create a override charge — ## Scoped typed inputs  `@companyId`: required nonempty legal-entity string. Every assignment requires an explicit supplied value of the stated type; omitted values are not cleared or replaced by samples. Preserve zero, false and deliberately allowed null. Reference IDs are exact existing compatible strings; enum inputs must be explicitly selected accepted tokens, never the first option. Code and postal strings retain leading zeros. Profile required:false flags are captured presentation state, not permission to omit a business identity.  `@module` is an explicit accepted enum; `@accountNumber` is the compatible account reference for that module. Customer/vendor account variables remain string comparisons for captured Links, not writes. No account number or module is inferred from a linked record.  Exact writable create/header bindings:  | Supplied variable | Captured control | Field | |---|---|---| | `@accountNumber` | `TMSChargeOverride_AccountNum` | Account number | | `@module` | `TMSChargeOverride_ModuleType` | Module |  Retained child/display comparison bindings; not header assignments:  | Supplied variable | Captured control | Field | |---|---|---| | `@customerAccount` | `TMSChargeOverride_CustAccount` | Customer account | | `@vendorAccount` | `TMSChargeOverride_VendAccount` | Vendor account |  ### Create an override charge  Compatibility selector: `create-override-charges` BPC L6 sequence ID: `60.60.020.100.060.100` Operation symbolic key: `d6689987c58067v0|60.60.020.100.1500.100|create-an-override-charge`  Expected result: After an authorized create and independent reopen, the requested header/list row is identified and every supplied header value matches. Child policies, integrations, calculations and downstream business effects are not inferred.  - 1. Open Display menu item `TMSChargeOverride` from `Transportation management > Setup > Rating > Override charges` in the explicitly supplied `@companyId`. Confirm the company and page caption before continuing. - 2. Review the complete intended record identity/scope before writing: `TMSChargeOverride_AccountNum` (Account number) = `@accountNumber`, `TMSChargeOverride_ModuleType` (Module) = `@module`. Inspect all matching rows in this company; an exact existing match is a collision, not permission to overwrite or create a duplicate. Resolve ambiguous scope before New. - 3. Review the explicit typed payload and referenced prerequisites; retain existing shared-setting/dependency context. Requiredness and native permissions must be satisfied without invented values or implicit clearing. - 4. Select captured `SystemDefinedNewButton` (New) once for the current header/list scope. Confirm that the intended new row is active before entering its fields; do not reuse a row index from another view. - 5. Set **Account number** through `TMSChargeOverride_AccountNum` to supplied `@accountNumber` in the intended new row. Use the accepted reference/enum value where applicable; if unavailable or read-only in this context, retain the native message rather than substituting a value or Edit route. - 6. Set **Module** through `TMSChargeOverride_ModuleType` to supplied `@module` in the intended new row. Use the accepted reference/enum value where applicable; if unavailable or read-only in this context, retain the native message rather than substituting a value or Edit route. - 7. Select captured `SystemDefinedSaveButton` (Save) once after reviewing the complete entered payload. Retain any validation or dependency message; do not infer successful persistence from the click or repeat an uncertain save. - 8. Reopen Display menu `TMSChargeOverride` in the same `@companyId`; identify exactly the requested row/scope using `TMSChargeOverride_AccountNum` (Account number) = `@accountNumber`, `TMSChargeOverride_ModuleType` (Module) = `@module`. Compare every supplied header value through its stated control, including explicit zero/false/allowed null. A missing, ambiguous or different row is a failed comparison, not success. - 9. Keep the required child/detail values separate from the header. Inspect the captured detail/display controls under the selected header for comparison: `TMSChargeOverride_CustAccount` (Customer account) = `@customerAccount`, `TMSChargeOverride_VendAccount` (Vendor account) = `@vendorAccount`. Header registration does not create child rows or prove their values were saved.

#### Create and configure rate masters in Dynamics 365 Supply Chain Management (60.60.020.100.070)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Rating > Rate master
- Menu item: &mi=Display:TMSRateMaster
- Functional area: Functional areas > Operations > Service operations > Service planning

Create and configure rate masters using only the captured Rate masters setup surface. During discovery, ask who owns the captured values, when changes are approved, and which combinations are permitted. Listen for duplicate records, conflicting values, unclear ownership, and changes maintained outside the application.

Test cases:

- `60.60.020.100.070.100` Create a rate master — Use only captured New, direct non-grid field controls, and Save; stop at every uncaptured continuation.
- `60.60.020.100.070.200` Create a rate base under an existing rate master — Create a rate base under an existing rate master. Require explicit company, exact existing identity, complete reviewed inputs and fresh before-images; no defaults, unrelated changes or replay after uncertain effects.

#### Create and configure rating metadata definitions in Dynamics 365 Supply Chain Management (60.60.020.100.080)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Rating > Rating metadata
- Menu item: &mi=Display:TMSRateBaseType
- Functional area: Functional areas > Operations > Service operations > Service planning

Create and configure rating metadata definitions using only the captured Rating metadata setup surface. During discovery, ask who owns the captured values, when changes are approved, and which combinations are permitted. Listen for duplicate records, conflicting values, unclear ownership, and changes maintained outside the application.

Test cases:

- `60.60.020.100.080.100` Create a rating metadata definition — Resolve the exact rating metadata header: Open Display TMSRateBaseType in supplied company; inspect Grid.TMSRateBaseType_RateBaseTypeCode=@ratingMetadataID and resolve collisions before header New. Enter the required New-state metadata header inputs: Select SystemDefinedNewButton; enter required TMSRateBaseType_RateBaseTypeCodeEdit=@ratingMetadataID and TMSRateBaseType_NameEdit=@name. Saved-key read-only state is not a Create ban. Save and independently reselect the header: Use SystemDefinedSaveButton once; refresh/reselect Grid by Rating metadata ID and compare both header inputs. Header Save does not create metadata fields.
- `60.60.020.100.080.200` Create rating metadata field — Create one metadata-field row under the exact existing rating metadata header and caller-approved category. Use the child New action, not header New. Header/child Name and parent/child FieldType are separate controls. Caller inputs are not inferred UI-required flags. Stop on ambiguous identity, dependency error or uncaptured continuation; do not execute rate evaluation.

#### Create and configure a rating profile in Dynamics 365 Supply Chain Management (60.60.020.100.090)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Rating > Rating profile
- Menu item: &mi=Display:TMSRatingProfile
- Functional area: Functional areas > Operations > Service operations > Service planning

Create and configure a rating profile using only the completed cached profile controls. Preserve the approved ownership route to Rate transportation loads in Dynamics 365 Supply Chain Management; no execution, analysis, uncaptured launched-surface continuation, persistence, or downstream outcome is added. During discovery, ask how Shipping carrier, Carrier fuel index, and Effective start date and time should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Shipping carrier, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `60.60.020.100.090.100` Create a rating profile — - 1. Resolve the requested rating profile scope: Open TMSRatingProfile in the supplied company and inspect TMSRatingProfile_RatingProfileCode=@ratingProfile; resolve an existing/ambiguous match before New. - 2. Start and identify a rating profile: Select SystemDefinedNewButton; enter TMSRatingProfile_RatingProfileCode=@ratingProfile and TMSRatingProfile_Name=@name. - 3. Link the carrier and rate definition: Set TMSRatingProfile_CarrierCode=@shippingCarrier, TMSRatingProfile_RateEngineCode=@rateEngine and TMSRatingProfile_RateMasterCode=@rateMaster using approved referenced values. Do not implicitly create an engine or rate master. - 4. Apply requested fuel transit and location scope: Use supplied TMSRatingProfile_CarrierFuelIndexCode=@carrierFuelIndex, TMSRatingProfile_TransitTimeEngineCode=@transitTimeEngine, TMSRatingProfile_InventSiteId=@site and TMSRatingProfile_InventLocationId=@warehouse. Omit unspecified settings rather than clearing them. - 5. Apply the requested effective interval: Use TMSRatingProfile_EffectiveUTCDateTimeFrom=@effectiveStartDateAndTime and TMSRatingProfile_EffectiveUTCDateTimeTo=@effectiveEndDateAndTime without choosing a default interval. - 6. Save and compare the exact rating profile: Use SystemDefinedSaveButton once; reopen in the same company and resolve RatingProfileCode. Compare all supplied header, engine/master, location and date values. No engine connection, rating result or transit calculation is implied.

#### Rate transportation loads in Dynamics 365 Supply Chain Management (60.60.020.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Planning > Load planning workbench
- Menu item: WHSLoadPlanningWorkbench
- Functional area: Functional areas > Operations > Service operations > Service planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/transportation/create-bill-of-lading; https://learn.microsoft.com/dynamics365/supply-chain/transportation/plan-loads-hub-consolidation; https://learn.microsoft.com/dynamics365/supply-chain/transportation/reconcile-freight-transportation-management; https://learn.microsoft.com/dynamics365/supply-chain/transportation/tasks/set-up-appointment-load; https://learn.microsoft.com/dynamics365/supply-chain/transportation/tasks/set-up-transportation-tender; https://learn.microsoft.com/dynamics365/supply-chain/transportation/transportation-management-overview; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/batch-release-of-partially-reserved-transfer-orders; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/confirm-and-transfer; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/inbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/load-receive-complete; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/release-to-warehouse-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/use-load-planning-workbench-plan-loads-shipments

Set up and use rating transportation loads using rate engines in Dynamics 365 Supply Chain Management. Questions to ask include how loads are planned, rated, and routed and which carriers are used. Listen for indicators such as multi-stop routes, appointment scheduling, freight audit, and accessorial charges.

Test cases:

- `60.60.020.100.100.100` Create a load rating — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.60.020.100.100.200` View a load rating — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.60.020.100.100.300` Update a load rating — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure a mileage engine in Dynamics 365 Supply Chain Management (60.60.020.100.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Engines > Mileage engine
- Menu item: &mi=Display:TMSMileageEngine
- Functional area: Functional areas > Operations > Service operations > Service planning

Create a mileage engine and configure its captured General values. During discovery, ask which provider or class supplies mileage, whether the engine is the default, and who governs distance data. Listen for overlapping providers, stale lane mileage, and dependencies on rate engines or route planning.

Test cases:

- `60.60.020.100.200.100` Create a mileage engine — ## Scoped inputs  Required context: `@companyId` is a nonempty legal-entity string and `@recordIdentity` carries the complete business identity stated in the chosen operation. Identity/reference strings must be nonempty and references must already exist. Every value assigned by an operation must be explicitly present in its reviewed payload. Descriptions/names are strings; permitted blank strings must be intentional. Expected read-only values are comparisons, not assignments. Preserve false, zero and explicitly permitted null; absence is never an empty string.  Engine code/name, assembly and class are explicit strings from an already deployed approved implementation, never generated code or a provider default. `@default` is a required boolean where assigned; review existing defaults before changing it. Engine type/source type/zone type are explicit control-accepted enum tokens. `@ratingMetadataID` and `@zoneEngine` are existing compatible references. No engine calculation or external provider call is included.  Detail comparison inputs retained: @pickUpCity/@pickUpState/@pickUpPostalCode/@pickUpCountry and @dropOffCity/@dropOffState/@dropOffPostalCode/@dropOffCountry are exact geography strings; @miles is a nonnegative decimal. Postal codes are strings preserving leading zeroes, never integers.  Exact operation bindings (a named grid/field label is not an invented selector ID):  | Variable | Captured control or scoped visible label | Field | |---|---|---| | `@mileageEngine` | `TMSMileageEngine_MileageEngineCode` | Mileage engine | | `@name` | `TMSMileageEngine_Name_Edit` | Name | | `@engineAssembly` | `TMSMileageEngine_EngineAssembly` | Engine assembly | | `@engineClass` | `TMSMileageEngine_EngineType` | Engine class | | `@default` | `TMSMileageEngine_Default` | Default |  ### Create Mileage engines  Expected result: The newly requested setup record is read back by its business identity with all supplied values; dependent transaction or calculation success is not implied.  - 1. Open Display menu item `TMSMileageEngine` from `Transportation management > Setup > Engines > Mileage engine`. Verify the explicitly supplied `@companyId`; a captured company is not a default. - 2. Check the requested business identity before creating: `TMSMileageEngine_MileageEngineCode` (Mileage engine) equals `@mileageEngine`. Stop on a collision or uncertain identity without modifying an existing row. - 3. Select `SystemDefinedNewButton` (New) for a new header row. - 4. Set `TMSMileageEngine_MileageEngineCode` (Mileage engine) to the explicitly supplied `@mileageEngine`. - 5. Expand the captured General FastTab before entering its detail-form fields. Grid identifiers select the header; the explicitly named Input controls are used only on the opened General form. - 6. Set `TMSMileageEngine_Name_Edit` (Name) to the explicitly supplied `@name`. - 7. Set `TMSMileageEngine_EngineAssembly` (Engine assembly) to the explicitly supplied `@engineAssembly`. - 8. Set `TMSMileageEngine_EngineType` (Engine class) to the explicitly supplied `@engineClass`. - 9. Set `TMSMileageEngine_Default` (Default) to the explicitly supplied `@default`. - 10. Select `SystemDefinedSaveButton` (Save) once. Report any validation error without changing the reviewed payload or repeating the write. - 11. Leave and reopen this same page in the same company. Locate exactly `TMSMileageEngine_MileageEngineCode` (Mileage engine) equals `@mileageEngine` and compare `TMSMileageEngine_MileageEngineCode` (Mileage engine) with `@mileageEngine`, `TMSMileageEngine_Name_Edit` (Name) with `@name`, `TMSMileageEngine_EngineAssembly` (Engine assembly) with `@engineAssembly`, `TMSMileageEngine_EngineType` (Engine class) with `@engineClass`, `TMSMileageEngine_Default` (Default) with `@default` with the reviewed input values. Count only a same-key matching read-back as persistence; Save alone is not success. Report missing, ambiguous or mismatching records without another write.

#### Create and configure a rate engine in Dynamics 365 Supply Chain Management (60.60.020.100.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Engines > Rate engine
- Menu item: &mi=Display:TMSRateEngine
- Functional area: Functional areas > Operations > Service operations > Service planning

Create a rate engine using the captured identifier, name, rating metadata, assembly, and class controls. During discovery, ask which rating model and metadata contract the engine implements and who owns extensions. Listen for mismatched metadata, duplicate engines, and parameter dependencies not represented on the captured page.

Test cases:

- `60.60.020.100.300.100` Create a rate engine — ## Scoped inputs  Required context: `@companyId` is a nonempty legal-entity string and `@recordIdentity` carries the complete business identity stated in the chosen operation. Identity/reference strings must be nonempty and references must already exist. Every value assigned by an operation must be explicitly present in its reviewed payload. Descriptions/names are strings; permitted blank strings must be intentional. Expected read-only values are comparisons, not assignments. Preserve false, zero and explicitly permitted null; absence is never an empty string.  Engine code/name, assembly and class are explicit strings from an already deployed approved implementation, never generated code or a provider default. `@default` is a required boolean where assigned; review existing defaults before changing it. Engine type/source type/zone type are explicit control-accepted enum tokens. `@ratingMetadataID` and `@zoneEngine` are existing compatible references. No engine calculation or external provider call is included.  Exact operation bindings (a named grid/field label is not an invented selector ID):  | Variable | Captured control or scoped visible label | Field | |---|---|---| | `@rateEngine` | `TMSRateEngine_RateEngineCode` | Rate engine | | `@name` | `TMSRateEngine_Name` | Name | | `@ratingMetadataID` | `TMSRateEngine_RateBaseTypeCode` | Rating metadata ID | | `@engineAssembly` | `TMSRateEngine_EngineAssembly` | Engine assembly | | `@engineClass` | `TMSRateEngine_EngineType` | Engine class |  ### Create Rate engines  Expected result: The newly requested setup record is read back by its business identity with all supplied values; dependent transaction or calculation success is not implied.  - 1. Open Display menu item `TMSRateEngine` from `Transportation management > Setup > Engines > Rate engine`. Verify the explicitly supplied `@companyId`; a captured company is not a default. - 2. Check the requested business identity before creating: `TMSRateEngine_RateEngineCode` (Rate engine) equals `@rateEngine`. Stop on a collision or uncertain identity without modifying an existing row. - 3. Select `SystemDefinedNewButton` (New) for a new header row. - 4. Set `TMSRateEngine_RateEngineCode` (Rate engine) to the explicitly supplied `@rateEngine`. - 5. Set `TMSRateEngine_Name` (Name) to the explicitly supplied `@name`. - 6. Set `TMSRateEngine_RateBaseTypeCode` (Rating metadata ID) to the explicitly supplied `@ratingMetadataID`. - 7. Set `TMSRateEngine_EngineAssembly` (Engine assembly) to the explicitly supplied `@engineAssembly`. - 8. Set `TMSRateEngine_EngineType` (Engine class) to the explicitly supplied `@engineClass`. - 9. Select `SystemDefinedSaveButton` (Save) once. Report any validation error without changing the reviewed payload or repeating the write. - 10. Leave and reopen this same page in the same company. Locate exactly `TMSRateEngine_RateEngineCode` (Rate engine) equals `@rateEngine` and compare `TMSRateEngine_RateEngineCode` (Rate engine) with `@rateEngine`, `TMSRateEngine_Name` (Name) with `@name`, `TMSRateEngine_RateBaseTypeCode` (Rating metadata ID) with `@ratingMetadataID`, `TMSRateEngine_EngineAssembly` (Engine assembly) with `@engineAssembly`, `TMSRateEngine_EngineType` (Engine class) with `@engineClass` with the reviewed input values. Count only a same-key matching read-back as persistence; Save alone is not success. Report missing, ambiguous or mismatching records without another write.

#### Create and configure a carrier fuel index in Dynamics 365 Supply Chain Management (60.60.020.100.400)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Fuel indexes > Carrier fuel indexes
- Menu item: &mi=TMSCarrierFuelIndex
- Functional area: Functional areas > Operations > Service operations > Service planning

Use the captured New, exact profile fields, and Save controls to configure a carrier fuel index. Preserve the approved ownership route to Rate transportation loads in Dynamics 365 Supply Chain Management; no transactional execution or analytical continuation is added. During discovery, ask how Carrier fuel index, Description, and Effective start date and time should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Carrier fuel index, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `60.60.020.100.400.100` Create a carrier fuel index — Use only the captured New, exact grid fields, captured tab when present, and Save controls; stop without asserting persistence or downstream effects.

#### Create and configure carrier fuel index in Dynamics 365 Supply Chain Management (60.60.020.100.410)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Fuel indexes > Carrier fuel indexes
- Menu item: TMSCarrierFuelIndex
- Functional area: Functional areas > Operations > Service operations > Service planning

Use the cached Carrier fuel indexes page to create, inspect, and maintain the captured carrier fuel index setup fields. Questions to ask include how transportation teams decide when this setup value applies, what exceptions or ownership rules require review, and which downstream planning, rating, routing, or reconciliation work depends on accurate values.

Test cases:

- `60.60.020.100.410.100` Create carrier fuel index — Open the cached Carrier fuel indexes page and complete one profile-supported objective: Create carrier fuel index. Stay within captured controls and stop at any uninspected dialog or confirmation boundary.
- `60.60.020.100.410.200` View carrier fuel index — ## Scoped typed inputs  `@companyId`: required nonempty legal-entity string. Every assignment requires an explicit supplied value of the stated type; omitted values are not cleared or replaced by samples. Preserve zero, false and deliberately allowed null. Reference IDs are exact existing compatible strings; enum inputs must be explicitly selected accepted tokens, never the first option. Code and postal strings retain leading zeros. Profile required:false flags are captured presentation state, not permission to omit a business identity.  Header code/description are strings. Detail rows supply a timezone-explicit datetime, decimal PPG bounds, decimal percentage/rate and existing currency reference. Validate ordered, nonconflicting ranges and customer-supplied rate-versus-percentage policy; zero is meaningful and no surcharge is minted.  Exact writable create/header bindings:  | Supplied variable | Captured control | Field | |---|---|---| | `@carrierFuelIndex` | `TMSCarrierFuelIndexTable_CarrierFuelIndexCode` | Carrier fuel index | | `@description` | `TMSCarrierFuelIndexTable_Description` | Description |  Retained child/display comparison bindings; not header assignments:  | Supplied variable | Captured control | Field | |---|---|---| | `@effectiveStartDateAndTime` | `TMSCarrierFuelIndexLine_EffectiveUTCDateTime` | Effective start date and time | | `@ppgFrom` | `TMSCarrierFuelIndexLine_PPGFrom` | PPG From | | `@ppgTo` | `TMSCarrierFuelIndexLine_PPGTo` | PPG To | | `@percentage` | `TMSCarrierFuelIndexLine_Percent` | Percentage | | `@rate` | `TMSCarrierFuelIndexLine_Rate` | Rate | | `@currency` | `TMSCarrierFuelIndexLine_CurrencyCode` | Currency |  ### View carrier fuel index  BPC L6 sequence ID: `60.60.020.100.410.200` Operation symbolic key: `d6689987c58040v0|60.60.020.100.410.200|view-carrier-fuel-index`  Expected result: A same-company, exact-scope field comparison is returned without mutation.  - 1. Open Display menu item `TMSCarrierFuelIndex` from `Transportation management > Setup > Fuel indexes > Carrier fuel indexes` in the explicitly supplied `@companyId`. Confirm the company and page caption before continuing. - 2. Identify exactly the supplied scope using `TMSCarrierFuelIndexTable_CarrierFuelIndexCode` (Carrier fuel index) = `@carrierFuelIndex`; compare all returned matches and reject missing/ambiguous targets. - 3. Read without changing the controls: `TMSCarrierFuelIndexTable_CarrierFuelIndexCode` (Carrier fuel index) = `@carrierFuelIndex`, `TMSCarrierFuelIndexTable_Description` (Description) = `@description`, `TMSCarrierFuelIndexLine_EffectiveUTCDateTime` (Effective start date and time) = `@effectiveStartDateAndTime`, `TMSCarrierFuelIndexLine_PPGFrom` (PPG From) = `@ppgFrom`, `TMSCarrierFuelIndexLine_PPGTo` (PPG To) = `@ppgTo`, `TMSCarrierFuelIndexLine_Percent` (Percentage) = `@percentage`, `TMSCarrierFuelIndexLine_Rate` (Rate) = `@rate`, `TMSCarrierFuelIndexLine_CurrencyCode` (Currency) = `@currency`. Report field-by-field matches, mismatches and unavailable values; do not invoke New, Save or any action.
- `60.60.020.100.410.300` Delete carrier fuel index — Open the cached Carrier fuel indexes page and complete one profile-supported objective: Delete carrier fuel index. Stay within captured controls and stop at any uninspected dialog or confirmation boundary.
- `60.60.020.100.410.400` Create price-band details for an existing carrier fuel index — Create price-band details for an existing carrier fuel index. Require explicit company, exact existing identity, complete reviewed inputs and fresh before-images; no defaults, unrelated changes or replay after uncertain effects.

#### Create and configure a fuel index region in Dynamics 365 Supply Chain Management (60.60.020.100.500)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Fuel indexes > Fuel index regions
- Menu item: &mi=TMSFuelIndexRegion
- Functional area: Functional areas > Operations > Service operations > Service planning

Use the captured New, exact profile fields, and Save controls to configure a fuel index region. Preserve the approved ownership route to Rate transportation loads in Dynamics 365 Supply Chain Management; no transactional execution or analytical continuation is added. During discovery, ask how Region and Name should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Region, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `60.60.020.100.500.100` Create a fuel index region — Use only the captured New, exact grid fields, captured tab when present, and Save controls; stop without asserting persistence or downstream effects.

#### Create and configure fuel indexes in Dynamics 365 Supply Chain Management (60.60.020.100.600)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Fuel indexes > Fuel indexes
- Menu item: &mi=Display:TMSFuelIndex
- Functional area: Functional areas > Operations > Service operations > Service planning

Create and configure fuel indexes using only the captured Fuel indexes setup surface. During discovery, ask who owns the captured values, when changes are approved, and which combinations are permitted. Listen for duplicate records, conflicting values, unclear ownership, and changes maintained outside the application.

Test cases:

- `60.60.020.100.600.100` Create a fuel index — Use only the captured New, captured field and tab controls, and Save control.

#### Create and configure accessorial assignments in Dynamics 365 Supply Chain Management (60.60.020.100.700)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Rating > Accessorial assignments
- Menu item: &mi=Display:TMSAccessorialAssignment
- Functional area: Functional areas > Operations > Service operations > Service planning

Create and configure accessorial assignments using only the captured Accessorial assignments setup surface. During discovery, ask who owns the captured values, when changes are approved, and which combinations are permitted. Listen for duplicate records, conflicting values, unclear ownership, and changes maintained outside the application.

Test cases:

- `60.60.020.100.700.100` Create a accessorial assignment — Use only the captured New, captured field and tab controls, and Save control.
- `60.60.020.100.700.200` Create a hub flat-fee accessorial assignment — Create only the explicitly requested documented hub variant; preserve other assignments and commercial criteria.
- `60.60.020.100.700.300` Update a hub flat-fee accessorial assignment — Update only the explicitly requested documented hub variant; preserve other assignments and commercial criteria.

#### Create and configure accessorial masters in Dynamics 365 Supply Chain Management (60.60.020.100.800)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Rating > Accessorial masters
- Menu item: &mi=Display:TMSAccessorialMaster
- Functional area: Functional areas > Operations > Service operations > Service planning

Create and configure accessorial masters using only the captured Accessorial masters setup surface. During discovery, ask who owns the captured values, when changes are approved, and which combinations are permitted. Listen for duplicate records, conflicting values, unclear ownership, and changes maintained outside the application.

Test cases:

- `60.60.020.100.800.100` Create a accessorial master — Use only the captured New, captured field and tab controls, and Save control.

#### Create and configure break masters in Dynamics 365 Supply Chain Management (60.60.020.100.900)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Rating > Break master
- Menu item: &mi=Display:TMSBreakMaster
- Functional area: Functional areas > Operations > Service operations > Service planning

Create and configure break masters using only the captured Break masters setup surface. During discovery, ask who owns the captured values, when changes are approved, and which combinations are permitted. Listen for duplicate records, conflicting values, unclear ownership, and changes maintained outside the application.

Test cases:

- `60.60.020.100.900.100` Create a break master — Use only the captured New, captured field and tab controls, and Save control.
- `60.60.020.100.900.200` Create typed threshold details for an existing break master — Create typed threshold details for an existing break master. Require explicit company, exact existing identity, complete reviewed inputs and fresh before-images; no defaults, unrelated changes or replay after uncertain effects.

## Route loads (60.60.030.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 4.4.4.1 Plan, transport, and deliver outbound product
- Functional area: Business process catalog > Inventory to deliver

Routing loads in Dynamics 365 finance and operations apps involves determining the optimal path for shipments, assigning carriers, and sequencing stops for multi-drop loads. The system can automate routing based on rules and carrier contracts.

### Route transportation loads in Dynamics 365 Supply Chain Management (60.60.030.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Planning > Routing workbench
- Menu item: TMSRoutingWorkbench
- Functional area: Functional areas > Operations > Procurement > Procurement planning

Routing transportation loads involves assigning a route to a load, which determines the path and logistics for delivering goods. This process is managed within the Transportation Management (TM) module and leverages features like rate route workbench and load building workbench.

#### Route transportation loads in Dynamics 365 Supply Chain Management (60.60.030.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Planning > Routing workbench
- Menu item: TMSRoutingWorkbench
- Functional area: Functional areas > Operations > Procurement > Procurement planning

Set up and use routing transportation loads in Dynamics 365 Supply Chain Management. Questions to ask include how loads are planned, rated, and routed and which carriers are used. Listen for indicators such as multi-stop routes, appointment scheduling, freight audit, and accessorial charges.

Test cases:

- `60.60.030.100.100.100` Create a load route — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.60.030.100.100.200` View a load route — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.60.030.100.100.300` Update a load route — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure routes in Dynamics 365 Supply Chain Management (60.60.030.100.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Planning > Routes
- Menu item: &mi=Display:TMSRouteWorkbench
- Functional area: Functional areas > Operations > Procurement > Procurement planning

Create a transportation route using only the captured route-header controls. During discovery, ask who owns route identifiers, currency, rate overrides, transit assumptions, and route-guide alignment. Listen for stale lanes, conflicting rates, and route details maintained outside the application.

Test cases:

- `60.60.030.100.200.100` Create a route — ## Scoped inputs  Required context: `@companyId` is a nonempty legal-entity string and `@recordIdentity` carries the complete business identity stated in the chosen operation. Identity/reference strings must be nonempty and references must already exist. Every value assigned by an operation must be explicitly present in its reviewed payload. Descriptions/names are strings; permitted blank strings must be intentional. Expected read-only values are comparisons, not assignments. Preserve false, zero and explicitly permitted null; absence is never an empty string.  Route selection is required; segment @sequence is an explicit decimal. All rates, miles and transit days are owner-supplied decimals, dates are explicit timezone-aware values, manual/override are booleans, geography/currency/carrier fields are existing reference strings. These are comparison requirements, not assignments or operational approval.  Exact operation bindings (a named grid/field label is not an invented selector ID):  | Variable | Captured control or scoped visible label | Field | |---|---|---| | `@route` | `TMSRoute_RouteCode` | Route | | `@description` | `TMSRoute_Description` | Description | | `@routeStatus` | `TMSRoute_RouteStatus` | Route status | | `@site` | `TMSRoute_InventSiteId` | Site | | `@warehouse` | `TMSRoute_InventLocationId` | Warehouse | | `@routeGuide` | `TMSRoute_Name` | Route guide | | `@routePlan` | `TMSRoute_RoutePlanName` | Route plan | | `@shipperRate` | `TMSRoute_ShipperRate` | Shipper rate | | `@customerRate` | `TMSRoute_CustomerRate` | Customer rate | | `@currency` | `TMSRoute_CurrencyCode` | Currency | | `@manual` | `TMSRoute_Manual` | Manual | | `@appointmentDateAndTime` | `TMSRoute_ApptUTCDateTime` | Appointment date and time |  `@routeSegments` is an explicit array of expected segment objects keyed by decimal `sequence` (the retained `@sequence` comparison). Names, country/postal values and references are strings; rate/shipperRate/customerRate/miles are decimals, preserving zero. Each object's `currency` is its segment currency, not inherited from header `@currency`. Omitted expectations are not blank assignments. The array defines comparisons only, never implicit segment creation.  ### Create Routes  Expected result: The newly requested setup record is read back by its business identity with all supplied values; dependent transaction or calculation success is not implied.  - 1. Open Display menu item `TMSRouteWorkbench` from `Transportation management > Planning > Routes`. Verify the explicitly supplied `@companyId`; a captured company is not a default. - 2. Check the requested business identity before creating: `TMSRoute_RouteCode` (Route) equals `@route`. Stop on a collision or uncertain identity without modifying an existing row. - 3. Select `SystemDefinedNewButton` (New) for a new header row. - 4. Set `TMSRoute_RouteCode` (Route) to the explicitly supplied `@route`. - 5. Set `TMSRoute_Description` (Description) to the explicitly supplied `@description`. - 6. Set `TMSRoute_RouteStatus` (Route status) to the explicitly supplied `@routeStatus`. - 7. Set `TMSRoute_InventSiteId` (Site) to the explicitly supplied `@site`. - 8. Set `TMSRoute_InventLocationId` (Warehouse) to the explicitly supplied `@warehouse`. - 9. Set `TMSRoute_Name` (Route guide) to the explicitly supplied `@routeGuide`. - 10. Set `TMSRoute_RoutePlanName` (Route plan) to the explicitly supplied `@routePlan`. - 11. Set `TMSRoute_ShipperRate` (Shipper rate) to the explicitly supplied `@shipperRate`. - 12. Set `TMSRoute_CustomerRate` (Customer rate) to the explicitly supplied `@customerRate`. - 13. Set `TMSRoute_CurrencyCode` (Currency) to the explicitly supplied `@currency`. - 14. Set `TMSRoute_Manual` (Manual) to the explicitly supplied `@manual`. - 15. Set `TMSRoute_ApptUTCDateTime` (Appointment date and time) to the explicitly supplied `@appointmentDateAndTime`. - 16. Select `SystemDefinedSaveButton` (Save) once. Report any validation error without changing the reviewed payload or repeating the write. - 17. Leave and reopen this same page in the same company. Locate exactly `TMSRoute_RouteCode` (Route) equals `@route` and compare `TMSRoute_RouteCode` (Route) with `@route`, `TMSRoute_Description` (Description) with `@description`, `TMSRoute_RouteStatus` (Route status) with `@routeStatus`, `TMSRoute_InventSiteId` (Site) with `@site`, `TMSRoute_InventLocationId` (Warehouse) with `@warehouse`, `TMSRoute_Name` (Route guide) with `@routeGuide`, `TMSRoute_RoutePlanName` (Route plan) with `@routePlan`, `TMSRoute_ShipperRate` (Shipper rate) with `@shipperRate`, `TMSRoute_CustomerRate` (Customer rate) with `@customerRate`, `TMSRoute_CurrencyCode` (Currency) with `@currency`, `TMSRoute_Manual` (Manual) with `@manual`, `TMSRoute_ApptUTCDateTime` (Appointment date and time) with `@appointmentDateAndTime` with the reviewed input values. Count only a same-key matching read-back as persistence; Save alone is not success. Report missing, ambiguous or mismatching records without another write.

#### Create and configure a transportation constraint in Dynamics 365 Supply Chain Management (60.60.030.100.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Routing > Constraints
- Menu item: &mi=Display:TMSConstraint
- Functional area: Functional areas > Operations > Procurement > Procurement planning

Create and configure a transportation constraint using only the completed cached profile controls. Preserve the approved ownership route to Route transportation loads in Dynamics 365 Supply Chain Management; no execution, analysis, uncaptured launched-surface continuation, persistence, or downstream outcome is added. During discovery, ask how Constraint action, Warehouse, and Site should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Constraint action, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `60.60.030.100.300.100` Create an item constraint — Use only captured New, direct non-grid field controls, and Save; stop at every uncaptured continuation.

#### Create and configure a hub master in Dynamics 365 Supply Chain Management (60.60.030.100.400)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Routing > Hub masters
- Menu item: &mi=Display:TMShubMaster
- Functional area: Functional areas > Operations > Procurement > Procurement planning

Create and configure a hub master using only the completed cached profile controls. Preserve the approved ownership route to Route transportation loads in Dynamics 365 Supply Chain Management; no execution, analysis, uncaptured launched-surface continuation, persistence, or downstream outcome is added. During discovery, ask how Hub, Hub type, and Name should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Hub, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `60.60.030.100.400.100` Create a hub master — ## Scoped typed inputs  `@companyId`: required nonempty legal-entity string. Every assignment requires an explicit supplied value of the stated type; omitted values are not cleared or replaced by samples. Preserve zero, false and deliberately allowed null. Reference IDs are exact existing compatible strings; enum inputs must be explicitly selected accepted tokens, never the first option. Code and postal strings retain leading zeros. Profile required:false flags are captured presentation state, not permission to omit a business identity.  Hub/name are strings; hub type and rate master are compatible existing references supplied for the intended hub. Codes, effective dates, address and vendor-contact values are independently typed requirements; never assume a country, address, date range or routing effect.  Exact writable create/header bindings:  | Supplied variable | Captured control | Field | |---|---|---| | `@hub` | `TMSHubMaster_HubMasterCode` | Hub | | `@name` | `TMSHubMaster_Name` | Name | | `@hubType` | `TMSHubMaster_HubTypeCode` | Hub type | | `@rateMaster` | `TMSHubMaster_RateMasterCode` | Rate master |  ### Create a hub master  Compatibility selector: `create-hub-masters` BPC L6 sequence ID: `60.60.030.100.400.100` Operation symbolic key: `d6689987c58081v0|60.60.030.100.400.100|create-a-hub-master`  Expected result: After an authorized create and independent reopen, the requested header/list row is identified and every supplied header value matches. Child policies, integrations, calculations and downstream business effects are not inferred.  - 1. Open Display menu item `TMShubMaster` from `Transportation management > Setup > Routing > Hub masters` in the explicitly supplied `@companyId`. Confirm the company and page caption before continuing. - 2. Review the complete intended record identity/scope before writing: `TMSHubMaster_HubMasterCode` (Hub) = `@hub`. Inspect all matching rows in this company; an exact existing match is a collision, not permission to overwrite or create a duplicate. Resolve ambiguous scope before New. - 3. Review the explicit typed payload and referenced prerequisites; retain existing shared-setting/dependency context. Requiredness and native permissions must be satisfied without invented values or implicit clearing. - 4. Select captured `SystemDefinedNewButton` (New) once for the current header/list scope. Confirm that the intended new row is active before entering its fields; do not reuse a row index from another view. - 5. Set **Hub** through `TMSHubMaster_HubMasterCode` to supplied `@hub` in the intended new row. Use the accepted reference/enum value where applicable; if unavailable or read-only in this context, retain the native message rather than substituting a value or Edit route. - 6. Set **Name** through `TMSHubMaster_Name` to supplied `@name` in the intended new row. Use the accepted reference/enum value where applicable; if unavailable or read-only in this context, retain the native message rather than substituting a value or Edit route. - 7. Set **Hub type** through `TMSHubMaster_HubTypeCode` to supplied `@hubType` in the intended new row. Use the accepted reference/enum value where applicable; if unavailable or read-only in this context, retain the native message rather than substituting a value or Edit route. - 8. Set **Rate master** through `TMSHubMaster_RateMasterCode` to supplied `@rateMaster` in the intended new row. Use the accepted reference/enum value where applicable; if unavailable or read-only in this context, retain the native message rather than substituting a value or Edit route. - 9. Select captured `SystemDefinedSaveButton` (Save) once after reviewing the complete entered payload. Retain any validation or dependency message; do not infer successful persistence from the click or repeat an uncertain save. - 10. Reopen Display menu `TMShubMaster` in the same `@companyId`; identify exactly the requested row/scope using `TMSHubMaster_HubMasterCode` (Hub) = `@hub`. Compare every supplied header value through its stated control, including explicit zero/false/allowed null. A missing, ambiguous or different row is a failed comparison, not success.
- `60.60.030.100.400.200` Read an existing hub definition — ### Read an existing hub definition  Required inputs: `@companyId` and `@hub` are explicit nonempty strings. Optional `@expectedDefinition` contains only `name`, `hubType` and `rateMaster`, each an exact string/reference code; an explicitly supplied blank requests a blank comparison, while omission requests observation only. The retained static `Grid` is a selection/read surface, not a writable grid contract.  - 1. Open Display `TMShubMaster` through `Transportation management > Setup > Routing > Hub masters`. Confirm caption `Hub masters` and the supplied company/access context. Do not invoke New, Edit, Save or Delete. - 2. In retained `Grid`, locate existing rows whose `TMSHubMaster_HubMasterCode` equals `@hub` exactly, considering all returned matches. Zero is `not-found`; multiple matches or incomplete coverage are `ambiguous`. Navigate to the sole matching existing hub before reading details; do not reuse a row index from another view. - 3. Read Hub and Name from the selected row's `TMSHubMaster_HubMasterCode` and `TMSHubMaster_Name`. Under that same selected hub, inspect `Codes` and read Hub type through `TMSHubMaster_HubTypeCode` and Rate master through `TMSHubMaster_RateMasterCode`. Confirm the selected Hub remains `@hub`. Do not turn the static Grid AllowEdit=No or the captured required Hub type flag into permission to set or infer a value. - 4. Return all four actual definition values and compare every supplied `@expectedDefinition` member through the bindings above. Report matching, different, unavailable and omitted comparisons distinctly; retain exact supplied-versus-compared coverage. Stop on denied access, unavailable requested controls or a changed hub identity rather than selecting another hub or a lookup reference. - 5. Limit the result to this captured hub definition. Effective dates, address/contact details, address validation and route/surcharge behavior remain unverified and are not inferred from tab captions or a matching header. Preserve the existing Create text, static New/grid-binding discrepancy, required detail holds and blocked-evidence/draft gates unchanged.  Expected result: The exact existing hub definition is returned with explicit supplied name/type/rate-master comparisons, or a missing/ambiguous/unavailable outcome, without creating, changing or operationally using a hub.

#### Create and configure a hub type in Dynamics 365 Supply Chain Management (60.60.030.100.500)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Routing > Hub types
- Menu item: &mi=Display:TMSHubType
- Functional area: Functional areas > Operations > Procurement > Procurement planning

Create and configure a hub type using only the completed cached profile controls. Preserve the approved ownership route to Route transportation loads in Dynamics 365 Supply Chain Management; no execution, analysis, uncaptured launched-surface continuation, persistence, or downstream outcome is added. During discovery, ask how Hub type and Name should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Hub type, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `60.60.030.100.500.100` Create a hub type — Use only captured New and Save controls; stop at every uncaptured continuation.

#### Create and configure a route guide in Dynamics 365 Supply Chain Management (60.60.030.100.600)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Routing > Route guides
- Menu item: &mi=Display:TMSRouteGuide
- Functional area: Functional areas > Operations > Procurement > Procurement planning

Create and configure a route guide using only the completed cached profile controls. Preserve the approved ownership route to Route transportation loads in Dynamics 365 Supply Chain Management; no execution, analysis, uncaptured launched-surface continuation, persistence, or downstream outcome is added. During discovery, ask how Active, Direction, and Equipment should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Active, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `60.60.030.100.600.100` Create a route guide — ## Scoped typed inputs  `@companyId`: required nonempty legal-entity string. Every assignment requires an explicit supplied value of the stated type; omitted values are not cleared or replaced by samples. Preserve zero, false and deliberately allowed null. Reference IDs are exact existing compatible strings; enum inputs must be explicitly selected accepted tokens, never the first option. Code and postal strings retain leading zeros. Profile required:false flags are captured presentation state, not permission to omit a business identity.  Guide/name are strings; Active and Residential explicit booleans; Direction explicit accepted enum; equipment/site/warehouse compatible references. Activation is an intentional supplied choice, not a default true; retain the proposed rule's before-image and dependency review before activating.  Exact writable create/header bindings:  | Supplied variable | Captured control | Field | |---|---|---| | `@routingGuide` | `TMSRouteGuide_GuideCode` | Routing guide | | `@name` | `TMSRouteGuide_Name` | Name | | `@active` | `TMSRouteGuide_Active` | Active | | `@direction` | `TMSRouteGuide_Direction` | Direction | | `@equipment` | `TMSRouteGuide_EquipmentCode` | Equipment | | `@site` | `TMSRouteGuide_InventSiteId` | Site | | `@warehouse` | `TMSRouteGuide_InventLocationId` | Warehouse | | `@residential` | `TMSRouteGuide_Residential` | Residential |  ### Create a route guide  Compatibility selector: `create-route-guides` BPC L6 sequence ID: `60.60.030.100.600.100` Operation symbolic key: `d6689987c58083v0|60.60.030.100.600.100|create-a-route-guide`  Expected result: After an authorized create and independent reopen, the requested header/list row is identified and every supplied header value matches. Child policies, integrations, calculations and downstream business effects are not inferred.  - 1. Open Display menu item `TMSRouteGuide` from `Transportation management > Setup > Routing > Route guides` in the explicitly supplied `@companyId`. Confirm the company and page caption before continuing. - 2. Review the complete intended record identity/scope before writing: `TMSRouteGuide_GuideCode` (Routing guide) = `@routingGuide`. Inspect all matching rows in this company; an exact existing match is a collision, not permission to overwrite or create a duplicate. Resolve ambiguous scope before New. - 3. Review the explicit typed payload and referenced prerequisites; retain existing shared-setting/dependency context. Requiredness and native permissions must be satisfied without invented values or implicit clearing. - 4. Select captured `SystemDefinedNewButton` (New) once for the current header/list scope. Confirm that the intended new row is active before entering its fields; do not reuse a row index from another view. - 5. Set **Routing guide** through `TMSRouteGuide_GuideCode` to supplied `@routingGuide` in the intended new row. Use the accepted reference/enum value where applicable; if unavailable or read-only in this context, retain the native message rather than substituting a value or Edit route. - 6. Set **Name** through `TMSRouteGuide_Name` to supplied `@name` in the intended new row. Use the accepted reference/enum value where applicable; if unavailable or read-only in this context, retain the native message rather than substituting a value or Edit route. - 7. Set **Active** through `TMSRouteGuide_Active` to supplied `@active` in the intended new row. Use the accepted reference/enum value where applicable; if unavailable or read-only in this context, retain the native message rather than substituting a value or Edit route. - 8. Set **Direction** through `TMSRouteGuide_Direction` to supplied `@direction` in the intended new row. Use the accepted reference/enum value where applicable; if unavailable or read-only in this context, retain the native message rather than substituting a value or Edit route. - 9. Set **Equipment** through `TMSRouteGuide_EquipmentCode` to supplied `@equipment` in the intended new row. Use the accepted reference/enum value where applicable; if unavailable or read-only in this context, retain the native message rather than substituting a value or Edit route. - 10. Set **Site** through `TMSRouteGuide_InventSiteId` to supplied `@site` in the intended new row. Use the accepted reference/enum value where applicable; if unavailable or read-only in this context, retain the native message rather than substituting a value or Edit route. - 11. Set **Warehouse** through `TMSRouteGuide_InventLocationId` to supplied `@warehouse` in the intended new row. Use the accepted reference/enum value where applicable; if unavailable or read-only in this context, retain the native message rather than substituting a value or Edit route. - 12. Set **Residential** through `TMSRouteGuide_Residential` to supplied `@residential` in the intended new row. Use the accepted reference/enum value where applicable; if unavailable or read-only in this context, retain the native message rather than substituting a value or Edit route. - 13. Select captured `SystemDefinedSaveButton` (Save) once after reviewing the complete entered payload. Retain any validation or dependency message; do not infer successful persistence from the click or repeat an uncertain save. - 14. Reopen Display menu `TMSRouteGuide` in the same `@companyId`; identify exactly the requested row/scope using `TMSRouteGuide_GuideCode` (Routing guide) = `@routingGuide`. Compare every supplied header value through its stated control, including explicit zero/false/allowed null. A missing, ambiguous or different row is a failed comparison, not success.
- `60.60.030.100.600.200` Read an existing route-guide header and captured qualifiers — ### Read an existing route-guide header and captured qualifiers  Required inputs: `@companyId` and `@routingGuide` are explicit nonempty strings. Optional `@expectedHeader` contains only `name` (string), `active` and `residential` (booleans), `direction` (exact rendered enum token/string), and `equipment`, `site`, `warehouse` (exact reference-code strings). Supplied blank strings are deliberate comparisons. Omitted members request observation only; preserve false and enum token zero without defaulting. These inputs identify/compare the existing header, not a complete routing-rule key.  - 1. Open Display `TMSRouteGuide` through `Transportation management > Setup > Routing > Route guides`, confirming caption `Route guides` and the requested company/access context. This is observation only: do not invoke New, Edit, Save or change Active. - 2. Locate existing header rows whose `TMSRouteGuide_GuideCode` equals `@routingGuide` exactly, covering all returned matches. Return `not-found` for zero and `ambiguous` for multiple or incompletely covered matches. Select only the sole matching existing guide, not the first row or a stale index. - 3. Read Routing guide from `TMSRouteGuide_GuideCode`, Name from `TMSRouteGuide_Name`, Active from `TMSRouteGuide_Active`, Direction from `TMSRouteGuide_Direction`, Equipment from `TMSRouteGuide_EquipmentCode`, Site from `TMSRouteGuide_InventSiteId`, Warehouse from `TMSRouteGuide_InventLocationId`, and Residential from `TMSRouteGuide_Residential`, always within the selected guide. Record actual checkbox booleans and both available enum token/label; do not interpret an initial value as a policy default or toggle a checkbox while reading. - 4. Confirm the selected guide still equals `@routingGuide`. Compare every supplied `@expectedHeader` member against its exact control above and return the actual eight-field slice, per-field matching/different/unavailable results, and supplied-versus-compared coverage. Omitted expectations are not assignments; denied access, absent controls, identity drift or incomplete row coverage cannot pass. - 5. Report this as a header/captured-qualifier Read only. The full matching-rule identity, accounts, geography, limits, result and priority still need their own supported bindings. Matching Active/Direction/Site does not prove a qualifying load, selected route plan, precedence, saved configuration or operational routing. Preserve all existing holds and blocked-evidence/draft gates.  Expected result: One existing route-guide header and its captured qualifiers are observed and fully compared to the supplied expectation slice without activation or mutation, or an exact missing/ambiguous/unavailable result is returned.

#### Create and configure a route plan in Dynamics 365 Supply Chain Management (60.60.030.100.700)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Routing > Route plans
- Menu item: &mi=Display:TMSRouteConfig
- Functional area: Functional areas > Operations > Procurement > Procurement planning

Create and configure a route plan using only the completed cached profile controls. Preserve the approved ownership route to Route transportation loads in Dynamics 365 Supply Chain Management; no execution, analysis, uncaptured launched-surface continuation, persistence, or downstream outcome is added. During discovery, ask how Name, Route plan, and Shipping carrier should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Name, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `60.60.030.100.700.100` Create a route plan — ## Scoped typed inputs  `@companyId`: required nonempty legal-entity string. Every assignment requires an explicit supplied value of the stated type; omitted values are not cleared or replaced by samples. Preserve zero, false and deliberately allowed null. Reference IDs are exact existing compatible strings; enum inputs must be explicitly selected accepted tokens, never the first option. Code and postal strings retain leading zeros. Profile required:false flags are captured presentation state, not permission to omit a business identity.  Plan/name are strings; child Sequence is integer; Invoice account type and Person in charge for payment are explicit accepted enums; carrier/group/service/terms/mode/hubs/vendor/invoice-account are compatible reference strings. Retained @spotRates is a separately supplied typed rate schedule, not an editable header value or action-button assignment.  Exact writable create/header bindings:  | Supplied variable | Captured control | Field | |---|---|---| | `@routePlan` | `TMSRouteConfig_RouteConfigCode_Edit` | Route plan | | `@name` | `TMSRouteConfig_Name_Edit` | Name |  Retained child/display comparison bindings; not header assignments:  | Supplied variable | Captured control | Field | |---|---|---| | `@sequence` | `TMSRouteSegmentConfig_Sequence` | Sequence | | `@shippingCarrier` | `TMSRouteSegmentConfig_CarrierCode` | Shipping carrier | | `@carrierGroup` | `TMSRouteSegmentConfig_CarrierGroupCode` | Carrier group | | `@carrierService` | `TMSRouteSegmentConfig_CarrierServiceCode` | Carrier service | | `@deliveryTerms` | `TMSRouteSegmentConfig_FreightTermCode` | Delivery terms | | `@invoiceAccountType` | `TMSRouteSegmentConfig_InvoiceAccountType` | Invoice account type | | `@mode` | `TMSRouteSegmentConfig_ModeCode` | Mode | | `@personInChargeForPayment` | `TMSRouteSegmentConfig_ResponsibleForPayment` | Person in charge for payment | | `@destinationHub` | `TMSRouteSegmentConfig_RouteEndHubCode` | Destination hub | | `@originHub` | `TMSRouteSegmentConfig_RouteStartHubCode` | Origin hub | | `@vendor` | `TMSRouteSegmentConfig_VendorCode` | Vendor | | `@invoiceAccount` | `TMSRouteSegmentConfig_VendorInvoiceCode` | Invoice account |  ### Create a route plan  Compatibility selector: `create-route-plans` BPC L6 sequence ID: `60.60.030.100.700.100` Operation symbolic key: `d6689987c58084v0|60.60.030.100.700.100|create-a-route-plan`  Expected result: After an authorized create and independent reopen, the requested header/list row is identified and every supplied header value matches. Child policies, integrations, calculations and downstream business effects are not inferred.  - 1. Open Display menu item `TMSRouteConfig` from `Transportation management > Setup > Routing > Route plans` in the explicitly supplied `@companyId`. Confirm the company and page caption before continuing. - 2. Review the complete intended record identity/scope before writing: `TMSRouteConfig_RouteConfigCode_Edit` (Route plan) = `@routePlan`. Inspect all matching rows in this company; an exact existing match is a collision, not permission to overwrite or create a duplicate. Resolve ambiguous scope before New. - 3. Review the explicit typed payload and referenced prerequisites; retain existing shared-setting/dependency context. Requiredness and native permissions must be satisfied without invented values or implicit clearing. - 4. Select captured `SystemDefinedNewButton` (New) once for the current header/list scope. Confirm that the intended new row is active before entering its fields; do not reuse a row index from another view. - 5. Set **Route plan** through `TMSRouteConfig_RouteConfigCode_Edit` to supplied `@routePlan` in the intended new row. Use the accepted reference/enum value where applicable; if unavailable or read-only in this context, retain the native message rather than substituting a value or Edit route. - 6. Set **Name** through `TMSRouteConfig_Name_Edit` to supplied `@name` in the intended new row. Use the accepted reference/enum value where applicable; if unavailable or read-only in this context, retain the native message rather than substituting a value or Edit route. - 7. Select captured `SystemDefinedSaveButton` (Save) once after reviewing the complete entered payload. Retain any validation or dependency message; do not infer successful persistence from the click or repeat an uncertain save. - 8. Reopen Display menu `TMSRouteConfig` in the same `@companyId`; identify exactly the requested row/scope using `TMSRouteConfig_RouteConfigCode_Edit` (Route plan) = `@routePlan`. Compare every supplied header value through its stated control, including explicit zero/false/allowed null. A missing, ambiguous or different row is a failed comparison, not success. - 9. Keep the required child/detail values separate from the header. Inspect the captured detail/display controls under the selected header for comparison: `TMSRouteSegmentConfig_Sequence` (Sequence) = `@sequence`, `TMSRouteSegmentConfig_CarrierCode` (Shipping carrier) = `@shippingCarrier`, `TMSRouteSegmentConfig_CarrierGroupCode` (Carrier group) = `@carrierGroup`, `TMSRouteSegmentConfig_CarrierServiceCode` (Carrier service) = `@carrierService`, `TMSRouteSegmentConfig_FreightTermCode` (Delivery terms) = `@deliveryTerms`, `TMSRouteSegmentConfig_InvoiceAccountType` (Invoice account type) = `@invoiceAccountType`, `TMSRouteSegmentConfig_ModeCode` (Mode) = `@mode`, `TMSRouteSegmentConfig_ResponsibleForPayment` (Person in charge for payment) = `@personInChargeForPayment`, `TMSRouteSegmentConfig_RouteEndHubCode` (Destination hub) = `@destinationHub`, `TMSRouteSegmentConfig_RouteStartHubCode` (Origin hub) = `@originHub`, `TMSRouteSegmentConfig_VendorCode` (Vendor) = `@vendor`, `TMSRouteSegmentConfig_VendorInvoiceCode` (Invoice account) = `@invoiceAccount`. Header registration does not create child rows or prove their values were saved.
- `60.60.030.100.700.200` Read an existing route-plan header — ### Read an existing route-plan header  Required inputs: `@companyId` and `@routePlan` are explicitly supplied nonempty strings. Optional `@expectedHeaderName` is an exact string, including an intentional blank comparison; absence requests observation only. This operation identifies the parent route plan and never treats segment Sequence or segment Name as the parent identity.  - 1. Open Display `TMSRouteConfig` through `Transportation management > Setup > Routing > Route plans`. Confirm the actual caption `Route plans` and requested company/access context; the retained actual form is `TMSRoutePlan`. Do not invoke New, Save, Route schedules, Spot rates or Edit hubs. - 2. Locate existing parent rows by `TMSRouteConfig_RouteConfigCode` exactly equal to `@routePlan`, considering all returned matches rather than an old index. Return `not-found` for zero and `ambiguous` for multiple matches or incomplete coverage. Select only the sole matching parent before reading its detailed fields. - 3. Read parent Route plan through `TMSRouteConfig_RouteConfigCode_Edit` and parent Name through `TMSRouteConfig_Name_Edit`. Confirm the detailed code agrees with both the selected list code and `@routePlan`; `TMSRouteSegmentConfig` fields and its Name are not these parent bindings. - 4. Return the actual parent code and name with their company/access context. If `@expectedHeaderName` was supplied, compare it exactly and return matching/different/unavailable, recording one requested and one completed comparison only when the Name was actually read. If omitted, report observation-only rather than substituting an empty expected name. Identity drift, denied access, unavailable controls or incomplete match coverage prevent success. - 5. Keep the segment schedule and its original inputs/holds separate. This Read neither enumerates an unproven segment key nor creates segments, schedules, hubs or spot rates. A found plan header does not prove a connected segmented route, stop order, rate, payment responsibility or downstream load result. Preserve all existing runtime/publication gates.  Expected result: A uniquely selected existing route-plan header and optional exact name comparison are returned without a prior Create/Update, or a missing/ambiguous/unavailable outcome, with no mutation or operational route execution.

### Plan route stops for loads in Dynamics 365 Supply Chain Management (60.60.030.125)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Planning > Routing workbench
- Menu item: TMSRoutingWorkbench
- Functional area: Functional areas > Operations > Procurement > Procurement planning

Plan the route and stops for transportation loads in Dynamics 365 Supply Chain Management to sequence deliveries and optimize carrier routing.

#### Plan route stops for loads in Dynamics 365 Supply Chain Management (60.60.030.125.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Planning > Routing workbench
- Menu item: TMSRoutingWorkbench
- Functional area: Functional areas > Operations > Procurement > Procurement planning

Set up and use planning route stops for multi-stop loads in Dynamics 365 Supply Chain Management. Questions to ask include how loads are planned, rated, and routed and which carriers are used. Listen for indicators such as multi-stop routes, appointment scheduling, freight audit, and accessorial charges.

Test cases:

- `60.60.030.125.100.100` Create a route stop plan — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.60.030.125.100.200` View a route stop plan — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.60.030.125.100.300` Update a route stop plan — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

## Schedule dock appointments (60.60.040.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 4.4.4.1 Plan, transport, and deliver outbound product
- Functional area: Business process catalog > Inventory to deliver

Scheduling dock appointments in Dynamics 365 finance and operations apps allows coordination of inbound and outbound shipments, reserving dock time slots, and managing yard activities.

### Schedule dock appointments in Dynamics 365 Supply Chain Management (60.60.040.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Planning > Appointment scheduling
- Menu item: TMSAppointment
- Functional area: Functional areas > Operations > Procurement > Procurement planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/transportation/tasks/set-up-appointment-load

To schedule dock appointments in Dynamics 365 Supply Chain Management, you'll use the Transportation management module, specifically the Load planning workbench. This feature allows you to schedule appointments for inbound and outbound loads, based on agreed times with carriers. You'll need to configure appointment rules, potentially update shipping carrier information, and then create appointments from the load planning workbench, specifying the date, time, carrier, and appointment rule (dock).

#### Schedule dock appointments in Dynamics 365 Supply Chain Management (60.60.040.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Planning > Appointment scheduling
- Menu item: TMSAppointment
- Functional area: Functional areas > Operations > Procurement > Procurement planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/transportation/tasks/set-up-appointment-load

On the Appointment scheduling page, create and manage dock appointments for inbound and outbound loads. Questions to ask include how loads are planned, rated, and routed and which carriers are used. Listen for indicators such as multi-stop routes, appointment scheduling, freight audit, and accessorial charges.

Test cases:

- `60.60.040.100.100.100` Create a dock appointment — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.60.040.100.100.200` Update a dock appointment status — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.60.040.100.100.300` View completed and canceled appointments — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure appointment change reasons in Dynamics 365 Supply Chain Management (60.60.040.100.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Appointmen scheduling > Appointement change reasons
- Menu item: &mi=Display:TMSChangeReason
- Functional area: Functional areas > Operations > Procurement > Procurement planning

Create an appointment change reason with its captured reason and description fields. During discovery, ask which operational causes require distinct codes, who governs the list, and how retired reasons remain understandable. Listen for duplicate meanings, generic codes, and free-text workarounds.

Test cases:

- `60.60.040.100.200.100` Create an appointment change reason — Use only captured New, field, tab, and Save controls; stop at every uncaptured continuation.

#### Create and configure appointment rules in Dynamics 365 Supply Chain Management (60.60.040.100.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Appointmen scheduling > Appointment rules
- Menu item: &mi=Display:TMSCalendarType
- Functional area: Functional areas > Operations > Procurement > Procurement planning

Create an appointment rule using the captured warehouse, duration, capacity, check-in, direction, and location-profile controls. During discovery, ask how dock capacity varies by warehouse and movement direction and who approves exceptions. Listen for overlapping rules, manual capacity tracking, and unclear check-in ownership.

Test cases:

- `60.60.040.100.300.100` Create an appointment rule — Use only captured New, field, tab, and Save controls; stop at every uncaptured continuation.

## Produce transportation documentation (60.60.050.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 4.4.4.1 Plan, transport, and deliver outbound product
- Functional area: Business process catalog > Inventory to deliver

Printing shipping documentation in Dynamics 365 finance and operations apps includes generating packing slips, bills of lading, and shipping labels as part of the outbound process.

### Print shipping documentation in Dynamics 365 Supply Chain Management (60.60.050.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Warehouse management > Outbound shipments > Shipments
- Menu item: WHSShipmentTable
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

Various documents may be needed for shipment of items outbound or between facilities in Dynamics such as Bill of Ladings, Container Manifests, or packing slips.  Here, we are to review all documents needed for the types of outbound shipping of items.

#### Print shipping documentation in Dynamics 365 Supply Chain Management (60.60.050.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Warehouse management > Outbound shipments > Shipments
- Menu item: WHSShipmentTable
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

Set up and use printing shipping documentation such as bill of lading and packing slip in Dynamics 365 Supply Chain Management. Questions to ask include how loads are planned, rated, and routed and which carriers are used. Listen for indicators such as multi-stop routes, appointment scheduling, freight audit, and accessorial charges.

Test cases:

- `60.60.050.100.100.100` Create a shipping document — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.60.050.100.100.200` View a shipping document — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.60.050.100.100.300` Update a shipping document — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Create and maintain package appearance values in Dynamics 365 Supply Chain Management (60.60.050.100.200)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Distribution > Package appearance
- Menu item: $mi=Display:SalesPackageAppearance
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

Create and maintain package appearance values used on shipment documentation. Ask shipping sites, carriers, and receiving partners which visible package descriptions they require and who governs the terminology. Listen for free-text descriptions, duplicate names, carrier corrections, and bills of lading that do not match the physical shipment.

Test cases:

- `60.60.050.100.200.100` Create a package appearance — Use the captured New action and grid controls to enter one package appearance row. No uncaptured Save or confirmation action is asserted.
- `60.60.050.100.200.200` View a package appearance — Read the captured fields on an existing package appearance row without changing it.
- `60.60.050.100.200.300` Delete a package appearance — Invoke the exact captured Delete action for a selected package appearance row and stop before any uncaptured confirmation surface.

## Process freight invoices (60.60.060.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.4.4.4 Process and audit carrier invoices and documents
- Functional area: Business process catalog > Inventory to deliver

Processing freight invoices in Dynamics 365 finance and operations apps involves matching carrier invoices to shipments, validating charges, and posting to accounts payable.

### Process freight invoice in Dynamics 365 Supply Chain Management (60.60.060.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Freight reconciliation > Freight bill details
- Menu item: TMSFreightBillDetails
- Functional area: Functional areas > Operations > Item management > Engineering

To process freight invoices in Dynamics 365 Supply Chain Management, you'll need to utilize the system's Transportation Management (TMS) and potentially Landed Cost modules. The process generally involves generating a freight bill upon ship confirmation, matching it with the carrier invoice, and then approving it for payment.

#### Process freight invoice in Dynamics 365 Supply Chain Management (60.60.060.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Freight reconciliation > Freight bill details
- Menu item: TMSFreightBillDetails
- Functional area: Functional areas > Operations > Item management > Engineering

Set up and use processing freight invoices/freight bills in Dynamics 365 Supply Chain Management. Questions to ask include how loads are planned, rated, and routed and which carriers are used. Listen for indicators such as multi-stop routes, appointment scheduling, freight audit, and accessorial charges.

Test cases:

- `60.60.060.100.100.100` Create a freight bill — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.60.060.100.100.200` View a freight bill — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.60.060.100.100.300` Update a freight bill — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure a billing group in Dynamics 365 Supply Chain Management (60.60.060.100.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Freight reconciliation > Billing group
- Menu item: &mi=TMSBillingGroup
- Functional area: Functional areas > Operations > Item management > Engineering

Use the captured New, exact profile fields, and Save controls to configure a billing group. Preserve the approved ownership route to Process freight invoice in Dynamics 365 Supply Chain Management; no transactional execution or analytical continuation is added. During discovery, ask how Billing group ID and Name should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Billing group ID, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `60.60.060.100.200.100` Create a billing group — Use only the captured New, exact grid fields, captured tab when present, and Save controls; stop without asserting persistence or downstream effects.

#### Create and configure a freight bill type in Dynamics 365 Supply Chain Management (60.60.060.100.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Freight reconciliation > Freight bill type
- Menu item: &mi=TMSFreightBillType
- Functional area: Functional areas > Operations > Item management > Engineering

Use the captured New, exact profile fields, and Save controls to configure a freight bill type. Preserve the approved ownership route to Process freight invoice in Dynamics 365 Supply Chain Management; no transactional execution or analytical continuation is added. During discovery, ask how Freight bill type, Engine assembly, and Engine class should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Freight bill type, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `60.60.060.100.300.100` Create a freight bill type — Use only the captured New, exact grid fields, captured tab when present, and Save controls; stop without asserting persistence or downstream effects.

#### Create and configure a freight bill type assignment in Dynamics 365 Supply Chain Management (60.60.060.100.400)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Freight reconciliation > Freight bill type assignments
- Menu item: &mi=TMSFreightBillTypeAssignment
- Functional area: Functional areas > Operations > Item management > Engineering

Use the captured New, exact profile fields, and Save controls to configure a freight bill type assignment. Preserve the approved ownership route to Process freight invoice in Dynamics 365 Supply Chain Management; no transactional execution or analytical continuation is added. During discovery, ask how Direction, Mode, and Shipping carrier should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Direction, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `60.60.060.100.400.100` Create a freight bill type assignment — Use only the captured New, exact grid fields, captured tab when present, and Save controls; stop without asserting persistence or downstream effects.

#### Create and configure freight bill type in Dynamics 365 Supply Chain Management (60.60.060.100.410)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Freight reconciliation > Freight bill type
- Menu item: TMSFreightBillType
- Functional area: Functional areas > Operations > Item management > Engineering

Use the cached Freight bill types page to create, inspect, and maintain the captured freight bill type setup fields. Questions to ask include how transportation teams decide when this setup value applies, what exceptions or ownership rules require review, and which downstream planning, rating, routing, or reconciliation work depends on accurate values.

Test cases:

- `60.60.060.100.410.100` Create freight bill type — ## Scoped typed inputs  `@companyId`: required nonempty legal-entity string. Every assignment requires an explicit supplied value of the stated type; omitted values are not cleared or replaced by samples. Preserve zero, false and deliberately allowed null. Reference IDs are exact existing compatible strings; enum inputs must be explicitly selected accepted tokens, never the first option. Code and postal strings retain leading zeros. Profile required:false flags are captured presentation state, not permission to omit a business identity.  `@freightBillType`, `@engineAssembly`, `@engineClass`: explicit strings for the approved bill format and deployed engine. Details are ordered supplied rows: `@sequence` integer, `@description`/`@name` strings, `@matchRequired` boolean. Header engine registration does not define the matching details.  Exact writable create/header bindings:  | Supplied variable | Captured control | Field | |---|---|---| | `@freightBillType` | `TMSFreightBillType_FreightBillTypeId` | Freight bill type | | `@engineAssembly` | `TMSFreightBillType_EngineAssembly` | Engine assembly | | `@engineClass` | `TMSFreightBillType_EngineType` | Engine class |  Retained child/display comparison bindings; not header assignments:  | Supplied variable | Captured control | Field | |---|---|---| | `@sequence` | `TMSFreightBillTypeDetail_Sequence` | Sequence | | `@description` | `TMSFreightBillTypeDetail_Description` | Description | | `@name` | `TMSFreightBillTypeDetail_Name` | Name | | `@matchRequired` | `TMSFreightBillTypeDetail_RequiredForMatch` | Match required |  ### Create freight bill type  Compatibility selector: `create-freight-bill-types` BPC L6 sequence ID: `60.60.060.100.410.100` Operation symbolic key: `d6689987c58036v0|60.60.060.100.410.100|create-freight-bill-type`  Expected result: After an authorized create and independent reopen, the requested header/list row is identified and every supplied header value matches. Child policies, integrations, calculations and downstream business effects are not inferred.  - 1. Open Display menu item `TMSFreightBillType` from `Transportation management > Setup > Freight reconciliation > Freight bill type` in the explicitly supplied `@companyId`. Confirm the company and page caption before continuing. - 2. Review the complete intended record identity/scope before writing: `TMSFreightBillType_FreightBillTypeId` (Freight bill type) = `@freightBillType`. Inspect all matching rows in this company; an exact existing match is a collision, not permission to overwrite or create a duplicate. Resolve ambiguous scope before New. - 3. Review the explicit typed payload and referenced prerequisites; retain existing shared-setting/dependency context. Requiredness and native permissions must be satisfied without invented values or implicit clearing. - 4. Select captured `SystemDefinedNewButton` (New) once for the current header/list scope. Confirm that the intended new row is active before entering its fields; do not reuse a row index from another view. - 5. Set **Freight bill type** through `TMSFreightBillType_FreightBillTypeId` to supplied `@freightBillType` in the intended new row. Use the accepted reference/enum value where applicable; if unavailable or read-only in this context, retain the native message rather than substituting a value or Edit route. - 6. Set **Engine assembly** through `TMSFreightBillType_EngineAssembly` to supplied `@engineAssembly` in the intended new row. Use the accepted reference/enum value where applicable; if unavailable or read-only in this context, retain the native message rather than substituting a value or Edit route. - 7. Set **Engine class** through `TMSFreightBillType_EngineType` to supplied `@engineClass` in the intended new row. Use the accepted reference/enum value where applicable; if unavailable or read-only in this context, retain the native message rather than substituting a value or Edit route. - 8. Select captured `SystemDefinedSaveButton` (Save) once after reviewing the complete entered payload. Retain any validation or dependency message; do not infer successful persistence from the click or repeat an uncertain save. - 9. Reopen Display menu `TMSFreightBillType` in the same `@companyId`; identify exactly the requested row/scope using `TMSFreightBillType_FreightBillTypeId` (Freight bill type) = `@freightBillType`. Compare every supplied header value through its stated control, including explicit zero/false/allowed null. A missing, ambiguous or different row is a failed comparison, not success. - 10. Keep the required child/detail values separate from the header. Inspect the captured detail/display controls under the selected header for comparison: `TMSFreightBillTypeDetail_Sequence` (Sequence) = `@sequence`, `TMSFreightBillTypeDetail_Description` (Description) = `@description`, `TMSFreightBillTypeDetail_Name` (Name) = `@name`, `TMSFreightBillTypeDetail_RequiredForMatch` (Match required) = `@matchRequired`. Header registration does not create child rows or prove their values were saved.
- `60.60.060.100.410.200` View freight bill type — ## Scoped typed inputs  `@companyId`: required nonempty legal-entity string. Every assignment requires an explicit supplied value of the stated type; omitted values are not cleared or replaced by samples. Preserve zero, false and deliberately allowed null. Reference IDs are exact existing compatible strings; enum inputs must be explicitly selected accepted tokens, never the first option. Code and postal strings retain leading zeros. Profile required:false flags are captured presentation state, not permission to omit a business identity.  `@freightBillType`, `@engineAssembly`, `@engineClass`: explicit strings for the approved bill format and deployed engine. Details are ordered supplied rows: `@sequence` integer, `@description`/`@name` strings, `@matchRequired` boolean. Header engine registration does not define the matching details.  Exact writable create/header bindings:  | Supplied variable | Captured control | Field | |---|---|---| | `@freightBillType` | `TMSFreightBillType_FreightBillTypeId` | Freight bill type | | `@engineAssembly` | `TMSFreightBillType_EngineAssembly` | Engine assembly | | `@engineClass` | `TMSFreightBillType_EngineType` | Engine class |  Retained child/display comparison bindings; not header assignments:  | Supplied variable | Captured control | Field | |---|---|---| | `@sequence` | `TMSFreightBillTypeDetail_Sequence` | Sequence | | `@description` | `TMSFreightBillTypeDetail_Description` | Description | | `@name` | `TMSFreightBillTypeDetail_Name` | Name | | `@matchRequired` | `TMSFreightBillTypeDetail_RequiredForMatch` | Match required |  ### View freight bill type  BPC L6 sequence ID: `60.60.060.100.410.200` Operation symbolic key: `d6689987c58036v0|60.60.060.100.410.200|view-freight-bill-type`  Expected result: A same-company, exact-scope field comparison is returned without mutation.  - 1. Open Display menu item `TMSFreightBillType` from `Transportation management > Setup > Freight reconciliation > Freight bill type` in the explicitly supplied `@companyId`. Confirm the company and page caption before continuing. - 2. Identify exactly the supplied scope using `TMSFreightBillType_FreightBillTypeId` (Freight bill type) = `@freightBillType`; compare all returned matches and reject missing/ambiguous targets. - 3. Read without changing the controls: `TMSFreightBillType_FreightBillTypeId` (Freight bill type) = `@freightBillType`, `TMSFreightBillType_EngineAssembly` (Engine assembly) = `@engineAssembly`, `TMSFreightBillType_EngineType` (Engine class) = `@engineClass`, `TMSFreightBillTypeDetail_Sequence` (Sequence) = `@sequence`, `TMSFreightBillTypeDetail_Description` (Description) = `@description`, `TMSFreightBillTypeDetail_Name` (Name) = `@name`, `TMSFreightBillTypeDetail_RequiredForMatch` (Match required) = `@matchRequired`. Report field-by-field matches, mismatches and unavailable values; do not invoke New, Save or any action.
- `60.60.060.100.410.300` Delete freight bill type — Open the cached Freight bill types page and complete one profile-supported objective: Delete freight bill type. Stay within captured controls and stop at any uninspected dialog or confirmation boundary.

#### Create and configure freight bill type assignment in Dynamics 365 Supply Chain Management (60.60.060.100.420)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Freight reconciliation > Freight bill type assignments
- Menu item: TMSFreightBillTypeAssignment
- Functional area: Functional areas > Operations > Item management > Engineering

Use the cached Freight bill type assignments page to create, inspect, and maintain the captured freight bill type assignment setup fields. Questions to ask include how transportation teams decide when this setup value applies, what exceptions or ownership rules require review, and which downstream planning, rating, routing, or reconciliation work depends on accurate values.

Test cases:

- `60.60.060.100.420.100` Create freight bill type assignment — Open the cached Freight bill type assignments page and complete one profile-supported objective: Create freight bill type assignment. Stay within captured controls and stop at any uninspected dialog or confirmation boundary.
- `60.60.060.100.420.200` View freight bill type assignment — Open the cached Freight bill type assignments page and complete one profile-supported objective: View freight bill type assignment. Stay within captured controls and stop at any uninspected dialog or confirmation boundary.
- `60.60.060.100.420.300` Delete freight bill type assignment — Open the cached Freight bill type assignments page and complete one profile-supported objective: Delete freight bill type assignment. Stay within captured controls and stop at any uninspected dialog or confirmation boundary.

### Process freight invoice in Dynamics 365 Business Central (60.60.060.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Generate Freight invoice from PO Costs, combine with other POs if appropriate. Provides better exposure to landed costs and tracks vendor performance on freight expenses.

## Reconcile freight (60.60.070.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 4.4.4.4 Process and audit carrier invoices and documents
- Functional area: Business process catalog > Inventory to deliver

Freight reconciliation in Dynamics 365 finance and operations apps compares planned versus actual freight costs, identifies discrepancies, and supports cost allocation

### Reconcile freight in Dynamics 365 Supply Chain Management (60.60.070.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Freight reconciliation > Match freight bills
- Menu item: TMSFreightReconciliation
- Functional area: Functional areas > Operations > Item management > Engineering

Freight reconciliation in Dynamics 365 Supply Chain Management ensures that carrier invoices match the freight charges on shipping documents, like bills of lading. This process verifies the accuracy of freight costs, enabling proper payment to vendors and helping identify potential discrepancies.

#### Reconcile freight in Dynamics 365 Supply Chain Management (60.60.070.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Freight reconciliation > Match freight bills
- Menu item: TMSFreightReconciliation
- Functional area: Functional areas > Operations > Item management > Engineering

Set up and use reconciling freight bills against invoices in Dynamics 365 Supply Chain Management. Questions to ask include how loads are planned, rated, and routed and which carriers are used. Listen for indicators such as multi-stop routes, appointment scheduling, freight audit, and accessorial charges.

Test cases:

- `60.60.070.100.100.100` Create a freight reconciliation — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.60.070.100.100.200` View a freight reconciliation — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.60.070.100.100.300` Update a freight reconciliation — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure an audit master in Dynamics 365 Supply Chain Management (60.60.070.100.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Freight reconciliation > Audit master
- Menu item: &mi=Display:TMSAuditMaster
- Functional area: Functional areas > Operations > Item management > Engineering

Create an audit master and expose its captured Criteria, Tolerance, Result, and Exceptions configuration surfaces. During discovery, ask which carriers, freight-bill types, sites, warehouses, tolerances, and exception policies require distinct masters. Listen for overlapping masters, excessive tolerances, and unclear exception ownership.

Test cases:

- `60.60.070.100.200.100` Create an audit master — ## Scoped inputs  Required context: `@companyId` is a nonempty legal-entity string and `@recordIdentity` carries the complete business identity stated in the chosen operation. Identity/reference strings must be nonempty and references must already exist. Every value assigned by an operation must be explicitly present in its reviewed payload. Descriptions/names are strings; permitted blank strings must be intentional. Expected read-only values are comparisons, not assignments. Preserve false, zero and explicitly permitted null; absence is never an empty string.  `@site` and `@warehouse` are optional existing-reference comparisons to the captured links, not writable bindings. Criteria, tolerance amounts/percentages, discrepancy reason assignments and exception choices are explicit typed policy requirements; no limits or reason codes are minted.  Exact operation bindings (a named grid/field label is not an invented selector ID):  | Variable | Captured control or scoped visible label | Field | |---|---|---| | `@auditMasterID` | `TMSFreightBillAuditMaster_AuditMasterId` | Audit master ID | | `@shippingCarrier` | `TMSFreightBillAuditMaster_CarrierCode` | Shipping carrier | | `@freightBillType` | `TMSFreightBillAuditMaster_FreightBillTypeId` | Freight bill type |  ### Create Audit masters  Expected result: The newly requested setup record is read back by its business identity with all supplied values; dependent transaction or calculation success is not implied.  - 1. Open Display menu item `TMSAuditMaster` from `Transportation management > Setup > Freight reconciliation > Audit master`. Verify the explicitly supplied `@companyId`; a captured company is not a default. - 2. Check the requested business identity before creating: `TMSFreightBillAuditMaster_AuditMasterId` (Audit master ID) equals `@auditMasterID`. Stop on a collision or uncertain identity without modifying an existing row. - 3. Select `SystemDefinedNewButton` (New) for a new header row. - 4. Set `TMSFreightBillAuditMaster_AuditMasterId` (Audit master ID) to the explicitly supplied `@auditMasterID`. - 5. Set `TMSFreightBillAuditMaster_CarrierCode` (Shipping carrier) to the explicitly supplied `@shippingCarrier`. - 6. Set `TMSFreightBillAuditMaster_FreightBillTypeId` (Freight bill type) to the explicitly supplied `@freightBillType`. - 7. Select `SystemDefinedSaveButton` (Save) once. Report any validation error without changing the reviewed payload or repeating the write. - 8. Leave and reopen this same page in the same company. Locate exactly `TMSFreightBillAuditMaster_AuditMasterId` (Audit master ID) equals `@auditMasterID` and compare `TMSFreightBillAuditMaster_AuditMasterId` (Audit master ID) with `@auditMasterID`, `TMSFreightBillAuditMaster_CarrierCode` (Shipping carrier) with `@shippingCarrier`, `TMSFreightBillAuditMaster_FreightBillTypeId` (Freight bill type) with `@freightBillType` with the reviewed input values. Count only a same-key matching read-back as persistence; Save alone is not success. Report missing, ambiguous or mismatching records without another write.

#### Create and configure a reconciliation reason in Dynamics 365 Supply Chain Management (60.60.070.100.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Freight reconciliation > Reconciliation reasons
- Menu item: &mi=TMSFreightMatchReason
- Functional area: Functional areas > Operations > Item management > Engineering

Use the captured New, exact profile fields, and Save controls to configure a reconciliation reason. Preserve the approved ownership route to Reconcile freight in Dynamics 365 Supply Chain Management; no transactional execution or analytical continuation is added. During discovery, ask how Reconciliation reason, Description, and Debit account should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Reconciliation reason, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `60.60.070.100.300.100` Create a reconciliation reason — Use only the captured New, exact grid fields, captured tab when present, and Save controls; stop without asserting persistence or downstream effects.

#### Create and configure reconciliation reason in Dynamics 365 Supply Chain Management (60.60.070.100.410)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Freight reconciliation > Reconciliation reasons
- Menu item: TMSFreightMatchReason
- Functional area: Functional areas > Operations > Item management > Engineering

Use the cached Reconciliation reasons page to create, inspect, and maintain the captured reconciliation reason setup fields. Questions to ask include how transportation teams decide when this setup value applies, what exceptions or ownership rules require review, and which downstream planning, rating, routing, or reconciliation work depends on accurate values.

Test cases:

- `60.60.070.100.410.100` Create reconciliation reason — ## Scoped typed inputs  `@companyId`: required nonempty legal-entity string. Every assignment requires an explicit supplied value of the stated type; omitted values are not cleared or replaced by samples. Preserve zero, false and deliberately allowed null. Reference IDs are exact existing compatible strings; enum inputs must be explicitly selected accepted tokens, never the first option. Code and postal strings retain leading zeros. Profile required:false flags are captured presentation state, not permission to omit a business identity.  Reason/description/account are strings; `@creditAccount` is an approved valid financial account/dimension combination, not a numeric ID. `@overrideAccounts` and `@payTheFreightVendor` are explicit booleans. Retained `@debitAccount` is an independent requested accounting requirement, not an alias for Credit account; no captured debit control is assigned.  Exact writable create/header bindings:  | Supplied variable | Captured control | Field | |---|---|---| | `@reconciliationReason` | `TMSFreightMatchReason_ReasonCode` | Reconciliation reason | | `@description` | `TMSFreightMatchReason_Description` | Description | | `@creditAccount` | `TMSFreightMatchReason_LedgerAccount` | Credit account | | `@overrideAccounts` | `TMSFreightMatchReason_OverrideAccts` | Override accounts | | `@payTheFreightVendor` | `TMSFreightMatchReason_PayAmount` | Pay the freight vendor |  ### Create reconciliation reason  Compatibility selector: `create-reconciliation-reasons` BPC L6 sequence ID: `60.60.070.100.410.100` Operation symbolic key: `d6689987c58039v0|60.60.070.100.410.100|create-reconciliation-reason`  Expected result: After an authorized create and independent reopen, the requested header/list row is identified and every supplied header value matches. Child policies, integrations, calculations and downstream business effects are not inferred.  - 1. Open Display menu item `TMSFreightMatchReason` from `Transportation management > Setup > Freight reconciliation > Reconciliation reasons` in the explicitly supplied `@companyId`. Confirm the company and page caption before continuing. - 2. Review the complete intended record identity/scope before writing: `TMSFreightMatchReason_ReasonCode` (Reconciliation reason) = `@reconciliationReason`. Inspect all matching rows in this company; an exact existing match is a collision, not permission to overwrite or create a duplicate. Resolve ambiguous scope before New. - 3. Review the explicit typed payload and referenced prerequisites; retain existing shared-setting/dependency context. Requiredness and native permissions must be satisfied without invented values or implicit clearing. - 4. Select captured `SystemDefinedNewButton` (New) once for the current header/list scope. Confirm that the intended new row is active before entering its fields; do not reuse a row index from another view. - 5. Set **Reconciliation reason** through `TMSFreightMatchReason_ReasonCode` to supplied `@reconciliationReason` in the intended new row. Use the accepted reference/enum value where applicable; if unavailable or read-only in this context, retain the native message rather than substituting a value or Edit route. - 6. Set **Description** through `TMSFreightMatchReason_Description` to supplied `@description` in the intended new row. Use the accepted reference/enum value where applicable; if unavailable or read-only in this context, retain the native message rather than substituting a value or Edit route. - 7. Set **Credit account** through `TMSFreightMatchReason_LedgerAccount` to supplied `@creditAccount` in the intended new row. Use the accepted reference/enum value where applicable; if unavailable or read-only in this context, retain the native message rather than substituting a value or Edit route. - 8. Set **Override accounts** through `TMSFreightMatchReason_OverrideAccts` to supplied `@overrideAccounts` in the intended new row. Use the accepted reference/enum value where applicable; if unavailable or read-only in this context, retain the native message rather than substituting a value or Edit route. - 9. Set **Pay the freight vendor** through `TMSFreightMatchReason_PayAmount` to supplied `@payTheFreightVendor` in the intended new row. Use the accepted reference/enum value where applicable; if unavailable or read-only in this context, retain the native message rather than substituting a value or Edit route. - 10. Select captured `SystemDefinedSaveButton` (Save) once after reviewing the complete entered payload. Retain any validation or dependency message; do not infer successful persistence from the click or repeat an uncertain save. - 11. Reopen Display menu `TMSFreightMatchReason` in the same `@companyId`; identify exactly the requested row/scope using `TMSFreightMatchReason_ReasonCode` (Reconciliation reason) = `@reconciliationReason`. Compare every supplied header value through its stated control, including explicit zero/false/allowed null. A missing, ambiguous or different row is a failed comparison, not success.
- `60.60.070.100.410.200` View reconciliation reason — ## Scoped typed inputs  `@companyId`: required nonempty legal-entity string. Every assignment requires an explicit supplied value of the stated type; omitted values are not cleared or replaced by samples. Preserve zero, false and deliberately allowed null. Reference IDs are exact existing compatible strings; enum inputs must be explicitly selected accepted tokens, never the first option. Code and postal strings retain leading zeros. Profile required:false flags are captured presentation state, not permission to omit a business identity.  Reason/description/account are strings; `@creditAccount` is an approved valid financial account/dimension combination, not a numeric ID. `@overrideAccounts` and `@payTheFreightVendor` are explicit booleans. Retained `@debitAccount` is an independent requested accounting requirement, not an alias for Credit account; no captured debit control is assigned.  Exact writable create/header bindings:  | Supplied variable | Captured control | Field | |---|---|---| | `@reconciliationReason` | `TMSFreightMatchReason_ReasonCode` | Reconciliation reason | | `@description` | `TMSFreightMatchReason_Description` | Description | | `@creditAccount` | `TMSFreightMatchReason_LedgerAccount` | Credit account | | `@overrideAccounts` | `TMSFreightMatchReason_OverrideAccts` | Override accounts | | `@payTheFreightVendor` | `TMSFreightMatchReason_PayAmount` | Pay the freight vendor |  ### View reconciliation reason  BPC L6 sequence ID: `60.60.070.100.410.200` Operation symbolic key: `d6689987c58039v0|60.60.070.100.410.200|view-reconciliation-reason`  Expected result: A same-company, exact-scope field comparison is returned without mutation.  - 1. Open Display menu item `TMSFreightMatchReason` from `Transportation management > Setup > Freight reconciliation > Reconciliation reasons` in the explicitly supplied `@companyId`. Confirm the company and page caption before continuing. - 2. Identify exactly the supplied scope using `TMSFreightMatchReason_ReasonCode` (Reconciliation reason) = `@reconciliationReason`; compare all returned matches and reject missing/ambiguous targets. - 3. Read without changing the controls: `TMSFreightMatchReason_ReasonCode` (Reconciliation reason) = `@reconciliationReason`, `TMSFreightMatchReason_Description` (Description) = `@description`, `TMSFreightMatchReason_LedgerAccount` (Credit account) = `@creditAccount`, `TMSFreightMatchReason_OverrideAccts` (Override accounts) = `@overrideAccounts`, `TMSFreightMatchReason_PayAmount` (Pay the freight vendor) = `@payTheFreightVendor`. Report field-by-field matches, mismatches and unavailable values; do not invoke New, Save or any action.
- `60.60.070.100.410.300` Delete reconciliation reason — Open the cached Reconciliation reasons page and complete one profile-supported objective: Delete reconciliation reason. Stay within captured controls and stop at any uninspected dialog or confirmation boundary.
