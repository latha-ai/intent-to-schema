# Northstar Parcel — Business Intent

**Customer:** Northstar Parcel (illustrative company profile)
**Status:** Working business-intent specification

## 1. Business overview

Northstar Parcel operates regional parcel pickup and delivery services. It manages shipments, routes, drivers, depots, customer contracts, and claims.

## 2. Business goals and desired outcomes

| Business goal | Why it matters | Desired business outcome |
|---|---|---|
| Improve on-time delivery | Late parcels reduce customer trust | On-time delivery exceeds the approved target |
| Reduce delivery cost | Fuel and labor are major operating costs | Cost per parcel decreases without reducing quality |
| Improve first-attempt success | Failed delivery attempts consume capacity | First-attempt delivery rate improves |
| Reduce claim exposure | Damage and loss create refunds and support cost | Claims and claim cost decline |

## 3. Users and their responsibilities

### 3.1 Operations executive

**Responsibility:** Monitor network performance and direct corrective investment.

Typical questions:

- Are delivery, cost, and claim targets being met?
- Which depots and routes need intervention?

### 3.2 Route manager

**Responsibility:** Improve route completion and on-time performance.

Typical questions:

- Which routes are at risk today?
- Which stops were missed or delayed?

### 3.3 Claims manager

**Responsibility:** Reduce loss and damage and improve claims resolution.

Typical questions:

- Which depots have the highest claim rate?
- Are claims increasing for specific carriers or routes?

## 4. Business workflows Acme runs

### 4.1 Monitor daily delivery performance

Tasks:

1. Select a reporting date and depot.
2. Review planned and completed parcel volumes.
3. Identify missed or late deliveries.
4. Assign route follow-up.

### 4.2 Investigate claims

Tasks:

1. Review claim volume and approved claim value.
2. Identify affected routes and service types.
3. Assign corrective action.

## 5. Business artifacts Acme uses

| Artifact | What it represents | Used in |
|---|---|---|
| Shipment | A parcel movement from origin to destination | Delivery performance |
| Route | Planned collection and delivery stops | Route operations |
| Depot | A regional operating facility | Network performance |
| Carrier | Organization completing the transport | Carrier performance |
| Delivery event | A scan or delivery outcome | On-time analysis |
| Claim | Loss or damage reported by a customer | Claim resolution |

## 6. Business constraints, policies, and operating rules

### 6.1 Delivery rules

- On-time delivery must use the customer-approved delivery window.
- Failed delivery attempts must remain visible in parcel history.

### 6.2 Financial rules

- Claim cost must use the approved settled-cost definition.
- Fuel and labor costs must be normalized before depot comparisons.

## 7. Results and KPIs Acme wants to monitor

### 7.1 Network performance

| KPI | Business meaning | Why Acme monitors it |
|---|---|---|
| On-time delivery rate | Delivered shipments inside the approved window divided by eligible deliveries | Measure customer service |
| First-attempt delivery rate | Successful first deliveries divided by attempted deliveries | Reduce rework |
| Cost per parcel | Operating cost divided by delivered parcels | Measure efficiency |
| Parcels per route | Delivered parcels divided by completed routes | Understand route utilization |
| Claim rate | Approved claims divided by delivered shipments | Measure loss and damage |
| Settled claim cost | Approved and settled claim value | Understand claim exposure |

## 8. How Northstar wants to use results

Analytics should detect exceptions, explain route or depot drivers, recommend corrective action, execute approved changes, and measure outcomes.

## 9. Dashboard experience expected by business users

### 9.1 Operations overview

- Delivery performance by depot.
- Cost and claim trends.
- Highest-risk routes.

### 9.2 Route performance

- Planned versus completed stops.
- On-time delivery risk.
- Missed and late parcel counts.

### 9.3 Claims overview

- Claim rate by depot and carrier.
- Settled claim cost.
- Open claims.

### 9.6 Common dashboard behaviors

- Filter by date, depot, route, carrier, and service type.
- Drill from a KPI to route, shipment, or claim detail.
- Preserve source lineage and access controls.

## 10. Business questions that must be resolved

| Area | Question requiring a business decision |
|---|---|
| Delivery | Which delivery window is authoritative for on-time measurement? |
| Costs | Which labor and fuel costs are included in cost per parcel? |
| Claims | When is a claim eligible for the claim-rate denominator? |

## 11. Scope

This document defines business intent and unresolved decisions. It does not define physical database tables or joins.

## 12. Acceptance criteria for the business intent

1. Each KPI has a business meaning and purpose.
2. Source and policy gaps remain visible.
3. Dashboard views trace to role questions.

## 13. Relationship to the analytics compilation process

The platform combines this intent with source evidence and produces candidate mappings, facts, dimensions, dashboard contracts, and quality gaps.
