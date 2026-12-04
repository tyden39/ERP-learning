# Manage data migration, updates, and ongoing maintenance (99.55.000.000)

End-to-end process: **Administer to operate** (99.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Other; Power Apps; Project Operations
- Functional area: Business process catalog > Administer to operate
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/administer-to-operate-manage-data-synchronization-overview


## Manage the initial synchronization of data (99.55.010.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Other; Power Apps; Project Operations
- Functional area: Business process catalog > Administer to operate

### Manage initial data synchronization using dual write in Microsoft Dataverse (99.55.010.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Power Apps
- Functional area: Functional areas > Information technology > Applications > System administration

### Manage initial data export using bring your own database (BYOD) in finance and operations apps (99.55.010.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > System administration

### Manage initial data synchronization using Azure Synapse Link for Dataverse in Microsoft Dataverse (99.55.010.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Power Apps
- Functional area: Functional areas > Information technology > Applications > System administration

### Configure cross-company data sharing for initial data synchronization (99.55.010.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Functional areas > Information technology > Applications > System administration

#### Create and review cross-company data sharing policies in Dynamics 365 Finance (99.55.010.400.100)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Menu path: System administration > Setup > Configure cross-company data sharing
- Menu item: &mi=Display:SysDataSharingConfiguration
- Functional area: Functional areas > Information technology > Applications > System administration

Create a policy only with the captured required Name field and review the captured Details values. During discovery, ask which policy name, enabled state, and participating-company values are expected; stop before replication or enablement outcomes that are not captured. During discovery, ask how Company, Enabled, and Name should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Company, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `99.55.010.400.100.100` Create a cross-company data sharing policy — Test type: Create. Use only the captured New, required Name, and Save controls, then stop at the post-Save evidence boundary.
- `99.55.010.400.100.200` View cross-company data sharing policy details — Test type: Read. Review only exact captured controls on the Details tab and stop without invoking any command button.

### Manage initial data synchronization with a third-party system (99.55.010.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Information technology > Applications > System administration

### Manage initial data synchronization using Link to Microsoft Fabric in Microsoft Dataverse (99.55.010.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Power Apps
- Functional area: Functional areas > Information technology > Applications > System administration

Link the Dataverse environment to Microsoft Fabric to make Dynamics 365 and Power Apps data available in Microsoft OneLake without ETL. Reference: https://learn.microsoft.com/power-apps/maker/data-platform/azure-synapse-link-view-in-fabric

## Manage the recurring synchronization of data (99.55.020.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Other; Power Apps; Project Operations
- Functional area: Business process catalog > Administer to operate

### Manage recurring data synchronization using dual write in Microsoft Dataverse (99.55.020.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Power Apps
- Functional area: Functional areas > Information technology > Applications > System administration

### Manage recurring data export using bring your own database (BYOD) in finance and operations apps (99.55.020.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > System administration

### Manage recurring data synchronization using Azure Synapse Link for Dataverse in Microsoft Dataverse (99.55.020.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Power Apps
- Functional area: Functional areas > Information technology > Applications > System administration

### Maintain cross-company data sharing for recurring data synchronization (99.55.020.400)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Functional areas > Information technology > Applications > System administration

### Manage recurring data synchronization with a third-party system (99.55.020.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Information technology > Applications > System administration

### Manage recurring data synchronization using Link to Microsoft Fabric in Microsoft Dataverse (99.55.020.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Power Apps
- Functional area: Functional areas > Information technology > Applications > System administration

Link the Dataverse environment to Microsoft Fabric to make Dynamics 365 and Power Apps data available in Microsoft OneLake without ETL. Reference: https://learn.microsoft.com/power-apps/maker/data-platform/azure-synapse-link-view-in-fabric

## Monitor data synchronization failures (99.55.030.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Other; Power Apps; Project Operations
- Functional area: Business process catalog > Administer to operate

### Monitor dual-write synchronization failures in Microsoft Dataverse (99.55.030.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Power Apps
- Functional area: Functional areas > Information technology > Applications > System administration

### Monitor BYOD data export failures in finance and operations apps (99.55.030.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > System administration

### Monitor Azure Synapse Link synchronization failures in Microsoft Dataverse (99.55.030.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Power Apps
- Functional area: Functional areas > Information technology > Applications > System administration

### Monitor cross-company data sharing synchronization failures (99.55.030.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Functional areas > Information technology > Applications > System administration

### Monitor third-party system synchronization failures (99.55.030.500)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Information technology > Applications > System administration

## Correct data synchronization failures (99.55.040.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Other; Power Apps; Project Operations
- Functional area: Business process catalog > Administer to operate

### Correct dual-write synchronization failures in Microsoft Dataverse (99.55.040.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Power Apps
- Functional area: Functional areas > Information technology > Applications > System administration

### Correct BYOD data export failures in finance and operations apps (99.55.040.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > System administration

### Correct Azure Synapse Link synchronization failures in Microsoft Dataverse (99.55.040.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Power Apps
- Functional area: Functional areas > Information technology > Applications > System administration

### Resolve cross-company data sharing synchronization failures (99.55.040.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Functional areas > Information technology > Applications > System administration

### Correct third-party system synchronization failures (99.55.040.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Information technology > Applications > System administration
