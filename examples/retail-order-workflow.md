# Example: fictional retail order workflow

## Scope

A small retailer receives customer orders, records multiple products per order, receives payments and fulfills shipments.

## Example rules

- One order is placed by exactly one customer.
- One order may contain many order lines.
- Each order line refers to exactly one product and stores quantity and agreed unit price at order time.
- A product can appear on many order lines.
- One order may have multiple payments if the payment policy permits installments.
- One shipment belongs to one order; split shipments are a separate rule and must be explicitly modeled if allowed.

## Data-modeling implications

Customer 1:N Order; Order 1:N OrderLine; Product 1:N OrderLine; Order 1:N Payment. The OrderLine is an associative/transaction-detail entity that resolves Order M:N Product and carries relationship attributes such as quantity and agreed unit price.

## Design implications

The order form should present one customer context and a repeatable line-item grid. It should compute line totals and order totals from authoritative quantity and price data, display discounts/taxes according to confirmed policy, and prevent committing invalid or empty lines. The order report should state period/status/filters and distinguish order value from collected payment.

## Tests

Test one order with one line, one order with many lines, duplicate product lines if policy permits/forbids them, nonexistent customer, inactive product, zero/negative quantity, price change after order creation, partial payment, cancellation and shipment failure.
