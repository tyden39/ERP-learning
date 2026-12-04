# Deliver services (95.35.000.000)

End-to-end process: **Service to deliver** (95.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Business process catalog > Service to deliver


## Gather work order details (95.35.025.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Business process catalog > Service to deliver

### Gather work order details manually in Dynamics 365 Field Service (95.35.025.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Service operations > Service delivery

### Gather work order details in the mobile app with Dynamics 365 Field Service (95.35.025.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Service operations > Service delivery

### Gather work order details manually in Dynamics 365 Supply Chain Management (95.35.025.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Common > Work orders > All work orders
- Menu item: EntAssetWorkOrderTableAll
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/work-orders/introduction-to-work-orders; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/work-orders/material-availability-check-work-orders

#### Manage work orders (Gather work order details manually in Dynamics 365 Supply Chain Management) (95.35.025.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Common > Work orders > All work orders
- Menu item: EntAssetWorkOrderTableAll
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/work-orders/introduction-to-work-orders; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/work-orders/material-availability-check-work-orders

On the All work orders page, perform the work that backs "Gather work order details manually in Dynamics 365 Supply Chain Management".

Test cases:

- `95.35.025.300.100.100` Create a All work orders record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `95.35.025.300.100.200` View a All work orders record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `95.35.025.300.100.400` Delete a All work orders record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

## Track fronline worker location (95.35.050.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Field Service
- Functional area: Business process catalog > Service to deliver

### Track frontline worker location with Dynamics 365 Field Service (95.35.050.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Service operations > Service delivery

## Perform service tasks (95.35.100.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Business process catalog > Service to deliver
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/service-to-cash-perform-service-work

### Perform service work with Dynamics 365 Field Service (95.35.100.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Service operations > Service delivery

### Perform service work with Dynamics 365 Business Central (95.35.100.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Service operations > Service delivery

### Perform service work with the mobile device in Dynamics 365 Field Service (95.35.100.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Service operations > Service delivery

### Integrate service with Dynamics 365 Field Service (95.35.100.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Service operations > Service delivery

### Integrate service with Dynamics 365 Business Central (95.35.100.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Service operations > Service delivery

### Perform service work with Dynamics 365 Supply Chain Management (95.35.100.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Service management > Setup > Service tasks
- Menu item: SMAServiceTask
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-tasks

#### Perform and configure service tasks (Perform service work with Dynamics 365 Supply Chain Management) (95.35.100.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Service management > Setup > Service tasks
- Menu item: SMAServiceTask
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-tasks

On the Service tasks page, perform the work that backs "Perform service work with Dynamics 365 Supply Chain Management".

Test cases:

- `95.35.100.400.100.100` Create a Service tasks record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `95.35.100.400.100.200` View a Service tasks record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `95.35.100.400.100.300` Update a Service tasks record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `95.35.100.400.100.400` Delete a Service tasks record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Integrate service work with Dynamics 365 Supply Chain Management (95.35.100.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Service operations > Service delivery

### Inspect and assess rental equipment condition in Dynamics 365 Supply Chain Management (95.35.100.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Service operations > Service delivery

Perform rental equipment inspections and condition assessments before, during, or after an active rental.

### Service equipment during active rentals in Dynamics 365 Supply Chain Management (95.35.100.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Service operations > Service delivery

Perform maintenance or repair work for equipment at the customer or job site during an active rental.

## Collaborate on service work (95.35.200.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Business process catalog > Service to deliver

### Collaborate on service work by using Dynamics 365 Guides (95.35.200.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Operations > Service operations > Service delivery

### Collaborate on service work by using Dynamics 365 Remote Assist (95.35.200.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Operations > Service operations > Service delivery

### Collaborate on service work by using Microsoft Teams (95.35.200.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Operations > Service operations > Service delivery

### Collaborate on service work through an integration to a third-party with Dynamics 365 Field Service (95.35.200.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Service operations > Service delivery

## Manage service truck inventory (95.35.300.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Business process catalog > Service to deliver

### Consume service inventory in Dynamics 365 Field Service (95.35.300.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Service operations > Service delivery

### Consume service inventory in Dynamics 365 Business Central (95.35.300.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Service operations > Service delivery

### Consume service inventory in the mobile device with Dynamics 365 Field Service (95.35.300.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Service operations > Service delivery

### Consume service inventory in Dynamics 365 Supply Chain Management (95.35.300.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Service management > Common > Service orders
- Menu item: SMAServiceOrderTableListPage
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/perform-invoice-updates-for-returns; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/receiving-returned-items; https://learn.microsoft.com/dynamics365/supply-chain/service-management/add-address-service-order; https://learn.microsoft.com/dynamics365/supply-chain/service-management/auto-create-service-orders; https://learn.microsoft.com/dynamics365/supply-chain/service-management/cancel-service-orders; https://learn.microsoft.com/dynamics365/supply-chain/service-management/change-service-order-stage; https://learn.microsoft.com/dynamics365/supply-chain/service-management/combine-service-orders; https://learn.microsoft.com/dynamics365/supply-chain/service-management/copy-service-template-lines; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-item-requirements-service-orders; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-object-relations; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-orders-automatically; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-orders-manually; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-task-relations; https://learn.microsoft.com/dynamics365/supply-chain/service-management/delete-service-orders; https://learn.microsoft.com/dynamics365/supply-chain/service-management/fulfill-service-agreements-overview; https://learn.microsoft.com/dynamics365/supply-chain/service-management/move-service-order-lines; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-management-home-page; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-order-stages; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-orders; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-status-and-progress-field-interaction; https://learn.microsoft.com/dynamics365/supply-chain/service-management/set-up-service-order-stages; https://learn.microsoft.com/dynamics365/supply-chain/service-management/start-and-stop-time-recording-on-a-service-order; https://learn.microsoft.com/dynamics365/supply-chain/service-management/use-stage-reason-codes; https://learn.microsoft.com/dynamics365/supply-chain/service-management/view-compliance-with-service-level-agreements; https://learn.microsoft.com/dynamics365/supply-chain/service-management/view-stage-reason-codes; https://learn.microsoft.com/dynamics365/supply-chain/service-management/view-the-start-time-and-duration-of-a-service-order; https://learn.microsoft.com/dynamics365/supply-chain/service-management/working-with-customer-service

#### Manage service parts and consumption (Consume service inventory in Dynamics 365 Supply Chain Management) (95.35.300.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Service management > Common > Service orders
- Menu item: SMAServiceOrderTableListPage
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/perform-invoice-updates-for-returns; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/receiving-returned-items; https://learn.microsoft.com/dynamics365/supply-chain/service-management/add-address-service-order; https://learn.microsoft.com/dynamics365/supply-chain/service-management/auto-create-service-orders; https://learn.microsoft.com/dynamics365/supply-chain/service-management/cancel-service-orders; https://learn.microsoft.com/dynamics365/supply-chain/service-management/change-service-order-stage; https://learn.microsoft.com/dynamics365/supply-chain/service-management/combine-service-orders; https://learn.microsoft.com/dynamics365/supply-chain/service-management/copy-service-template-lines; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-item-requirements-service-orders; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-object-relations; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-orders-automatically; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-orders-manually; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-task-relations; https://learn.microsoft.com/dynamics365/supply-chain/service-management/delete-service-orders; https://learn.microsoft.com/dynamics365/supply-chain/service-management/fulfill-service-agreements-overview; https://learn.microsoft.com/dynamics365/supply-chain/service-management/move-service-order-lines; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-management-home-page; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-order-stages; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-orders; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-status-and-progress-field-interaction; https://learn.microsoft.com/dynamics365/supply-chain/service-management/set-up-service-order-stages; https://learn.microsoft.com/dynamics365/supply-chain/service-management/start-and-stop-time-recording-on-a-service-order; https://learn.microsoft.com/dynamics365/supply-chain/service-management/use-stage-reason-codes; https://learn.microsoft.com/dynamics365/supply-chain/service-management/view-compliance-with-service-level-agreements; https://learn.microsoft.com/dynamics365/supply-chain/service-management/view-stage-reason-codes; https://learn.microsoft.com/dynamics365/supply-chain/service-management/view-the-start-time-and-duration-of-a-service-order; https://learn.microsoft.com/dynamics365/supply-chain/service-management/working-with-customer-service

On the Service orders page, perform the work that backs "Consume service inventory in Dynamics 365 Supply Chain Management".

Test cases:

- `95.35.300.300.100.100` Create a Service orders record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `95.35.300.300.100.200` View a Service orders record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `95.35.300.300.100.300` Update a Service orders record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `95.35.300.300.100.400` Delete a Service orders record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Consume service inventory with the warehouse mobile device in Dynamics 365 Supply Chain Management (95.35.300.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Service management > Common > Service orders
- Menu item: SMAServiceOrderTableListPage
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/perform-invoice-updates-for-returns; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/receiving-returned-items; https://learn.microsoft.com/dynamics365/supply-chain/service-management/add-address-service-order; https://learn.microsoft.com/dynamics365/supply-chain/service-management/auto-create-service-orders; https://learn.microsoft.com/dynamics365/supply-chain/service-management/cancel-service-orders; https://learn.microsoft.com/dynamics365/supply-chain/service-management/change-service-order-stage; https://learn.microsoft.com/dynamics365/supply-chain/service-management/combine-service-orders; https://learn.microsoft.com/dynamics365/supply-chain/service-management/copy-service-template-lines; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-item-requirements-service-orders; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-object-relations; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-orders-automatically; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-orders-manually; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-task-relations; https://learn.microsoft.com/dynamics365/supply-chain/service-management/delete-service-orders; https://learn.microsoft.com/dynamics365/supply-chain/service-management/fulfill-service-agreements-overview; https://learn.microsoft.com/dynamics365/supply-chain/service-management/move-service-order-lines; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-management-home-page; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-order-stages; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-orders; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-status-and-progress-field-interaction; https://learn.microsoft.com/dynamics365/supply-chain/service-management/set-up-service-order-stages; https://learn.microsoft.com/dynamics365/supply-chain/service-management/start-and-stop-time-recording-on-a-service-order; https://learn.microsoft.com/dynamics365/supply-chain/service-management/use-stage-reason-codes; https://learn.microsoft.com/dynamics365/supply-chain/service-management/view-compliance-with-service-level-agreements; https://learn.microsoft.com/dynamics365/supply-chain/service-management/view-stage-reason-codes; https://learn.microsoft.com/dynamics365/supply-chain/service-management/view-the-start-time-and-duration-of-a-service-order; https://learn.microsoft.com/dynamics365/supply-chain/service-management/working-with-customer-service

#### Manage service parts and consumption (Consume service inventory with the warehouse mobile device in Dynamics 365 Supply Chain Management) (95.35.300.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Service management > Common > Service orders
- Menu item: SMAServiceOrderTableListPage
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/perform-invoice-updates-for-returns; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/receiving-returned-items; https://learn.microsoft.com/dynamics365/supply-chain/service-management/add-address-service-order; https://learn.microsoft.com/dynamics365/supply-chain/service-management/auto-create-service-orders; https://learn.microsoft.com/dynamics365/supply-chain/service-management/cancel-service-orders; https://learn.microsoft.com/dynamics365/supply-chain/service-management/change-service-order-stage; https://learn.microsoft.com/dynamics365/supply-chain/service-management/combine-service-orders; https://learn.microsoft.com/dynamics365/supply-chain/service-management/copy-service-template-lines; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-item-requirements-service-orders; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-object-relations; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-orders-automatically; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-orders-manually; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-task-relations; https://learn.microsoft.com/dynamics365/supply-chain/service-management/delete-service-orders; https://learn.microsoft.com/dynamics365/supply-chain/service-management/fulfill-service-agreements-overview; https://learn.microsoft.com/dynamics365/supply-chain/service-management/move-service-order-lines; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-management-home-page; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-order-stages; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-orders; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-status-and-progress-field-interaction; https://learn.microsoft.com/dynamics365/supply-chain/service-management/set-up-service-order-stages; https://learn.microsoft.com/dynamics365/supply-chain/service-management/start-and-stop-time-recording-on-a-service-order; https://learn.microsoft.com/dynamics365/supply-chain/service-management/use-stage-reason-codes; https://learn.microsoft.com/dynamics365/supply-chain/service-management/view-compliance-with-service-level-agreements; https://learn.microsoft.com/dynamics365/supply-chain/service-management/view-stage-reason-codes; https://learn.microsoft.com/dynamics365/supply-chain/service-management/view-the-start-time-and-duration-of-a-service-order; https://learn.microsoft.com/dynamics365/supply-chain/service-management/working-with-customer-service

On the Service orders page, perform the work that backs "Consume service inventory with the warehouse mobile device in Dynamics 365 Supply Chain Management".

Test cases:

- `95.35.300.400.100.100` Create a Service orders record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `95.35.300.400.100.200` View a Service orders record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `95.35.300.400.100.300` Update a Service orders record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `95.35.300.400.100.400` Delete a Service orders record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Integrate service inventory consumption with Dynamics 365 Field Service (95.35.300.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Service operations > Service delivery

### Integrate service inventory consumption with Dynamics 365 Supply Chain Management (95.35.300.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Service management > Common > Service orders
- Menu item: SMAServiceOrderTableListPage
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/perform-invoice-updates-for-returns; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/receiving-returned-items; https://learn.microsoft.com/dynamics365/supply-chain/service-management/add-address-service-order; https://learn.microsoft.com/dynamics365/supply-chain/service-management/auto-create-service-orders; https://learn.microsoft.com/dynamics365/supply-chain/service-management/cancel-service-orders; https://learn.microsoft.com/dynamics365/supply-chain/service-management/change-service-order-stage; https://learn.microsoft.com/dynamics365/supply-chain/service-management/combine-service-orders; https://learn.microsoft.com/dynamics365/supply-chain/service-management/copy-service-template-lines; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-item-requirements-service-orders; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-object-relations; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-orders-automatically; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-orders-manually; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-task-relations; https://learn.microsoft.com/dynamics365/supply-chain/service-management/delete-service-orders; https://learn.microsoft.com/dynamics365/supply-chain/service-management/fulfill-service-agreements-overview; https://learn.microsoft.com/dynamics365/supply-chain/service-management/move-service-order-lines; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-management-home-page; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-order-stages; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-orders; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-status-and-progress-field-interaction; https://learn.microsoft.com/dynamics365/supply-chain/service-management/set-up-service-order-stages; https://learn.microsoft.com/dynamics365/supply-chain/service-management/start-and-stop-time-recording-on-a-service-order; https://learn.microsoft.com/dynamics365/supply-chain/service-management/use-stage-reason-codes; https://learn.microsoft.com/dynamics365/supply-chain/service-management/view-compliance-with-service-level-agreements; https://learn.microsoft.com/dynamics365/supply-chain/service-management/view-stage-reason-codes; https://learn.microsoft.com/dynamics365/supply-chain/service-management/view-the-start-time-and-duration-of-a-service-order; https://learn.microsoft.com/dynamics365/supply-chain/service-management/working-with-customer-service

#### Manage service parts and consumption (Integrate service inventory consumption with Dynamics 365 Supply Chain Management) (95.35.300.600.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Service management > Common > Service orders
- Menu item: SMAServiceOrderTableListPage
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/perform-invoice-updates-for-returns; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/receiving-returned-items; https://learn.microsoft.com/dynamics365/supply-chain/service-management/add-address-service-order; https://learn.microsoft.com/dynamics365/supply-chain/service-management/auto-create-service-orders; https://learn.microsoft.com/dynamics365/supply-chain/service-management/cancel-service-orders; https://learn.microsoft.com/dynamics365/supply-chain/service-management/change-service-order-stage; https://learn.microsoft.com/dynamics365/supply-chain/service-management/combine-service-orders; https://learn.microsoft.com/dynamics365/supply-chain/service-management/copy-service-template-lines; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-item-requirements-service-orders; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-object-relations; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-orders-automatically; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-orders-manually; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-task-relations; https://learn.microsoft.com/dynamics365/supply-chain/service-management/delete-service-orders; https://learn.microsoft.com/dynamics365/supply-chain/service-management/fulfill-service-agreements-overview; https://learn.microsoft.com/dynamics365/supply-chain/service-management/move-service-order-lines; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-management-home-page; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-order-stages; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-orders; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-status-and-progress-field-interaction; https://learn.microsoft.com/dynamics365/supply-chain/service-management/set-up-service-order-stages; https://learn.microsoft.com/dynamics365/supply-chain/service-management/start-and-stop-time-recording-on-a-service-order; https://learn.microsoft.com/dynamics365/supply-chain/service-management/use-stage-reason-codes; https://learn.microsoft.com/dynamics365/supply-chain/service-management/view-compliance-with-service-level-agreements; https://learn.microsoft.com/dynamics365/supply-chain/service-management/view-stage-reason-codes; https://learn.microsoft.com/dynamics365/supply-chain/service-management/view-the-start-time-and-duration-of-a-service-order; https://learn.microsoft.com/dynamics365/supply-chain/service-management/working-with-customer-service

On the Service orders page, perform the work that backs "Integrate service inventory consumption with Dynamics 365 Supply Chain Management".

Test cases:

- `95.35.300.600.100.100` Create a Service orders record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `95.35.300.600.100.200` View a Service orders record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `95.35.300.600.100.300` Update a Service orders record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `95.35.300.600.100.400` Delete a Service orders record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Integrate service inventory consumption with Dynamics 365 Business Central (95.35.300.601)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Service operations > Service delivery

## Update asset register (95.35.400.000)

- Work item type: Process
- Type: Master data
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Business process catalog > Service to deliver

### Update asset details in Dynamics 365 Field Service (95.35.400.100)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Service operations > Service delivery

### Update asset details in Dynamics 365 Supply Chain Management (95.35.400.200)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Common > Assets > All assets
- Menu item: EntAssetObjectTableActive
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/objects/introduction-to-objects

#### Manage service and customer assets (Update asset details in Dynamics 365 Supply Chain Management) (95.35.400.200.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Common > Assets > All assets
- Menu item: EntAssetObjectTableActive
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/objects/introduction-to-objects

On the Active assets page, perform the work that backs "Update asset details in Dynamics 365 Supply Chain Management".

Test cases:

- `95.35.400.200.100.100` Create a Active assets record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `95.35.400.200.100.200` View a Active assets record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `95.35.400.200.100.400` Delete a Active assets record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Update asset details in Dynamics 365 Finance (95.35.400.300)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Finance
- Menu path: Asset management > Common > Assets > All assets
- Menu item: EntAssetObjectTableActive
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/objects/introduction-to-objects

#### Manage service and customer assets (Update asset details in Dynamics 365 Finance) (95.35.400.300.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Finance
- Menu path: Asset management > Common > Assets > All assets
- Menu item: EntAssetObjectTableActive
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/objects/introduction-to-objects

On the Active assets page, perform the work that backs "Update asset details in Dynamics 365 Finance".

Test cases:

- `95.35.400.300.100.100` Create a Active assets record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `95.35.400.300.100.200` View a Active assets record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `95.35.400.300.100.400` Delete a Active assets record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Update asset details in Dynamics 365 Business Central (95.35.400.301)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Service operations > Service delivery

### Integrate asset details with Dynamics 365 Field Service (95.35.400.400)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Service operations > Service delivery

### Integrate asset details with Dynamics 365 Supply Chain Management (95.35.400.500)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Service operations > Service delivery

### Integrate asset details with Dynamics 365 Finance (95.35.400.600)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Operations > Service operations > Service delivery

### Integrate asset details with Dynamics 365 Business Central (95.35.400.601)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Service operations > Service delivery

## Collect customer feedback (95.35.600.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Business process catalog > Service to deliver

### Capture customer feedback using cases in Dynamics 365 Field Service (95.35.600.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Service operations > Service delivery

### Capture customer feedback using cases in Dynamics 365 Customer Service (95.35.600.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Customer Service
- Functional area: Functional areas > Operations > Service operations > Service delivery

### Capture customer feedback using cases in Dynamics 365 Supply Chain Management (95.35.600.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

#### Capture customer feedback via cases (Capture customer feedback using cases in Dynamics 365 Supply Chain Management) (95.35.600.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Common > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

On the Cases page, perform the work that backs "Capture customer feedback using cases in Dynamics 365 Supply Chain Management".

Test cases:

- `95.35.600.300.100.200` View a Cases record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Capture customer feedback using cases in Dynamics 365 Business Central (95.35.600.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Service operations > Service delivery

### Capture customer feedback using Dynamics 365 Customer Voice (95.35.600.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Operations > Service operations > Service delivery

### Capture customer feedback using Microsoft Forms (95.35.600.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Operations > Service operations > Service delivery

## Record service timesheet (95.35.800.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Business process catalog > Service to deliver

### Record service timesheet in Dynamics 365 Field Service (95.35.800.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Service operations > Service delivery

### Record service timesheet in Dynamics 365 Business Central (95.35.800.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Service operations > Service delivery

### Record service timesheet in the mobile device with Dynamics 365 Field Service (95.35.800.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Service operations > Service delivery

### Record service timesheet in Dynamics 365 Supply Chain Management (95.35.800.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Project management and accounting > Timesheets > All timesheets
- Menu item: TSTimesheetEntryGridViewAllTimesheets
- Functional area: Functional areas > Operations > Service operations > Service delivery

#### Record service timesheets (Record service timesheet in Dynamics 365 Supply Chain Management) (95.35.800.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Project management and accounting > Timesheets > All timesheets
- Menu item: TSTimesheetEntryGridViewAllTimesheets
- Functional area: Functional areas > Operations > Service operations > Service delivery

On the All timesheets page, perform the work that backs "Record service timesheet in Dynamics 365 Supply Chain Management".

Test cases:

- `95.35.800.300.100.200` View a All timesheets record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Record service timesheet in Dynamics 365 Human Resources (95.35.800.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Project management and accounting > Timesheets > All timesheets
- Menu item: TSTimesheetEntryGridViewAllTimesheets
- Functional area: Functional areas > Operations > Service operations > Service delivery

#### Record service timesheets (Record service timesheet in Dynamics 365 Human Resources) (95.35.800.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Project management and accounting > Timesheets > All timesheets
- Menu item: TSTimesheetEntryGridViewAllTimesheets
- Functional area: Functional areas > Operations > Service operations > Service delivery

On the All timesheets page, perform the work that backs "Record service timesheet in Dynamics 365 Human Resources".

Test cases:

- `95.35.800.400.100.200` View a All timesheets record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Integrate service timesheet with Dynamics 365 Field Service (95.35.800.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Service operations > Service delivery

### Integrate service timesheet with Dynamics 365 Supply Chain Management (95.35.800.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Project management and accounting > Timesheets > All timesheets
- Menu item: TSTimesheetEntryGridViewAllTimesheets
- Functional area: Functional areas > Operations > Service operations > Service delivery

#### Record service timesheets (Integrate service timesheet with Dynamics 365 Supply Chain Management) (95.35.800.600.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Project management and accounting > Timesheets > All timesheets
- Menu item: TSTimesheetEntryGridViewAllTimesheets
- Functional area: Functional areas > Operations > Service operations > Service delivery

On the All timesheets page, perform the work that backs "Integrate service timesheet with Dynamics 365 Supply Chain Management".

Test cases:

- `95.35.800.600.100.200` View a All timesheets record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

## Update work order details (95.35.900.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Business process catalog > Service to deliver

### Update work order details manually in Dynamics 365 Field Service (95.35.900.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Service operations > Service delivery

### Update work order details in the mobile app with Dynamics 365 Field Service (95.35.900.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Service operations > Service delivery

### Update work order details manually in Dynamics 365 Supply Chain Management (95.35.900.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Common > Work orders > All work orders
- Menu item: EntAssetWorkOrderTableAll
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/work-orders/introduction-to-work-orders; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/work-orders/material-availability-check-work-orders

#### Manage work orders (Update work order details manually in Dynamics 365 Supply Chain Management) (95.35.900.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Common > Work orders > All work orders
- Menu item: EntAssetWorkOrderTableAll
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/work-orders/introduction-to-work-orders; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/work-orders/material-availability-check-work-orders

On the All work orders page, perform the work that backs "Update work order details manually in Dynamics 365 Supply Chain Management".

Test cases:

- `95.35.900.300.100.100` Create a All work orders record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `95.35.900.300.100.200` View a All work orders record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `95.35.900.300.100.400` Delete a All work orders record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Update work orders using Copilot in Dynamics 365 Field Service (95.35.900.400)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Field Service
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/field-service/work-order-update
https://learn.microsoft.com/dynamics365/field-service/copilot-overview

Technicians use Copilot in the Dynamics 365 Field Service mobile app to describe completed work by text or speech, and Copilot suggests updates to booking status, times, service tasks, and product and service lines. Technicians confirm the updates before they're saved, and can also generate work order summaries.

## Finalize work orders (95.35.950.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Business process catalog > Service to deliver

### Finalize work orders in Dynamics 365 Field Service (95.35.950.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Service operations > Service delivery

### Finalize in Dynamics 365 Supply Chain Management (95.35.950.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Common > Work orders > All work orders
- Menu item: EntAssetWorkOrderTableAll
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/work-orders/introduction-to-work-orders; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/work-orders/material-availability-check-work-orders

#### Manage work orders (Finalize in Dynamics 365 Supply Chain Management) (95.35.950.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Common > Work orders > All work orders
- Menu item: EntAssetWorkOrderTableAll
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/work-orders/introduction-to-work-orders; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/work-orders/material-availability-check-work-orders

On the All work orders page, perform the work that backs "Finalize in Dynamics 365 Supply Chain Management".

Test cases:

- `95.35.950.200.100.100` Create a All work orders record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `95.35.950.200.100.200` View a All work orders record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `95.35.950.200.100.400` Delete a All work orders record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
