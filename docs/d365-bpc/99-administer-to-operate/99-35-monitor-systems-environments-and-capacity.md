# Monitor systems, environments, and capacity (99.35.000.000)

End-to-end process: **Administer to operate** (99.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Field Service; Finance; Supply Chain Management; Azure; Commerce; Customer Service; Human Resources; Power Apps; Project Operations; Sales; SharePoint; Microsoft 365 Copilot
- Functional area: Business process catalog > Administer to operate
- References: https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/administer-to-operate-introduction

Operations owners monitor the condition and capacity of systems and environments that support the business. They relate operational signals to service impact and coordinate investigation when performance or availability degrades. Monitoring includes identifying dependencies and responsibility for responding to alerts. The outcome supports reliable operations without equating a healthy technical indicator with a completed business service.


## Monitor system usage (99.35.010.000)

- Work item type: Process
- Type: Analytical
- Status: 30 - Updated
- Products: Field Service; Finance; Supply Chain Management; Azure; Commerce; Customer Service; Human Resources; Project Operations; Sales; Microsoft 365 Copilot; Power Apps
- Functional area: Business process catalog > Administer to operate

### View currently signed-in users in finance and operations apps (99.35.010.050)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > System administration

Review current client sessions and server-instance context while monitoring system usage.

#### Review current user sessions in finance and operations apps (99.35.010.050.910)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Menu path: System administration > Users > Online users
- Menu item: SysUsersOnline
- Functional area: Functional areas > Information technology > Applications > System administration

Review current user sessions in finance and operations apps is performed by support administrators when the business needs to review or maintain this surface. Open System administration > Users > Online users from the home page. Relevant captured information includes Alias, Network domain, User ID, User name. Use the supported operations recorded in the child test cases; do not assume that an empty page or an uninspected dialog supports editing. Review the applicable record or page context before invoking a named action. Stop at the captured boundary when a continuation is not documented, and hand unresolved questions to the responsible owner. Questions to ask include what conditions justify forced sign-out, who may authorize it, and how affected users are notified. Listen for indicators such as abandoned sessions, repeated disconnections, and unsaved work at risk.

Test cases:

- `99.35.010.050.910.100` View online user — Start at the Dynamics 365 home page with access to System administration > Users > Online users. Use an authorized test context and project-supplied values when a record is required. Objective: View online user. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.
- `99.35.010.050.910.200` End sessions — Start at the Dynamics 365 home page with access to System administration > Users > Online users. Use an authorized test context and project-supplied values when a record is required. Objective: End sessions. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.

### Monitor active user sign-ins in finance and operations apps (99.35.010.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/entra/identity/monitoring-health/concept-sign-ins

#### Monitor active user sign-ins on the User log page (99.35.010.100.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Menu path: System administration > Inquiries > User log
- Menu item: SysUserLog
- Functional area: Functional areas > Information technology > Applications > System administration

On the User log page, perform the work that backs "Monitor active user sign-ins in finance and operations apps".

Test cases:

- `99.35.010.100.100.200` View a User log record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `99.35.010.100.100.300` Update a User log record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `99.35.010.100.100.400` Delete a User log record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Monitor active user sign-ins in customer engagement apps (99.35.010.110)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/entra/identity/monitoring-health/concept-sign-ins

Product-specific variant (steps differ per product). Ref: https://learn.microsoft.com/entra/identity/monitoring-health/concept-sign-ins

### Monitor active user sign-ins in Microsoft Entra ID (99.35.010.120)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Azure
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/entra/identity/monitoring-health/concept-sign-ins

Product-specific variant (steps differ per product). Ref: https://learn.microsoft.com/entra/identity/monitoring-health/concept-sign-ins

### Monitor historical user sign-ins in finance and operations apps (99.35.010.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/entra/identity/monitoring-health/concept-sign-ins

#### Monitor historical user sign-ins on the User log page (99.35.010.200.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Menu path: System administration > Inquiries > User log
- Menu item: SysUserLog
- Functional area: Functional areas > Information technology > Applications > System administration

On the User log page, perform the work that backs "Monitor historical user sign-ins in finance and operations apps".

Test cases:

- `99.35.010.200.100.200` View a User log record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `99.35.010.200.100.300` Update a User log record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `99.35.010.200.100.400` Delete a User log record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Monitor historical user sign-ins in customer engagement apps (99.35.010.210)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/entra/identity/monitoring-health/concept-sign-ins

Product-specific variant (steps differ per product). Ref: https://learn.microsoft.com/entra/identity/monitoring-health/concept-sign-ins

### Monitor historical user sign-ins in Microsoft Entra ID (99.35.010.220)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Azure
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/entra/identity/monitoring-health/concept-sign-ins

Product-specific variant (steps differ per product). Ref: https://learn.microsoft.com/entra/identity/monitoring-health/concept-sign-ins

### Monitor usage of Microsoft 365 Copilot in the Microsoft 365 admin center (99.35.010.300)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/admin/activity-reports/microsoft-365-copilot-usage

Administrators use the Copilot usage report in the Microsoft 365 admin center to track enabled users, active users, and prompts submitted over 7, 28, 90, or 180 days. The report breaks down adoption by app, such as Teams, Outlook, Word, Excel, and PowerPoint, and per-user activity can be exported for analysis.

### Monitor usage of Copilot Chat in the Microsoft 365 admin center (99.35.010.400)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/admin/activity-reports/microsoft-copilot-usage

Administrators use the Copilot Chat usage report in the Microsoft 365 admin center to track active users, prompts submitted, and active days for users who do not have a Microsoft 365 Copilot license. The report compares usage across entry points such as Teams, Outlook, and Microsoft Edge, and user-level data can be exported.

### Monitor Copilot adoption for Power Platform in the Power Platform admin center (99.35.010.500)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Power Apps
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/power-platform/admin/copilot/copilot-hub

Administrators use the Copilot area of the Power Platform admin center to review usage and cost insights for Copilot and agents across Power Platform and Dynamics 365. Product pages show active agents, agent session success rates, and message consumption for Copilot Studio, and the What's new page highlights upcoming AI capabilities to prepare for.

## Monitor system performance and health (99.35.020.000)

- Work item type: Process
- Type: Analytical
- Status: 30 - Updated
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Project Operations; Sales; Microsoft 365 Copilot
- Functional area: Business process catalog > Administer to operate
- References: https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/administer-to-operate-introduction

Platform operations teams observe system health and performance to identify emerging or active problems. They consider which signals indicate a meaningful service impact and who should respond. Review distinguishes transient variation from conditions needing investigation. The outcome is actionable operational awareness and an accountable response path.

### Monitor SQL database health (99.35.020.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Functional areas > Information technology > Applications > System administration

### Monitor form load performance (99.35.020.150)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Functional areas > Information technology > Applications > System administration

#### Inspect System administration > Setup > Client performance options (99.35.020.150.100)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Finance
- Menu path: System administration > Setup > Client performance options
- Menu item: &mi=Display:SysClientPerf
- Functional area: Functional areas > Information technology > Applications > System administration

Read-only inspection of System administration > Setup > Client performance options through &mi=Display:SysClientPerf. Client/form performance options definition; not a measured benchmark or applied performance change. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `99.35.020.150.100.100` Read System administration > Setup > Client performance options — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Open SysClientPerf/Client performance options as a dialog. Read each requested exact control; company context CCUS does not establish company-only scope. ClientConnectivity help explicitly says its internet-dependent features apply to all users. - 3. Checkboxes exposed: NavigationBarLegacy, FeatureCallout, FactBoxes, AllowRemotePartExecutionBoxes, TileCounts, AutomaticEnhancedPreviews, AllowPersonalization, AllowAsyncSandboxExecution, AllowRecursionDepthValidation, DocumentHandlingCounts, ClientConnectivity, SkypePresence, UserConnections_LastValueUserConnection and UserConnections_TransactionLogUserConnection. - 4. Integer controls are MaxNumberOfTopLevelForms, MaxNumberOfNestedWaitCalls, MaxNumberOfStaticExportRows and MaxNumberOfReactGridRows. MaxNumberOfStickyWebSessionsPerUser and MaxNumberOfServicesSessionsPerUser are explicitly readonly and must remain comparisons. - 5. Actual help distinguishes remote-form-part execution, feature callouts, browser grid dataset size and all-user internet features. SkypePresence is labelled Deprecated; do not silently modernize that field or conflate it with another presence product. - 6. Return actual values and complete matched scope, or exact missing/ambiguous/different identity; leave configuration unchanged without New, reference application, Save, OK, generation or activation.
- `99.35.020.150.100.110` Prepare: Requested configuration source and application boundary — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-client-performance-options version: 2.0-grounded-source description: Use for precisely scoped Client performance options source procedures. metadata: kind: deliverable-skill schemaVersion: 2.0-grounded-source microsoftId: d6689987c56760v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Finance aliases: - d6689987c56760v0 ---  # System administration > Setup > Client performance options  ## Description  Client performance options control selected external connections made by the Finance and Operations web client. System administrators use the page when deployment network policy, on-premises connectivity, troubleshooting, or privacy requirements require client integrations to be disabled even though internet access is technically available. Treat each option as a distinct behavior decision: identify the affected client feature, business users, network dependency, security owner, and validation scenario before changing it. Disabling internet connectivity can reduce or remove experiences that depend on external services, and a separate presence option can control the related communication-service connection where that capability remains applicable. Coordinate changes with network, security, support, and business owners, and test the client from representative locations and browsers. Questions to ask include which external experiences are permitted, how disconnected users complete affected work, and who approves a restriction. Listen for indicators such as blocked outbound traffic, inconsistent client behavior by location, troubleshooting changes left enabled, obsolete presence expectations, or users relying on a feature that network policy prevents.  ## Execution contract  Menu path: `System administration > Setup > Client performance options` Menu item: `&mi=Display:SysClientPerf`  ## Grounded source scope  Require caller-approved `@company`, the named operation, complete existing-record or requested new-definition identity and only its explicit inputs. Preserve omission versus intentional blank, false and zero. Accepted catalog Description and retained richer/fallback business copy are distinct; neither is rewritten. Keep existing metadata execution/readiness authority and all target configuration/localization/feature gates. Source authoring is not execution permission or an approved owning graph.  Read uses the exact accepted menu/context and freshly resolved unique full identity, including actual parent, period, report/design, module/reference or company discriminators. Missing or ambiguous identities remain explicit discrepancies, not a first-row choice or a new fixture. Filtering clears marks; specify the intended marking and inspect actual returned state rather than assume an Unmarked request was honored. Read/inspection does not commit, generate, apply references or trigger business effects.  Readonly ReferenceGroup wrappers and child display inputs/Links are not raw setters. HasLookup does not establish editability or compatibility. Resolve exact approved reference through its actual context-specific lookup and descriptive identity, fresh pagination/row resolution and actual parent application; unresolved application stays a precise requested-branch hold. Null/omitted editability is unknown. A named positive New header remains positive source even without historical Save; empty buffers/zeroes/current policy values are not defaults or persistence. Child entry, selected-record lifecycle, owner, domain and application gaps do not erase basic header source.  The candidate procedures below describe bounded source-supported preparation, not a write/replay recipe. Future mutation requires separate authorization for the exact target/payload, current editable required controls, genuine commit control and independently reselected full-identity/all-requested-value comparison plus omitted-field before-images. Client options use actual OK, task dialogs their actual Ok, image content has no supported upload contract, and parameter/number mappings do not acquire a generic Save guarantee. Preserve warnings/errors/uncertain effects and stop without retry, silent field removal, policy default, reference substitution or transport switch.  ## Retained target gates  - Products MS BPC: `Finance` - Configuration keys MS BPC: `EnvironmentAdministration`  ## Explicit inputs  | Input | Type/scope | Binding | | --- | --- | --- | | `@company` | explicit authorized scope | Observed CCUS is not a default; preserve any wider actual setting scope. | | `@requestedOptions` | sparse explicit typed map | Fourteen named checkbox Booleans/four named Integers only; current editability and affected scope must agree, no inferred numeric bounds. | | `@limitsExpected` | optional comparisons | Readonly MaxNumberOfStickyWebSessionsPerUser/MaxNumberOfServicesSessionsPerUser. | | `@authorizedScope` | required scope context | EnvironmentAdministration/client/all-user context; ClientConnectivity help applies to all users, not company-only CCUS. |  ## Specific source boundaries  Fourteen checkbox/four integer options, two readonly limits; explicit actual OK is the only represented apply boundary, not generic Save. Cancel is nonapplying. No bounds, restart, measured performance/privacy/network outcome or company-only scope inferred.  ### Exact context-scoped Read  Operation key: `source:d6689987c56760v0:read`  Expected result: Return selected current client options and their documented affected scope. A future authorized change would require option readback; network connectivity, privacy compliance or measured performance improvement is not demonstrated by the dialog.  - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Open SysClientPerf/Client performance options as a dialog. Read each requested exact control; company context CCUS does not establish company-only scope. ClientConnectivity help explicitly says its internet-dependent features apply to all users. - 3. Checkboxes exposed: NavigationBarLegacy, FeatureCallout, FactBoxes, AllowRemotePartExecutionBoxes, TileCounts, AutomaticEnhancedPreviews, AllowPersonalization, AllowAsyncSandboxExecution, AllowRecursionDepthValidation, DocumentHandlingCounts, ClientConnectivity, SkypePresence, UserConnections_LastValueUserConnection and UserConnections_TransactionLogUserConnection. - 4. Integer controls are MaxNumberOfTopLevelForms, MaxNumberOfNestedWaitCalls, MaxNumberOfStaticExportRows and MaxNumberOfReactGridRows. MaxNumberOfStickyWebSessionsPerUser and MaxNumberOfServicesSessionsPerUser are explicitly readonly and must remain comparisons. - 5. Actual help distinguishes remote-form-part execution, feature callouts, browser grid dataset size and all-user internet features. SkypePresence is labelled Deprecated; do not silently modernize that field or conflate it with another presence product. - 6. Return actual values and complete matched scope, or exact missing/ambiguous/different identity; leave configuration unchanged without New, reference application, Save, OK, generation or activation.  ### Requested configuration source and application boundary  Operation key: `source:d6689987c56760v0:configurecandidate`  Expected result: Return selected current client options and their documented affected scope. A future authorized change would require option readback; network connectivity, privacy compliance or measured performance improvement is not demonstrated by the dialog.  - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Only explicitly requested, appropriately authorized environment options are candidates. Preserve all unrelated values and readonly limits; observed 100/10/0/25000 and current checkbox states are not recommended defaults or numeric bounds. - 3. Actual commit control is OK, not a root Save or invented confirmation sequence; Cancel is the non-applying exit. Read-only inspection uses actual Cancel without changing a value.

### Monitor analytics performance (99.35.020.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > System administration

### Monitor interactive performance using Trace Parser (99.35.020.250)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Functional areas > Information technology > Applications > System administration

### Monitor batch performance (99.35.020.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Functional areas > Information technology > Applications > System administration

### Monitor session performance using Trace Parser (99.35.020.350)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Functional areas > Information technology > Applications > System administration

### Monitor dashboard performance and KPI cache (99.35.020.400)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Functional areas > Information technology > Applications > System administration

#### Create and configure data cache configuration in Dynamics 365 Finance (99.35.020.400.810)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Menu path: System administration > Setup > Data cache > KPI cache configuration
- Menu item: KPIDataCacheConfiguration
- Functional area: Functional areas > Information technology > Applications > System administration

Use the captured Data cache configuration surface to create and configure data cache configuration in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `99.35.020.400.810.100` Update data cache configuration — Prerequisite: open the cached Data cache configuration page and perform one profile-supported objective: Update data cache configuration. Do not infer continuation beyond captured controls.
- `99.35.020.400.810.200` View data cache configuration — Prerequisite: open the cached Data cache configuration page and perform one profile-supported objective: View data cache configuration. Do not infer continuation beyond captured controls.
- `99.35.020.400.810.300` Enable all — Prerequisite: open the cached Data cache configuration page and perform one profile-supported objective: Enable all. Do not infer continuation beyond captured controls.
- `99.35.020.400.810.400` Disable all — Prerequisite: open the cached Data cache configuration page and perform one profile-supported objective: Disable all. Do not infer continuation beyond captured controls.
- `99.35.020.400.810.500` Delete data cache configuration — Prerequisite: open the cached Data cache configuration page and perform one profile-supported objective: Delete data cache configuration. Do not infer continuation beyond captured controls.

#### Create and configure data cache configuration in Dynamics 365 Finance (99.35.020.400.820)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Menu path: System administration > Setup > Data cache > KPI detail data cache configuration
- Menu item: KPIDetailDataCacheConfiguration
- Functional area: Functional areas > Information technology > Applications > System administration

Use the captured Data cache configuration surface to create and configure data cache configuration in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `99.35.020.400.820.100` Update data cache configuration — Prerequisite: open the cached Data cache configuration page and perform one profile-supported objective: Update data cache configuration. Do not infer continuation beyond captured controls.
- `99.35.020.400.820.200` View data cache configuration — Prerequisite: open the cached Data cache configuration page and perform one profile-supported objective: View data cache configuration. Do not infer continuation beyond captured controls.
- `99.35.020.400.820.300` Enable all — Prerequisite: open the cached Data cache configuration page and perform one profile-supported objective: Enable all. Do not infer continuation beyond captured controls.
- `99.35.020.400.820.400` Disable all — Prerequisite: open the cached Data cache configuration page and perform one profile-supported objective: Disable all. Do not infer continuation beyond captured controls.
- `99.35.020.400.820.500` Delete data cache configuration — Prerequisite: open the cached Data cache configuration page and perform one profile-supported objective: Delete data cache configuration. Do not infer continuation beyond captured controls.

#### Create and configure data cache configuration in Dynamics 365 Finance (99.35.020.400.830)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Menu path: System administration > Setup > Data cache > Tile data cache configuration
- Menu item: TileDataCacheConfiguration
- Functional area: Functional areas > Information technology > Applications > System administration

Use the captured Data cache configuration surface to create and configure data cache configuration in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `99.35.020.400.830.100` Update data cache configuration — Prerequisite: open the cached Data cache configuration page and perform one profile-supported objective: Update data cache configuration. Do not infer continuation beyond captured controls.
- `99.35.020.400.830.200` View data cache configuration — Prerequisite: open the cached Data cache configuration page and perform one profile-supported objective: View data cache configuration. Do not infer continuation beyond captured controls.
- `99.35.020.400.830.300` Enable all — Prerequisite: open the cached Data cache configuration page and perform one profile-supported objective: Enable all. Do not infer continuation beyond captured controls.
- `99.35.020.400.830.400` Disable all — Prerequisite: open the cached Data cache configuration page and perform one profile-supported objective: Disable all. Do not infer continuation beyond captured controls.
- `99.35.020.400.830.500` Delete data cache configuration — Prerequisite: open the cached Data cache configuration page and perform one profile-supported objective: Delete data cache configuration. Do not infer continuation beyond captured controls.

#### Maintain data cache parameter in Dynamics 365 Finance (99.35.020.400.910)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Menu path: System administration > Setup > Data cache > Data cache parameters
- Menu item: SysDataCacheParameters
- Functional area: Functional areas > Information technology > Applications > System administration

Maintain data cache parameter in Dynamics 365 Finance is performed by system administrators when the business needs to review or maintain this surface. Open System administration > Setup > Data cache > Data cache parameters from the home page. Relevant captured information includes Enabled, Force refresh on cache miss, Refresh frequency threshold. Use the supported operations recorded in the child test cases; do not assume that an empty page or an uninspected dialog supports editing. Review the applicable record or page context before invoking a named action. Stop at the captured boundary when a continuation is not documented, and hand unresolved questions to the responsible owner. Questions to ask include how stale dashboard data is detected, what refresh delay is acceptable, and who authorizes a cache flush. Listen for indicators such as stale indicators, refresh delays, and competing performance requirements.

Test cases:

- `99.35.020.400.910.100` Update data cache parameter — Start at the Dynamics 365 home page with access to System administration > Setup > Data cache > Data cache parameters. Use an authorized test context and project-supplied values when a record is required. Objective: Update data cache parameter. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.
- `99.35.020.400.910.200` View data cache parameter — Start at the Dynamics 365 home page with access to System administration > Setup > Data cache > Data cache parameters. Use an authorized test context and project-supplied values when a record is required. Objective: View data cache parameter. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.
- `99.35.020.400.910.300` Flush system cache — Start at the Dynamics 365 home page with access to System administration > Setup > Data cache > Data cache parameters. Use an authorized test context and project-supplied values when a record is required. Objective: Flush system cache. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.

#### Maintain data cache configuration in Dynamics 365 Finance (99.35.020.400.920)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Menu path: System administration > Setup > Data cache > Data set cache configuration
- Menu item: SysDataSetCacheConfiguration
- Functional area: Functional areas > Information technology > Applications > System administration

Maintain data cache configuration in Dynamics 365 Finance is performed by system administrators when the business needs to review or maintain this surface. Open System administration > Setup > Data cache > Data set cache configuration from the home page. Relevant captured information includes Batch group, Change detection method, Consumer, Enabled. Use the supported operations recorded in the child test cases; do not assume that an empty page or an uninspected dialog supports editing. Review the applicable record or page context before invoking a named action. Stop at the captured boundary when a continuation is not documented, and hand unresolved questions to the responsible owner. Questions to ask include how teams select datasets for caching, what conditions justify disabling a cache, and who owns recovery. Listen for indicators such as slow refreshes, inconsistent data visibility, and differing dataset priorities.

Test cases:

- `99.35.020.400.920.100` Update data cache configuration — Start at the Dynamics 365 home page with access to System administration > Setup > Data cache > Data set cache configuration. Use an authorized test context and project-supplied values when a record is required. Objective: Update data cache configuration. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.
- `99.35.020.400.920.200` View data cache configuration — Start at the Dynamics 365 home page with access to System administration > Setup > Data cache > Data set cache configuration. Use an authorized test context and project-supplied values when a record is required. Objective: View data cache configuration. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.
- `99.35.020.400.920.400` Enable all — Start at the Dynamics 365 home page with access to System administration > Setup > Data cache > Data set cache configuration. Use an authorized test context and project-supplied values when a record is required. Objective: Enable all. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.
- `99.35.020.400.920.500` Disable all — Start at the Dynamics 365 home page with access to System administration > Setup > Data cache > Data set cache configuration. Use an authorized test context and project-supplied values when a record is required. Objective: Disable all. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.
- `99.35.020.400.920.600` Delete data cache configuration — Start at the Dynamics 365 home page with access to System administration > Setup > Data cache > Data set cache configuration. Use an authorized test context and project-supplied values when a record is required. Objective: Delete data cache configuration. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.

### Monitor integration performance (99.35.020.450)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > System administration

### Monitor performance against goals (99.35.020.500)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > System administration

### Monitor plug-in code performance (99.35.020.550)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > System administration

### Monitor X++ code performance in finance and operations apps (99.35.020.600)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > System administration

### Monitor environment health for finance and operations apps by using Azure Data Explorer (99.35.020.650)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > System administration

### Alert on degrading channel performance in Dynamics 365 Contact Center (99.35.020.700)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

In Dynamics 365 Contact Center, operations teams observe channel-performance signals and direct meaningful degradation to the responsible responders. Alerts identify a condition for investigation rather than establish its cause or restoration. The outcome is actionable operational awareness and an accountable response path.

#### Collect channel diagnostic logs for degrading performance in Dynamics 365 Contact Center (99.35.020.700.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/azure/azure-monitor/alerts/alerts-create-log-alert-rule
https://learn.microsoft.com/en-us/azure/communication-services/concepts/analytics/enable-logging
https://learn.microsoft.com/en-us/azure/communication-services/concepts/analytics/logs/voice-and-video-logs

An operations administrator configures diagnostic collection when contact center channel performance needs an observable history for support. For Dynamics 365 Contact Center voice and messaging services, diagnostic collection uses Azure Communication Services and an Azure Log Analytics workspace. The administrator identifies the communication resource and the workspace intended to receive its logs. A named diagnostic setting and log selection define the collection arrangement in the experience. Collection needs to be established before the events of interest because logging is not retrospective. Log collection is separate from defining an alert or deciding that performance has degraded. Missing workspace ownership or unclear data scope should be resolved with the operations team. The handoff is a diagnostic data source for subsequent quality investigation and alert design. Questions to ask include which service symptoms need investigation, who owns the collected logs, and how the team recognizes a collection gap before an incident occurs. Listen for indicators such as incidents reported with no relevant history, communication resources sending logs to an unknown workspace, and teams expecting diagnostic data from before collection began.

Test cases:

- `99.35.020.700.010.010` Add a diagnostic setting for the communication resource in Dynamics 365 Contact Center — Prerequisite: an Azure Communication Services resource and a Log Analytics workspace; data is not stored retroactively. Design only; do not save.

#### Alert operations on degraded channel performance in Dynamics 365 Contact Center (99.35.020.700.020)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/azure/azure-monitor/alerts/alerts-create-log-alert-rule
https://learn.microsoft.com/en-us/azure/communication-services/concepts/analytics/enable-logging
https://learn.microsoft.com/en-us/azure/communication-services/concepts/analytics/logs/voice-and-video-logs

An operations administrator defines alerting when collected channel diagnostics need to prompt timely investigation. For Dynamics 365 Contact Center, the experience uses Azure log search alerts against the diagnostic workspace. The administrator relates the alert condition to a meaningful service symptom rather than choosing an unexplained threshold. Alert actions need an accountable recipient who can investigate and coordinate response. The voice and video insights dashboard and Call Diagnostics provide additional quality-review context. An alert is a signal for investigation, not proof of the underlying cause or an automatic service correction. Missing logs, excessive noise, or unclear response ownership should be addressed before the alert is relied on. The outcome is a coordinated monitoring and escalation arrangement for the team supporting channel operations. Questions to ask include what degradation warrants an immediate response, who acts on the signal outside normal hours, and how false positives are reviewed without hiding genuine service problems. Listen for indicators such as alerts with no receiving owner, thresholds chosen without operational meaning, and repeated notifications that do not lead to investigation.

Test cases:

- `99.35.020.700.020.010` Create a log search alert rule for degraded calls in Dynamics 365 Contact Center — Logs must be flowing to the workspace, with alert thresholds chosen by the customer. Design only; do not save.
- `99.35.020.700.020.020` Review call quality with the voice and video insights dashboard in Dynamics 365 Contact Center — Prerequisite: logs are collected. Design only.

### Monitor service health for Microsoft 365 Copilot in the Microsoft 365 admin center (99.35.020.710)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/enterprise/view-service-health

Administrators check the Service health page in the Microsoft 365 admin center for incidents and advisories that affect Microsoft 365 Copilot before they troubleshoot or contact support. They can sign up for email notifications about new incidents and status changes and report issues that are not yet listed.

## Detect synchronous integrations failures (99.35.030.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Power Apps
- Functional area: Business process catalog > Administer to operate

### Detect dual-write integration failures in Microsoft Dataverse (99.35.030.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Power Apps
- Functional area: Functional areas > Information technology > Applications > System administration

## Detect asynchronous integrations failures (99.35.040.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Finance; Azure
- Functional area: Business process catalog > Administer to operate

### Detect business event integration failures in finance and operations apps (99.35.040.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > System administration

### Detect data management integration failures in finance and operations apps (99.35.040.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > System administration

### Detect integration failures using Azure Application Insights in Microsoft Azure (99.35.040.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Azure
- Functional area: Functional areas > Information technology > Applications > System administration

## Correct synchronous integration failures (99.35.050.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Finance; Azure; Power Apps
- Functional area: Business process catalog > Administer to operate

### Correct dual-write integration failures in Microsoft Dataverse (99.35.050.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Power Apps
- Functional area: Functional areas > Information technology > Applications > System administration

### Correct business event integration failures in finance and operations apps (99.35.050.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > System administration

### Correct data management integration failures in finance and operations apps (99.35.050.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > System administration

### Correct integration failures identified in Azure Application Insights in Microsoft Azure (99.35.050.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Azure
- Functional area: Functional areas > Information technology > Applications > System administration

## Monitor storage capacity (99.35.060.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Power Apps
- Functional area: Business process catalog > Administer to operate

### Monitor storage capacity in the Power Platform admin center (99.35.060.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Power Apps
- Functional area: Functional areas > Information technology > Applications > System administration

## Reclaim database storage (99.35.070.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Project Operations; Sales
- Functional area: Business process catalog > Administer to operate

### Clean up the relevance search (99.35.070.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Functional areas > Information technology > Applications > System administration

### Clean up staging tables (99.35.070.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Functional areas > Information technology > Applications > System administration

### Set defaults for cleaning up staging tables (99.35.070.300)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > System administration

### Clean up database log (99.35.070.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Functional areas > Information technology > Applications > System administration

### Clean up parm tables (99.35.070.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Functional areas > Information technology > Applications > System administration

## Configure and manage file storage (99.35.080.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Field Service; Azure; Customer Service; Sales; SharePoint
- Functional area: Business process catalog > Administer to operate

### Configure SharePoint document storage in customer engagement apps (99.35.080.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > System administration

### Configure Azure Blob file storage in customer engagement apps (99.35.080.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > System administration

### Configure document handling for SharePoint (99.35.080.300)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: SharePoint
- Functional area: Functional areas > Information technology > Applications > System administration

### Configure document handling for Azure Blob in Microsoft Azure (99.35.080.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Azure
- Functional area: Functional areas > Information technology > Applications > System administration

## Clean up and view log storage (99.35.090.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Field Service; Customer Service; Sales
- Functional area: Business process catalog > Administer to operate

### Clean up and view log storage in Dynamics 365 customer engagement apps (99.35.090.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > System administration

## Purge and archive business data (99.35.100.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Finance; Supply Chain Management
- Functional area: Business process catalog > Administer to operate

### Archive inventory transactions in Dynamics 365 Supply Chain Management (99.35.100.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Information technology > Applications > System administration

### Archive general ledger data in Dynamics 365 Finance (99.35.100.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > System administration

### Archive sales orders in Dynamics 365 Supply Chain Management (99.35.100.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

### Configure the purge and archival feature in finance and operations apps (99.35.100.400)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > System administration
