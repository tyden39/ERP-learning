# Dispose of assets (10.60.000.000)

End-to-end process: **Acquire to dispose** (10.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.3 Perform general accounting and reporting
- Functional area: Business process catalog > Acquire to dispose
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/acquire-to-dispose-retire-dispose-assets

In the rapidly evolving business environment of today, for any organization, the process of retiring and disposing of assets holds a pivotal role in the lifecycle management of resources within that organization. The retire and dispose of assets business process involves retiring and disposing of fixed assets that are no longer needed. It also covers when assets must be replaced by assessing the lifecycle stage, usability, and alignment of assets with the organizational goals.

As assets mature, outgrow their usefulness, or no longer fit the evolving demands of the business, or as technology evolves, the strategic choice to retire and dispose of assets is crucial. Making informed decisions about their retirement and disposal ensures that the organization maintains operational efficiency, optimizes resource allocation, and adheres to legal and environmental responsibilities.

When a fixed asset is no longer needed, it can either be scrapped or sold. If the asset still has value, it's likely to be set to be sold. When a fixed asset is sold with profit, the profit is recognized in the year of the sale, and then it's posted to the profit and loss part of the chart of accounts.


## Scrap an asset (10.60.020.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.3.3.4 Process and record fixed-asset adjustments, enhancements, revaluations, and transfers
- Functional area: Business process catalog > Acquire to dispose

### Dispose of a fixed asset using a fixed asset journal scrap in Dynamics 365 Finance (10.60.020.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

When processing fixed asset entries, the fixed asset journal functionality allows for multiple different transaction types depending on the scenario. The user can leverage the 'Disposal - scrap' transaction type to dispose of the fixed asset record and recognize any losses which may have a occurred as a result of scrapping the asset.

#### Dispose of a fixed asset by scrapping it in Dynamics 365 Finance (10.60.020.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Fixed assets journal, post a disposal-scrap line for a fixed asset that is written off with no sale proceeds. Posting the Disposal - scrap transaction removes the asset's net book value and stops depreciation.

Test cases:

- `10.60.020.100.100.100` Post the disposal through the fixed assets journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.60.020.100.100.200` View the posted disposal journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Dispose of a fixed asset using a fixed asset G/L journal in Business Central (10.60.020.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Asset financials

When processing fixed asset entries, the fixed asset journal functionality allows for multiple different transaction types depending on the scenario. The user can leverage the 'Disposal - scrap' transaction type to dispose of the fixed asset record and recognize any losses which may have a occurred as a result of scrapping the asset.

## Sell an asset (10.60.030.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 10.4.3 Perform sale or trade
- Functional area: Business process catalog > Acquire to dispose

Selling an asset in Dynamics 365 finance and operations apps involves disposing of an asset through a sale transaction. The process includes marking the asset as available for sale, stopping depreciation, recording the sale proceeds, posting the necessary accounting entries to remove the asset from the books, and updating the asset’s status. The system supports tracking the sale process, linking to customer records, and generating audit trails for compliance.

### Dispose of a fixed asset using a fixed asset journal sale in Dynamics 365 Finance (10.60.030.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

When processing fixed asset entries, the fixed asset journal functionality allows for multiple different transaction types depending on the scenario. The user can leverage the 'Disposal - sale' transaction type to dispose of the fixed asset record and recognize any gains or losses which may have a occurred as a result of selling the asset.

#### Dispose of a fixed asset by selling it through a fixed asset journal in Dynamics 365 Finance (10.60.030.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Fixed assets journal, post a disposal-sale line for a fixed asset. Posting the Disposal - sale transaction records the sale proceeds, removes the net book value, and posts the resulting gain or loss.

Test cases:

- `10.60.030.100.100.100` Post the disposal through the fixed assets journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.60.030.100.100.200` View the posted disposal journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Dispose of a fixed asset using a fixed asset journal sale in Dynamics 365 Business Central (10.60.030.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Asset financials

Sell an asset using the fixed asset journal

### Dispose of a fixed asset using a free text invoice in Dynamics 365 Finance (10.60.030.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Accounts receivable > Invoices > All free text invoices
- Menu item: $mi=CustFreeInvoiceListPage
- Functional area: Functional areas > Finance > Accounting > Asset financials

When processing fixed asset entries, the fixed asset journal functionality allows for multiple different transaction types depending on the scenario. However, the user can also leverage the free text invoice functionality for selling a fixed asset as this automatically recognizes the receivable for the sale and will post to the applicable gain or loss from sale account as well.

#### Dispose of a fixed asset by selling it through a free text invoice in Dynamics 365 Finance (10.60.030.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Accounts receivable > Invoices > All free text invoices
- Menu item: $mi=CustFreeInvoiceListPage
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Free text invoice page, create a customer free text invoice whose line references the fixed asset and a disposal main account. Posting the invoice bills the buyer and triggers the fixed asset disposal-sale transaction, removing the net book value and posting the gain or loss.

Test cases:

- `10.60.030.200.100.100` Create and post a free text invoice that disposes a fixed asset — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.60.030.200.100.200` View the posted free text invoice — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Dispose of fixed asset using fixed asset journal in Dynamics 365 Business Central (10.60.030.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Asset financials

Scrap an asset using the fixed asset journal

### Sell an asset to another legal entity in Dynamics 365 Finance (10.60.030.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

While asset sales to other legal entities, no periodic tasks exists which allows the user to complete a direct sale. A customer account and vendor account for the selling and purchasing legal entities must be created with the appropriate steps to sell and purchase the fixed asset.

#### Sell a fixed asset to another legal entity in Dynamics 365 Finance (10.60.030.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Fixed assets journal, post a disposal-sale line in the selling legal entity to dispose of the asset, with the intercompany buyer as the offset. The selling entity records the disposal-sale and the receiving entity acquires the asset in its own books.

Test cases:

- `10.60.030.300.100.100` Post the disposal through the fixed assets journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.60.030.300.100.200` View the posted disposal journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Sell rental fleet assets in Dynamics 365 Supply Chain Management (10.60.030.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Rental Management
- Functional area: Functional areas > Finance > Accounting > Asset financials

## Replace an asset (10.60.040.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 9.3.3.4 Process and record fixed-asset adjustments, enhancements, revaluations, and transfers
- Functional area: Business process catalog > Acquire to dispose

Replacing an asset in Dynamics 365 finance and operations apps involves retiring an existing asset and acquiring a new one, often as part of a planned replacement cycle. The process includes identifying the asset for replacement, initiating the disposal (sale, scrap, or retirement), updating asset records, and linking the new asset acquisition to the replacement event. The system supports tracking replacement history, financial impacts, and compliance with capitalization policies.

### Remove an asset from service through trade-in in Dynamics 365 Supply Chain Management (10.60.040.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Finance > Accounting > Asset financials

Standard functionality of Dynamics does not have a periodic task to automatically remove an asset from service and create a new fixed asset to capture any adjustments to FBV or depreciation. The process would be to manually remove the original asset from service via a sale followed by creating a new fixed asset and place the new asset in service with the appropriate NBV and depreciation balance.

## Retire assets (10.60.050.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.3.3.3 Process and record fixed-asset additions and retires
- Functional area: Business process catalog > Acquire to dispose

Retiring an asset in Dynamics 365 finance and operations apps involves removing an asset from active use and the fixed asset register, typically when it is fully depreciated or no longer needed. The process includes initiating a retirement transaction, updating the asset’s status, posting the necessary accounting entries, and archiving the asset record. The system maintains an audit trail and supports compliance with accounting policies.

### Cancel a lease agreement in Dynamics 365 Finance (10.60.050.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Lease terminations > Lease terminations
- Menu item: $mi=AssetLeaseTerminateLeaseListPage
- Functional area: Functional areas > Finance > Accounting > Asset financials

Canceling a lease agreement in Dynamics 365 Finance involves terminating a lease contract before its scheduled end date. The process includes updating the lease record to reflect the cancellation, reversing or adjusting future lease payment schedules, and posting the necessary accounting entries to recognize any penalties, settlements, or adjustments to right-of-use assets and lease liabilities. The system maintains a full audit trail and ensures compliance with lease accounting standards.

#### Cancel a lease agreement for asset retirement in Dynamics 365 Finance (10.60.050.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Lease terminations > Lease terminations
- Menu item: $mi=AssetLeaseTerminateLeaseListPage
- Functional area: Functional areas > Finance > Accounting > Asset financials

Use the lease update selection to cancel a lease agreement, removing the right-of-use asset and lease liability when the leased asset is retired early.

Test cases:

- `10.60.050.100.100.100` Cancel the lease and record the termination — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.60.050.100.100.200` View the posted lease termination — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Surrender a lease agreement for retirement in Dynamics 365 Finance (10.60.050.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Lease terminations > Lease terminations
- Menu item: $mi=AssetLeaseTerminateLeaseListPage
- Functional area: Functional areas > Finance > Accounting > Asset financials

Surrendering a lease agreement for retirement in Dynamics 365 Finance refers to returning the leased asset to the lessor at the end of the lease term, updating the lease record to reflect the surrender, and posting the necessary accounting entries to derecognize the right-of-use asset and lease liability. The system supports documentation of the surrender, calculation of any final settlements, and ensures compliance with accounting standards.

#### Surrender a lease agreement for retirement in Dynamics 365 Finance (10.60.050.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Lease terminations > Lease terminations
- Menu item: $mi=AssetLeaseTerminateLeaseListPage
- Functional area: Functional areas > Finance > Accounting > Asset financials

Use the lease update selection to surrender a lease agreement so the leased asset is retired and the right-of-use asset and lease liability are written off.

Test cases:

- `10.60.050.200.100.100` Surrender the lease and record the termination — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.60.050.200.100.200` View the posted lease termination — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Terminate a lease agreement for retire in Dynamics 365 Finance (10.60.050.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Lease terminations > Lease terminations
- Menu item: $mi=AssetLeaseTerminateLeaseListPage
- Functional area: Functional areas > Finance > Accounting > Asset financials

Terminating a lease agreement for retirement in Dynamics 365 Finance involves ending a lease contract, either at the scheduled end or earlier, and updating the lease record to reflect the termination. The process includes posting accounting entries to derecognize the right-of-use asset and lease liability, recognizing any gains, losses, or penalties, and ensuring all related documentation is maintained.

#### Terminate a lease agreement for retirement in Dynamics 365 Finance (10.60.050.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Lease terminations > Lease terminations
- Menu item: $mi=AssetLeaseTerminateLeaseListPage
- Functional area: Functional areas > Finance > Accounting > Asset financials

Use the lease update selection to terminate a lease agreement for a retired asset, ending the lease and removing the right-of-use asset and lease liability.

Test cases:

- `10.60.050.300.100.100` Terminate the lease and record the termination — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.60.050.300.100.200` View the posted lease termination — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Retire a fixed asset in Dynamics 365 Finance (10.60.050.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

Retiring a fixed asset in Dynamics 365 Finance involves removing an asset from active use and updating its status to retired. The process includes posting a retirement transaction, which may involve disposal, scrapping, or loss, and generating the necessary accounting entries to remove the asset’s book value from the general ledger. The system maintains a full audit trail and supports compliance with accounting standards.

#### Retire a fixed asset in Dynamics 365 Finance (10.60.050.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Fixed assets journal, post a disposal-scrap line to retire a fixed asset that is taken out of service without sale proceeds. Posting the Disposal - scrap transaction removes the net book value and stops depreciation.

Test cases:

- `10.60.050.400.100.100` Post the disposal through the fixed assets journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.60.050.400.100.200` View the posted disposal journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Retire an asset in Dynamics 365 Supply Chain Management (10.60.050.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Finance > Accounting > Asset financials

Retiring an asset in Dynamics 365 Supply Chain Management involves updating the asset’s status to retired, removing it from active operations, and posting the necessary accounting entries to reflect its removal from inventory and the general ledger. The process may include scrapping, loss, or obsolescence, and the system maintains a full audit trail.

### Retire an asset in Dynamics 365 Field Service (10.60.050.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Finance > Accounting > Asset financials

### Retire equipment from the rental fleet in Dynamics 365 Supply Chain Management (10.60.050.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Rental Management
- Functional area: Functional areas > Finance > Accounting > Asset financials

## Decommission assets (10.60.060.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.3.3.3 Process and record fixed-asset additions and retires
- Functional area: Business process catalog > Acquire to dispose

Decommissioning an asset in Dynamics 365 finance and operations apps involves formally removing an asset from service, often as a precursor to scrapping, selling, or retiring it. The process includes updating the asset’s operational status, initiating the appropriate disposal transaction, and ensuring all financial and compliance requirements are met. The system tracks decommissioned assets and supports audit and compliance needs.

### Surrender a lease agreement for decommissioning in Dynamics 365 Finance (10.60.060.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Lease terminations > Lease terminations
- Menu item: $mi=AssetLeaseTerminateLeaseListPage
- Functional area: Functional areas > Finance > Accounting > Asset financials

Surrendering a lease agreement for decommissioning in Dynamics 365 Finance involves formally returning the leased asset to the lessor, updating the lease record to reflect the decommissioning event, and posting the necessary accounting entries to derecognize the right-of-use asset and lease liability. The process ensures all obligations are settled, any final settlements or penalties are recorded, and the asset is removed from active operations and financial reporting.

#### Surrender a lease agreement for decommissioning in Dynamics 365 Finance (10.60.060.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Lease terminations > Lease terminations
- Menu item: $mi=AssetLeaseTerminateLeaseListPage
- Functional area: Functional areas > Finance > Accounting > Asset financials

Use the lease update selection to surrender a lease agreement when a leased asset is decommissioned, ending the lease and removing the right-of-use asset and lease liability.

Test cases:

- `10.60.060.100.100.100` Surrender the lease and record the termination — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.60.060.100.100.200` View the posted lease termination — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Terminate a lease agreement for decommissioning in Dynamics 365 Finance (10.60.060.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Lease terminations > Lease terminations
- Menu item: $mi=AssetLeaseTerminateLeaseListPage
- Functional area: Functional areas > Finance > Accounting > Asset financials

Terminating a lease agreement for decommissioning in Dynamics 365 Finance involves ending the lease contract, updating the lease record to reflect the decommissioning, and posting accounting entries to derecognize the right-of-use asset and lease liability. The process may include calculating and recording any penalties, settlements, or adjustments, and ensures the asset is removed from both operational and financial systems.

#### Terminate a lease agreement for decommissioning in Dynamics 365 Finance (10.60.060.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Lease terminations > Lease terminations
- Menu item: $mi=AssetLeaseTerminateLeaseListPage
- Functional area: Functional areas > Finance > Accounting > Asset financials

Use the lease update selection to terminate a lease agreement when a leased asset is decommissioned, ending the lease and removing the right-of-use asset and lease liability.

Test cases:

- `10.60.060.200.100.100` Terminate the lease and record the termination — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.60.060.200.100.200` View the posted lease termination — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Decommission a fixed asset in Dynamics 365 Finance (10.60.060.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Fixed assets > Fixed assets
- Menu item: $mi=AssetTable
- Functional area: Functional areas > Finance > Accounting > Asset financials

Decommissioning a fixed asset in Dynamics 365 Finance involves updating the asset’s status to indicate it is no longer in active use but not yet disposed of. The process may include removing the asset from operational service, suspending depreciation, and maintaining the asset on the books until a final disposal or retirement action is taken. The system supports tracking decommissioned assets and ensures compliance with accounting and operational controls.

#### Decommission a fixed asset by suspending its depreciation book in Dynamics 365 Finance (10.60.060.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Fixed assets > Fixed assets
- Menu item: $mi=AssetTable
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Fixed assets page, open the asset's Books and set the book status to Suspended to decommission the asset. Suspending the book stops depreciation while the asset is taken out of service but not yet disposed.

Test cases:

- `10.60.060.300.100.100` Suspend the depreciation book to decommission the asset — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.60.060.300.100.200` View the decommissioned asset book — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Decommission an asset in Dynamics 365 Supply Chain Management (10.60.060.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Finance > Accounting > Asset financials

Decommissioning an asset in Dynamics 365 Supply Chain Management involves updating the asset’s operational status to indicate it is no longer in use, removing it from active inventory or production, and suspending related transactions. The asset remains in the system for tracking and audit purposes until a final disposal or retirement action is performed.

### Decommission an asset in Dynamics 365 Field Service (10.60.060.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Finance > Accounting > Asset financials
