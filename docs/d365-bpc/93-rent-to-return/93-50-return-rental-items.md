# Return rental items (93.50.000.000)

End-to-end process: **Rent to return** (93.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Functional area: Business process catalog > Rent to return

Initiate, receive, inspect, restore, and release returned rental equipment for its next use.


## Initiate rental returns (93.50.010.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Functional area: Business process catalog > Rent to return

Receive call-off or return requests, stop or adjust rental obligations, and coordinate the return commitment.

### Initiate rental equipment returns in Dynamics 365 Supply Chain Management (93.50.010.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Service operations > Service planning

Record the return or call-off request, effective date, equipment, pickup or drop-off method, and contract impact.

## Collect rental item (93.50.020.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Functional area: Business process catalog > Rent to return

Plan and perform pickup or customer drop-off, including tracking and custody transfer.

### Receive returned rental equipment in Dynamics 365 Supply Chain Management (93.50.020.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Receive rental equipment from customer pickup or drop-off and record the return custody transfer.

### Schedule collection of rental equipment in Dynamics 365 Supply Chain Management (93.50.020.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Rental Management
- Functional area: Functional areas > Operations > Service operations > Service planning

### Dispatch collection loads for rental equipment returns in NAXT365 (93.50.020.701)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Rental Management
- ISV solution: NAXT365 (XAPT)
- Functional area: Functional areas > Operations > Logistics > Transportation management
- References: https://marketplace.microsoft.com/en-us/product/xapt.16ef281f-c220-4739-b8e9-7f45644b419c?tab=overview
- Partner references: https://xapt.com/our-solutions/naxt-features/rental/

### Collect rental equipment using NAXT Equipment Operations Mobile App in NAXT365 (93.50.020.702)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Rental Management
- ISV solution: NAXT365 (XAPT)
- Functional area: Functional areas > Operations > Logistics > Transportation management
- References: https://marketplace.microsoft.com/en-us/product/xapt.16ef281f-c220-4739-b8e9-7f45644b419c?tab=overview
- Partner references: https://xapt.com/our-solutions/naxt-features/rental/

### Receive rental drop-offs using NAXT Equipment Operations Mobile App in NAXT365 (93.50.020.703)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Rental Management
- ISV solution: NAXT365 (XAPT)
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://marketplace.microsoft.com/en-us/product/xapt.16ef281f-c220-4739-b8e9-7f45644b419c?tab=overview
- Partner references: https://xapt.com/our-solutions/naxt-features/rental/

## Inspect returned rental item (93.50.030.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Functional area: Business process catalog > Rent to return

Document condition, usage, damage, missing items, and required follow-up when rental equipment is returned.

### Inspect returned rental equipment in Dynamics 365 Supply Chain Management (93.50.030.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Record returned equipment condition, usage, damage, missing items, and required service or billing follow-up.

### Inspect rental returns using NAXT Equipment Operations Mobile App in NAXT365 (93.50.030.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Rental Management
- ISV solution: NAXT365 (XAPT)
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://marketplace.microsoft.com/en-us/product/xapt.16ef281f-c220-4739-b8e9-7f45644b419c?tab=overview
- Partner references: https://xapt.com/our-solutions/naxt-features/rental/

### Document damage to returned rental equipment in Dynamics 365 Supply Chain Management (93.50.030.701)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Rental Management
- Functional area: Functional areas > Operations > Logistics > Inventory quality

### Document rental return damage using NAXT Equipment Operations Mobile App in NAXT365 (93.50.030.702)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Rental Management
- ISV solution: NAXT365 (XAPT)
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://marketplace.microsoft.com/en-us/product/xapt.16ef281f-c220-4739-b8e9-7f45644b419c?tab=overview
- Partner references: https://xapt.com/our-solutions/naxt-features/rental/

## Restore rental item readiness (93.50.040.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Functional area: Business process catalog > Rent to return

Prioritize, service, clean, inspect, and release returned equipment to an available and safe condition.

### Restore returned rental equipment to readiness in Dynamics 365 Supply Chain Management (93.50.040.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Service operations > Service assets

Coordinate cleaning, servicing, inspection, and release of returned equipment to an available and safe condition.

## Close rental agreements (93.50.050.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Functional area: Business process catalog > Rent to return

Confirm return, calculate final rental obligations, resolve adjustments, and complete operational agreement closure before financial settlement.

### Close rental contracts in Dynamics 365 Supply Chain Management (93.50.050.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

Confirm returns, final usage, adjustments, unresolved exceptions, and operational completion of rental contracts.
