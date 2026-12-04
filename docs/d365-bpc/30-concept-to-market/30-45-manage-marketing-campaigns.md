# Manage marketing campaigns (30.45.000.000)

End-to-end process: **Concept to market** (30.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Copilot Cowork; Customer Insights Journey
- Functional area: Business process catalog > Concept to market


## Run campaigns (30.45.100.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Copilot Cowork; Customer Insights Journey
- Functional area: Business process catalog > Concept to market

### Publish website using Power Pages (30.45.100.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Power Pages
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Publish website using the Azure stack (30.45.100.125)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Azure
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Publish B2B website using Dynamics 365 Commerce (30.45.100.150)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Commerce
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Publish B2C website using Dynamics 365 Commerce (30.45.100.175)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Commerce
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Publish social media campaigns in Dynamics 365 Customer Insights - Journeys (30.45.100.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Customer Insights Journey
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Publish social media campaigns using Power Automate (30.45.100.225)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Power Automate
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Publish email campaigns in Dynamics 365 Customer Insights - Journeys (30.45.100.250)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Customer Insights Journey
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Publish email campaigns using Power Automate (30.45.100.275)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Power Automate
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Email customers or prospects in Dynamics 365 Business Central (30.45.100.280)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Publish text message campaigns in Dynamics 365 Customer Insights - Journey (30.45.100.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Customer Insights Journey
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Publish text message campaigns using Power Automate (30.45.100.325)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Power Automate
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Send push notifications to customers or prospects in Dynamics 365 Business Central (30.45.100.330)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Send text messages to customers or prospects in Dynamics 365 Business Central (30.45.100.335)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Publish television campaigns in Dynamics 365 Customer Insights - Journeys (30.45.100.350)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Customer Insights Journey
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Publish radio campaigns in Dynamics 365 Customer Insights - Journeys (30.45.100.375)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Customer Insights Journey
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Publish online advertisement campaigns in Dynamics 365 Customer Insights - Journeys (30.45.100.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Customer Insights Journey
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Publish online advertisement campaigns in Microsoft Advertising (30.45.100.425)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Publish printed media campaigns in Dynamics 365 Customer Insights - Journeys (30.45.100.450)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Customer Insights Journey
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Maintain call center catalogs for campaign execution in Dynamics 365 Commerce (30.45.100.475)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Commerce
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

#### Maintain Retail and Commerce > Customers > Target market (30.45.100.475.100)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Commerce
- Menu path: Retail and Commerce > Customers > Target market
- Menu item: &mi=Display:MCRTargetSetup
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

Source-grounded definition maintenance through &mi=Display:MCRTargetSetup. Child cases separately specify exact supported operations, inputs and control boundaries. Read remains read-only; separately authored Create/Update cases do not certify runtime persistence or business effects.

Test cases:

- `30.45.100.475.100.100` Read Retail and Commerce > Customers > Target market — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Open the subject's exact accepted Display menu in the intended UI company context. - 2. Filter/select the exact identity in its real list grid before touching details or links. Follow fresh pagination; an empty current page with HasNextPage true is not absence. - 3. Read the actual named detail controls and requested child grids only. Return identity, observed requested settings, comparison and precise unresolved facts; do not generate or process transactions. - 4. Use shared Read on exact Overview_TargetID and inspect the definition controls. Distinguish required List name from optional List broker and Rental types. - 5. Read only requested definition settings. Do not enumerate TargetContactList, invoke Add, export contacts or calculate campaign targets. - 6. If zero rows are visible with HasNextPage true, use an exact filter/fresh pagination in future; do not infer target absence from that transient page.
- `30.45.100.475.100.110` Target market definition, not customer extraction or campaign execution - UI create — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. Use the exact identity, fields and negative boundaries below; a source capture is not a certification of a future runtime result.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-target-market version: 2.0-pilot description: "Use when configuring, maintaining, or verifying Target market in Commerce." metadata: kind: deliverable-skill schemaVersion: 2.0-pilot effectiveId: d6689987c60970v0 microsoftId: d6689987c60970v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Commerce sourceEnvironment: https://finance.sandbox.operations.dynamics.com sourceProductVersion: 10.0.48 (10.0.2645.111) sourcePlatformVersion: Update72 (7.0.7996.102) sourceVersionObservedAt: '2026-09-30T04:06:30Z' aliases: - d6689987c60970v0 - Retail and Commerce > Customers > Target market ---  # Retail and Commerce > Customers > Target market  ## Description  Target market defines reusable Retail and Commerce values or rules that users select when completing related setup and business processes. Organizations configure target market when standardized choices are needed for consistent processing, classification, control, or reporting.  Before configuration, agree the naming convention, ownership, allowed scope, and criteria for creating, changing, or retiring entries. Confirm prerequisite records and localization or feature applicability where relevant. Keep the list concise and unambiguous so users can distinguish active choices and avoid duplicate or obsolete values that fragment reporting or produce inconsistent transaction behavior.  Validate target market by creating or reviewing a representative entry, reopening it to confirm the saved values, and testing that it can be selected in an appropriate Retail and Commerce scenario. Confirm that the resulting transaction, document, calculation, inquiry, or report reflects the intended choice without changing production data solely for testing. Review the configuration when policies, organizational structures, regulatory requirements, channels, or downstream processes change.  ## Used by business processes  ## Execution contract  Menu path: `Retail and Commerce > Customers > Target market` Menu item: `&mi=Display:MCRTargetSetup`  ## Grounded future procedure boundaries  Existing execution/publication authority is unchanged. These are future separately authorized setup procedures, not business operations performed during source authoring. Require the exact requested operation, caller-approved company/context, full definition identity and explicit values; preserve omitted, false, zero and intentionally blank distinctly. CCUS, empty pages and observed defaults are not approved values or absence checks. Follow exact filtering/pagination and mark the intended row before opening a link; filtering clears marks. Never choose the first convenient result.  Use only current native editable controls; no invented Edit, OK, identifier, company switch or public entity alias. A ReferenceGroup/HasLookup requires the actual exact approved lookup, row marking and its observed first-column/parent-application contract, followed by parent comparison. Opening/closing a lookup is not assignment. Independently verified caller references are valid future inputs, not mandatory authoring-time business-record queries.  For a future authorized Save, inspect native errors, Refresh/reopen the SAME complete identity and compare requested fields and unchanged neighbors. Save visibility is a procedure source, not a guarantee of persistence. Unknown effects require a visible uncertain result, no blind replay or Delete/recreate. Do not execute loyalty/card/customer/campaign/lease/financial operations as setup fixtures. Typed proposals below stay disabled pending distinct localized binding/public inherited transport, permission and exact-operation authorization; metadata/create-only flags never prove UI editability or public-write acceptance.  ## Exact source-specific controls and boundaries  ```json { "subjectId": "d6689987c60970v0", "intent": "Target market definition, not customer extraction or campaign execution", "evidence": [ 20, 21, 22, 23, 24, 25, 33 ], "menuAndForm": "Display:MCRTargetSetup", "listGrid": "MCRTargetSetupGrid", "listIdentity": [ "Overview_TargetID", "Overview_Description", "Overview_ListType" ], "controls": { "HeaderOverview1_TargetID": "Required Target market ID Input.", "HeaderOverview1_Description": "Description Input.", "HeaderOverview1_ListType": "Required List name Input with lookup.", "ListSpecs_ListBroker": "Optional List broker lookup; not opened.", "ListSpecs_RentalType": "Optional Rental types lookup; not opened.", "ListSpecs_ListPrice": "Real List price; no purchase or charge executed.", "ListDemographics_Recency": "Input, not a proved integer setter.", "ListDemographics_Frequency": "Input, not a proved integer setter.", "ListDemographics_Monetary": "Real Monetary.", "ListDemographics_RecencyUnit": { "Weeks": 0, "Days": 1, "Months": 2, "Years": 4 }, "ListQuantities_PurchasedQuantity": "Integer Purchased; preserve unless independently justified definition-maintenance scope.", "ListQuantities_QuantityUsed": "Integer Used; do not rewrite usage counters as routine setup.", "NewButton": "Add customer membership, not root New; not invoked.", "DeleteButton": "Remove customer membership, not root Delete; not invoked.", "TargetContactList": "Customer Account number/Name/Type columns; no customer membership queried or changed." }, "listNameLookup": { "parent": "HeaderOverview1_ListType", "caption": "MCRListTypeTable_SysTL", "grid": "Grid", "columns": [ "Sel", "SysGen_Description" ], "procedure": "Match the approved exact list name and description. Follow current marked-row/first-column or parent-application guidance, then verify the parent ListType. Do not invent an OK button or create a missing list type automatically.", "observation": "The configuration lookup was empty and cancelled, not applied." }, "requiredInputs": [ "Exact approved Target market ID, Description and existing approved List name.", "For optional requested definition fields, explicit approved broker/rental references, price and demographic criteria in their actual types.", "Explicit RecencyUnit from Weeks0/Days1/Months2/Years4; no value3 was offered.", "No customer IDs, party data, broker personal details or campaign fixture is needed to author basic definition source." ], "expectedOutcome": "The precise basic target definition and approved list association are maintained/comparable while customers, purchased/used activity and campaign execution remain unchanged." } ```  ## Explicit future inputs  - Exact approved Target market ID, Description and existing approved List name. - For optional requested definition fields, explicit approved broker/rental references, price and demographic criteria in their actual types. - Explicit RecencyUnit from Weeks0/Days1/Months2/Years4; no value3 was offered. - No customer IDs, party data, broker personal details or campaign fixture is needed to author basic definition source.  - Explicit requested operation, UI company context and exact definition identity. - Explicit approved requested configuration values, preserving false, zero, blank and omitted values distinctly. - Independently approved existing reference names for lookup fields. No live lookup result, observed default or empty grid is an approved caller value. - Approval scope appropriate to the definition's actual shared/global behavior. The form showing CCUS does not prove company-isolated storage.  ### Target market definition, not customer extraction or campaign execution - UI read  Operation key: `source:d6689987c60970v0:ui-read`  Expected result: The precise basic target definition and approved list association are maintained/comparable while customers, purchased/used activity and campaign execution remain unchanged. This supported-source description is not a recorded business effect; existing-record Update requires current editability.  - 1. Open the subject's exact accepted Display menu in the intended UI company context. - 2. Filter/select the exact identity in its real list grid before touching details or links. Follow fresh pagination; an empty current page with HasNextPage true is not absence. - 3. Read the actual named detail controls and requested child grids only. Return identity, observed requested settings, comparison and precise unresolved facts; do not generate or process transactions. - 4. Use shared Read on exact Overview_TargetID and inspect the definition controls. Distinguish required List name from optional List broker and Rental types. - 5. Read only requested definition settings. Do not enumerate TargetContactList, invoke Add, export contacts or calculate campaign targets. - 6. If zero rows are visible with HasNextPage true, use an exact filter/fresh pagination in future; do not infer target absence from that transient page.  ### Target market definition, not customer extraction or campaign execution - UI create  Operation key: `source:d6689987c60970v0:ui-create`  Expected result: The precise basic target definition and approved list association are maintained/comparable while customers, purchased/used activity and campaign execution remain unchanged. This supported-source description is not a recorded business effect; existing-record Update requires current editability.  - 1. Before future authorized creation, search the full intended identity and report an existing/ambiguous match instead of duplicating or overwriting it. - 2. Use the observed SystemDefinedNewButton for the root definition only. Populate the actual required key and explicit approved requested settings, using actual lookup selection/application guidance where HasLookup is true. - 3. Reject an invalid/unselected required combobox value or an unsupported requested branch instead of accepting a blank/default to manufacture success. - 4. During future separately authorized execution, Save via SystemDefinedSaveButton, Refresh and reopen the same exact definition. Compare the key, all requested settings and unchanged nonrequested neighbors/children. - 5. Return uncertain persistence without blind replay. Do not execute a loyalty transaction, customer campaign or scheduler job to prove that a setup record saved. - 6. Use actual root SystemDefinedNewButton, approved TargetID/Description and actual ListType lookup. Populate only explicitly approved supported definition settings, preserve operational counters and leave customer membership untouched. Future Save/Refresh/reopen compares the same ID/list/description without creating customers or running a campaign.  ### Target market definition, not customer extraction or campaign execution - UI update  Operation key: `source:d6689987c60970v0:ui-update`  Expected result: The precise basic target definition and approved list association are maintained/comparable while customers, purchased/used activity and campaign execution remain unchanged. This supported-source description is not a recorded business effect; existing-record Update requires current editability.  - 1. Read/snapshot exactly one existing definition and preserve its identity; no automatic rename or Delete/recreate. - 2. Use only requested actual editable detail controls. Inspect current selected-record editability; do not invent an Edit button or assume a New-buffer field is writable on every existing record. - 3. For supported non-key fields, apply only the requested change during future authorization, Save/Refresh/reopen and compare the same exact identity and unchanged nonrequested settings. - 4. A requested unsupported identity/type/child change retains its precise hold; that does not erase the supported keyed Read or root Create source. - 5. Keep TargetID. Change only requested actual definition fields with reviewed impact, preserving all target membership and counters. Lookup dependencies require existing approved configuration; no party or list-type creation is inferred.  ## Entity review and non-alias boundaries  ```json "Bounded Target market search returned unrelated tax and budget entities. Do not substitute them, invent a customer-target API or require a positive entity match to author the actual UI source." ```
- `30.45.100.475.100.120` Target market definition, not customer extraction or campaign execution - UI update — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. Use the exact identity, fields and negative boundaries below; a source capture is not a certification of a future runtime result.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-target-market version: 2.0-pilot description: "Use when configuring, maintaining, or verifying Target market in Commerce." metadata: kind: deliverable-skill schemaVersion: 2.0-pilot effectiveId: d6689987c60970v0 microsoftId: d6689987c60970v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Commerce sourceEnvironment: https://finance.sandbox.operations.dynamics.com sourceProductVersion: 10.0.48 (10.0.2645.111) sourcePlatformVersion: Update72 (7.0.7996.102) sourceVersionObservedAt: '2026-09-30T04:06:30Z' aliases: - d6689987c60970v0 - Retail and Commerce > Customers > Target market ---  # Retail and Commerce > Customers > Target market  ## Description  Target market defines reusable Retail and Commerce values or rules that users select when completing related setup and business processes. Organizations configure target market when standardized choices are needed for consistent processing, classification, control, or reporting.  Before configuration, agree the naming convention, ownership, allowed scope, and criteria for creating, changing, or retiring entries. Confirm prerequisite records and localization or feature applicability where relevant. Keep the list concise and unambiguous so users can distinguish active choices and avoid duplicate or obsolete values that fragment reporting or produce inconsistent transaction behavior.  Validate target market by creating or reviewing a representative entry, reopening it to confirm the saved values, and testing that it can be selected in an appropriate Retail and Commerce scenario. Confirm that the resulting transaction, document, calculation, inquiry, or report reflects the intended choice without changing production data solely for testing. Review the configuration when policies, organizational structures, regulatory requirements, channels, or downstream processes change.  ## Used by business processes  ## Execution contract  Menu path: `Retail and Commerce > Customers > Target market` Menu item: `&mi=Display:MCRTargetSetup`  ## Grounded future procedure boundaries  Existing execution/publication authority is unchanged. These are future separately authorized setup procedures, not business operations performed during source authoring. Require the exact requested operation, caller-approved company/context, full definition identity and explicit values; preserve omitted, false, zero and intentionally blank distinctly. CCUS, empty pages and observed defaults are not approved values or absence checks. Follow exact filtering/pagination and mark the intended row before opening a link; filtering clears marks. Never choose the first convenient result.  Use only current native editable controls; no invented Edit, OK, identifier, company switch or public entity alias. A ReferenceGroup/HasLookup requires the actual exact approved lookup, row marking and its observed first-column/parent-application contract, followed by parent comparison. Opening/closing a lookup is not assignment. Independently verified caller references are valid future inputs, not mandatory authoring-time business-record queries.  For a future authorized Save, inspect native errors, Refresh/reopen the SAME complete identity and compare requested fields and unchanged neighbors. Save visibility is a procedure source, not a guarantee of persistence. Unknown effects require a visible uncertain result, no blind replay or Delete/recreate. Do not execute loyalty/card/customer/campaign/lease/financial operations as setup fixtures. Typed proposals below stay disabled pending distinct localized binding/public inherited transport, permission and exact-operation authorization; metadata/create-only flags never prove UI editability or public-write acceptance.  ## Exact source-specific controls and boundaries  ```json { "subjectId": "d6689987c60970v0", "intent": "Target market definition, not customer extraction or campaign execution", "evidence": [ 20, 21, 22, 23, 24, 25, 33 ], "menuAndForm": "Display:MCRTargetSetup", "listGrid": "MCRTargetSetupGrid", "listIdentity": [ "Overview_TargetID", "Overview_Description", "Overview_ListType" ], "controls": { "HeaderOverview1_TargetID": "Required Target market ID Input.", "HeaderOverview1_Description": "Description Input.", "HeaderOverview1_ListType": "Required List name Input with lookup.", "ListSpecs_ListBroker": "Optional List broker lookup; not opened.", "ListSpecs_RentalType": "Optional Rental types lookup; not opened.", "ListSpecs_ListPrice": "Real List price; no purchase or charge executed.", "ListDemographics_Recency": "Input, not a proved integer setter.", "ListDemographics_Frequency": "Input, not a proved integer setter.", "ListDemographics_Monetary": "Real Monetary.", "ListDemographics_RecencyUnit": { "Weeks": 0, "Days": 1, "Months": 2, "Years": 4 }, "ListQuantities_PurchasedQuantity": "Integer Purchased; preserve unless independently justified definition-maintenance scope.", "ListQuantities_QuantityUsed": "Integer Used; do not rewrite usage counters as routine setup.", "NewButton": "Add customer membership, not root New; not invoked.", "DeleteButton": "Remove customer membership, not root Delete; not invoked.", "TargetContactList": "Customer Account number/Name/Type columns; no customer membership queried or changed." }, "listNameLookup": { "parent": "HeaderOverview1_ListType", "caption": "MCRListTypeTable_SysTL", "grid": "Grid", "columns": [ "Sel", "SysGen_Description" ], "procedure": "Match the approved exact list name and description. Follow current marked-row/first-column or parent-application guidance, then verify the parent ListType. Do not invent an OK button or create a missing list type automatically.", "observation": "The configuration lookup was empty and cancelled, not applied." }, "requiredInputs": [ "Exact approved Target market ID, Description and existing approved List name.", "For optional requested definition fields, explicit approved broker/rental references, price and demographic criteria in their actual types.", "Explicit RecencyUnit from Weeks0/Days1/Months2/Years4; no value3 was offered.", "No customer IDs, party data, broker personal details or campaign fixture is needed to author basic definition source." ], "expectedOutcome": "The precise basic target definition and approved list association are maintained/comparable while customers, purchased/used activity and campaign execution remain unchanged." } ```  ## Explicit future inputs  - Exact approved Target market ID, Description and existing approved List name. - For optional requested definition fields, explicit approved broker/rental references, price and demographic criteria in their actual types. - Explicit RecencyUnit from Weeks0/Days1/Months2/Years4; no value3 was offered. - No customer IDs, party data, broker personal details or campaign fixture is needed to author basic definition source.  - Explicit requested operation, UI company context and exact definition identity. - Explicit approved requested configuration values, preserving false, zero, blank and omitted values distinctly. - Independently approved existing reference names for lookup fields. No live lookup result, observed default or empty grid is an approved caller value. - Approval scope appropriate to the definition's actual shared/global behavior. The form showing CCUS does not prove company-isolated storage.  ### Target market definition, not customer extraction or campaign execution - UI read  Operation key: `source:d6689987c60970v0:ui-read`  Expected result: The precise basic target definition and approved list association are maintained/comparable while customers, purchased/used activity and campaign execution remain unchanged. This supported-source description is not a recorded business effect; existing-record Update requires current editability.  - 1. Open the subject's exact accepted Display menu in the intended UI company context. - 2. Filter/select the exact identity in its real list grid before touching details or links. Follow fresh pagination; an empty current page with HasNextPage true is not absence. - 3. Read the actual named detail controls and requested child grids only. Return identity, observed requested settings, comparison and precise unresolved facts; do not generate or process transactions. - 4. Use shared Read on exact Overview_TargetID and inspect the definition controls. Distinguish required List name from optional List broker and Rental types. - 5. Read only requested definition settings. Do not enumerate TargetContactList, invoke Add, export contacts or calculate campaign targets. - 6. If zero rows are visible with HasNextPage true, use an exact filter/fresh pagination in future; do not infer target absence from that transient page.  ### Target market definition, not customer extraction or campaign execution - UI create  Operation key: `source:d6689987c60970v0:ui-create`  Expected result: The precise basic target definition and approved list association are maintained/comparable while customers, purchased/used activity and campaign execution remain unchanged. This supported-source description is not a recorded business effect; existing-record Update requires current editability.  - 1. Before future authorized creation, search the full intended identity and report an existing/ambiguous match instead of duplicating or overwriting it. - 2. Use the observed SystemDefinedNewButton for the root definition only. Populate the actual required key and explicit approved requested settings, using actual lookup selection/application guidance where HasLookup is true. - 3. Reject an invalid/unselected required combobox value or an unsupported requested branch instead of accepting a blank/default to manufacture success. - 4. During future separately authorized execution, Save via SystemDefinedSaveButton, Refresh and reopen the same exact definition. Compare the key, all requested settings and unchanged nonrequested neighbors/children. - 5. Return uncertain persistence without blind replay. Do not execute a loyalty transaction, customer campaign or scheduler job to prove that a setup record saved. - 6. Use actual root SystemDefinedNewButton, approved TargetID/Description and actual ListType lookup. Populate only explicitly approved supported definition settings, preserve operational counters and leave customer membership untouched. Future Save/Refresh/reopen compares the same ID/list/description without creating customers or running a campaign.  ### Target market definition, not customer extraction or campaign execution - UI update  Operation key: `source:d6689987c60970v0:ui-update`  Expected result: The precise basic target definition and approved list association are maintained/comparable while customers, purchased/used activity and campaign execution remain unchanged. This supported-source description is not a recorded business effect; existing-record Update requires current editability.  - 1. Read/snapshot exactly one existing definition and preserve its identity; no automatic rename or Delete/recreate. - 2. Use only requested actual editable detail controls. Inspect current selected-record editability; do not invent an Edit button or assume a New-buffer field is writable on every existing record. - 3. For supported non-key fields, apply only the requested change during future authorization, Save/Refresh/reopen and compare the same exact identity and unchanged nonrequested settings. - 4. A requested unsupported identity/type/child change retains its precise hold; that does not erase the supported keyed Read or root Create source. - 5. Keep TargetID. Change only requested actual definition fields with reviewed impact, preserving all target membership and counters. Lookup dependencies require existing approved configuration; no party or list-type creation is inferred.  ## Entity review and non-alias boundaries  ```json "Bounded Target market search returned unrelated tax and budget entities. Do not substitute them, invent a customer-target API or require a positive entity match to author the actual UI source." ```

### Maintain campaign source codes for campaign execution in Dynamics 365 Commerce (30.45.100.500)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Commerce
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Publish loyalty program campaigns with Dynamics 365 Commerce (30.45.100.525)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Commerce
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Publish campaigns using LinkedIn Campaign Manager (30.45.100.550)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Publish campaigns in Microsoft Dynamics 365 Supply Chain Management (30.45.100.575)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Campaigns > Campaigns
- Menu item: smmProcessCampaignDefinition
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/capa-set-up-case-components

#### Manage marketing campaigns (Publish campaigns in Microsoft Dynamics 365 Supply Chain Management) (30.45.100.575.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Campaigns > Campaigns
- Menu item: smmProcessCampaignDefinition
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/capa-set-up-case-components

On the Campaign process page, perform the work that backs "Publish campaigns in Microsoft Dynamics 365 Supply Chain Management".

Test cases:

- `30.45.100.575.100.100` Create a Campaign process record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `30.45.100.575.100.200` View a Campaign process record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `30.45.100.575.100.400` Delete a Campaign process record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Maintain campaigns in Dynamics 365 Business Central (30.45.100.600)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Build a launch and channel activation kit with Copilot Cowork (30.45.100.700)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/

Marketing teams use Copilot Cowork to adapt the launch story for each audience and channel, creating briefs, decks, email copy, and talking points in Word, PowerPoint, and Outlook. Cowork assigns owners in a shared tracker and drafts updates in Teams, keeping every asset aligned with the core launch message before anything is sent.

### Create journeys from natural language using Copilot in Dynamics 365 Customer Insights - Journeys (30.45.100.800)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Customer Insights Journey
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation
- References: https://learn.microsoft.com/dynamics365/customer-insights/journeys/journey-creation-agent
https://learn.microsoft.com/dynamics365/customer-insights/journeys/copilot-overview

Marketers describe a campaign goal, audience, and timeline in everyday language, and Copilot in Dynamics 365 Customer Insights - Journeys, through the Journey Creation Agent, builds a journey structure with steps, timing, and branching from existing segments and content. Marketers refine the journey in the designer and publish it when ready.

## Run events (30.45.200.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Copilot Cowork
- Functional area: Business process catalog > Concept to market

### Manage events using Dynamics 365 Customer Insights - Journeys (30.45.200.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Customer Insights Journey
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Manage events using Power Pages (30.45.200.125)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Power Pages
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Manage events using LinkedIn Events (30.45.200.150)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Manage events using Microsoft Teams (30.45.200.175)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Teams
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Manage events using Microsoft 365 (30.45.200.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Microsoft 365
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Manage events using Microsoft Planner (30.45.200.225)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Microsoft 365
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Manage events using Microsoft Forms (30.45.200.250)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Microsoft 365
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Manage events using Microsoft SharePoint (30.45.200.275)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: SharePoint
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Manage events in Dynamics 365 Business Central (30.45.200.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Coordinate event execution with Copilot Cowork (30.45.200.400)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/

Event and marketing teams use Copilot Cowork to coordinate speakers, customer meetings, event content, social post drafts, and follow-ups from one session. Cowork schedules meetings in Outlook, drafts materials and updates in Word and Teams, and keeps a running status view, with the organizer approving each invitation or message before it is sent.

## Track campaign expenses (30.45.300.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Business process catalog > Concept to market

### Manage campaign expenses using Dynamics 365 Customer Insights - Journeys (30.45.300.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Customer Insights Journey
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Manage campaign expenses using Microsoft 365 (30.45.300.125)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Microsoft 365
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Manage campaign expenses using Microsoft Dynamics 365 Finance (30.45.300.150)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Manage campaign expenses using campaigns in Microsoft Dynamics 365 Supply Chain Management (30.45.300.175)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Campaigns > Campaigns
- Menu item: smmProcessCampaignDefinition
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/capa-set-up-case-components

#### Manage marketing campaigns (Manage campaign expenses using campaigns in Microsoft Dynamics 365 Supply Chain Management) (30.45.300.175.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Campaigns > Campaigns
- Menu item: smmProcessCampaignDefinition
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/capa-set-up-case-components

On the Campaign process page, perform the work that backs "Manage campaign expenses using campaigns in Microsoft Dynamics 365 Supply Chain Management".

Test cases:

- `30.45.300.175.100.100` Create a Campaign process record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `30.45.300.175.100.200` View a Campaign process record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `30.45.300.175.100.400` Delete a Campaign process record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Manage campaign expenses using projects in Microsoft Dynamics 365 Project Operations (30.45.300.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Use projects to manage marketing expenses in Dynamics 365 Business Central (30.45.300.225)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

## Oversee active campaigns (30.45.400.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Copilot Cowork
- Functional area: Business process catalog > Concept to market

### Manage website using Power Pages (30.45.400.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Power Pages
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Manage website using the Azure stack (30.45.400.125)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Azure
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Manage B2B website using Dynamics 365 Commerce (30.45.400.150)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Commerce
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Manage B2C website using Dynamics 365 Commerce (30.45.400.175)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Commerce
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Manage social media campaigns in Dynamics 365 Customer Insights - Journeys (30.45.400.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Customer Insights Journey
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Manage social media campaigns using Power Automate (30.45.400.225)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Power Automate
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Manage email campaigns in Dynamics 365 Customer Insights - Journeys (30.45.400.250)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Customer Insights Journey
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Manage email campaigns using Power Automate (30.45.400.275)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Power Automate
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Manage text message campaigns in Dynamics 365 Customer Insights - Journey (30.45.400.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Customer Insights Journey
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Manage text message campaigns using Power Automate (30.45.400.325)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Power Automate
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Manage television campaigns in Dynamics 365 Customer Insights - Journeys (30.45.400.350)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Customer Insights Journey
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Manage radio campaigns in Dynamics 365 Customer Insights - Journeys (30.45.400.375)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Customer Insights Journey
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Manage online advertisement campaigns in Dynamics 365 Customer Insights - Journeys (30.45.400.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Customer Insights Journey
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Manage online advertisement campaigns in Microsoft Advertising (30.45.400.425)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Manage printed media campaigns in Dynamics 365 Customer Insights - Journeys (30.45.400.450)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Customer Insights Journey
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Review call center catalogs for active campaigns in Dynamics 365 Commerce (30.45.400.475)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Commerce
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Review campaign source codes for active campaigns in Dynamics 365 Commerce (30.45.400.500)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Commerce
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Manage loyalty program campaigns with Dynamics 365 Commerce (30.45.400.525)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Commerce
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Manage campaigns using LinkedIn Campaign Manager (30.45.400.550)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Manage campaigns in Microsoft Dynamics 365 Supply Chain Management (30.45.400.575)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Campaigns > Campaigns
- Menu item: smmProcessCampaignDefinition
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/capa-set-up-case-components

#### Manage marketing campaigns (Manage campaigns in Microsoft Dynamics 365 Supply Chain Management) (30.45.400.575.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Campaigns > Campaigns
- Menu item: smmProcessCampaignDefinition
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/capa-set-up-case-components

On the Campaign process page, perform the work that backs "Manage campaigns in Microsoft Dynamics 365 Supply Chain Management".

Test cases:

- `30.45.400.575.100.100` Create a Campaign process record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `30.45.400.575.100.200` View a Campaign process record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `30.45.400.575.100.400` Delete a Campaign process record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Review media types in Dynamics 365 Supply Chain Management (30.45.400.575.610)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Compaigns > Media types
- Menu item: smmCampaignMediaTypeGroup
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

Media types classify the communication media used for sales and marketing campaigns. Marketing administrators create values that reflect the channels the organization actually plans and reports on, such as email, telephone, print, events, or another governed medium. Give each type a clear name and description, distinguish media from campaign groups and target audiences, and avoid duplicate values that differ only in spelling or team terminology. A stable media vocabulary helps campaign planners describe execution consistently and enables meaningful comparison of activity, cost, response, and effectiveness where related reporting uses the classification. Review historical campaigns before renaming or retiring a value so prior results remain interpretable. Validate the list with campaign owners and reporting stakeholders before broad use. Questions to ask include which media distinctions influence planning or performance analysis, how emerging channels are governed, and who decides when two media should be reported separately. Listen for indicators such as free-text channel names, duplicated media categories, campaigns assigned to a generic catch-all, inconsistent terminology across teams, or reports that cannot compare results by communication medium. Owner mapping requires review before publication.

Test cases:

- `30.45.400.575.610.100` View media types — Read procedure for media types using the cached Media types form profile.
- `30.45.400.575.610.200` Open Link account for media types — Link account procedure for media types using the cached Media types form profile.

### Run a campaign execution command center with Copilot Cowork (30.45.400.600)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/

Campaign managers use Copilot Cowork to track campaign workstreams, owners, blockers, approvals, and launch milestones across email, Teams, and shared files. Cowork maintains a status tracker and drafts weekly status updates on a schedule, which the campaign manager reviews and approves before they are sent.

## Govern marketing content and messaging (30.45.500.000)

- Work item type: Process
- Type: Setup
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Business process catalog > Concept to market
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/concept-to-market-areas
https://learn.microsoft.com/microsoft-365/copilot/cowork/

Govern marketing content and messaging covers checking campaign assets and field use against approved messaging and brand standards and routing fixes to content owners. Scenarios include governing messaging and publishing field guidance, and auditing large sets of content for messaging drift, with Copilot Cowork.

### Govern messaging and activate field guidance with Copilot Cowork (30.45.500.100)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/

Product marketing teams use Copilot Cowork to review how approved messaging appears across assets and field feedback, identify drift from the standard, and route fixes to content owners. Cowork then drafts updated field guidance and shares it through Teams and email after the marketer approves it.

### Audit content for messaging drift with Copilot Cowork (30.45.500.200)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/

Marketing teams use Copilot Cowork to check large sets of documents and presentations in SharePoint and OneDrive against approved messaging and brand standards. Cowork lists deviations by impact and drafts fix requests to asset owners, which the marketer reviews before they are sent.
