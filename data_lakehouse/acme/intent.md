# Acme Retail — Business Intent

**Document:** `intent.md`  
**Customer:** Acme Retail (illustrative company profile)  
**Version:** 0.1  
**Status:** Working business-intent specification  
**Audience:** Business stakeholders, product managers, data-platform and analytics teams

> **Purpose:** Describe what Acme wants software to help its people accomplish, how the business operates, what information and business artifacts it uses, which rules constrain its decisions, and what outcomes it wants to monitor and improve.
>
> This document describes business intent. It intentionally does **not** prescribe fact tables, dimensions, SQL, joins, or a star schema. Those are derived later by combining this intent with discovered source-system schemas.

---

## 1. Business overview

Acme Retail is modeled as a multi-location retailer that sells products through physical stores and digital channels. It manages a product assortment, supplier relationships, inventory across stores and distribution centers, purchasing, sales, promotions, and customer orders.

Acme wants software that helps teams move from reviewing reports to managing the business through timely, explainable decisions and measurable actions.

The software should help Acme:

1. Grow net sales while protecting gross margin.
2. Keep the right products available in the right locations.
3. Reduce excess, aging, and misplaced inventory.
4. Improve supplier reliability and purchasing decisions.
5. Understand which promotions create incremental sales and profit.
6. Reduce manual investigation and operational follow-up.
7. Learn whether software recommendations and completed actions improve business outcomes.

### 1.1 Operating model

- **Sales channels:** physical stores and ecommerce.
- **Operating locations:** stores and distribution centers.
- **Trading relationships:** suppliers provide products to Acme.
- **Core operating activities:** product and assortment management, demand planning, purchasing, receiving, inventory control, sales, promotion execution, and fulfillment.
- **Management structure:** executives oversee overall performance; category, inventory, and procurement teams manage their respective operating areas.

This is a starting business profile, not a claim about Acme's verified systems, policies, targets, or organization. Stakeholders must confirm the details.

---

## 2. Business goals and desired outcomes

| Business goal | Why it matters | Desired business outcome |
|---|---|---|
| Grow profitable sales | Revenue growth that erodes margin is not sustainable | Net sales and gross margin improve together |
| Improve product availability | Customers cannot buy products that are unavailable | Fewer stockouts and fewer lost-sales opportunities |
| Optimize inventory | Excess stock ties up cash; insufficient stock loses sales | Healthy inventory levels with fewer excess and aging units |
| Improve supplier performance | Late or incomplete deliveries disrupt availability | More reliable, timely receipts and fewer supply exceptions |
| Improve promotion effectiveness | Discounts should create worthwhile incremental value | Promotions produce measurable incremental sales and margin |
| Improve operational productivity | Teams spend time finding issues and coordinating actions | Less manual investigation and faster exception resolution |
| Improve decision quality | Recommendations should be useful and operationally feasible | Higher adoption, successful execution, and measurable outcomes |

Acme should be able to evaluate these outcomes by time period, region, store, product, category, supplier, and channel where the underlying data supports those views.

---

## 3. Users and their responsibilities

### 3.1 Retail operations executive

**Responsibility:** Understand overall business health, prioritize issues, and direct resources.

Typical questions:

- Are sales, gross margin, and inventory performance meeting plan?
- Which regions, stores, or categories are driving the largest positive or negative changes?
- Where are stockouts, excess inventory, or supplier problems putting results at risk?
- Are corrective actions improving performance?
- Which issues need escalation or investment?

Tasks:

- Review performance against plan and prior periods.
- Identify material exceptions and their likely drivers.
- Drill from company or region performance to stores, categories, products, and suppliers.
- Assign owners and prioritize corrective action.
- Review whether actions delivered the expected result.

### 3.2 Inventory manager

**Responsibility:** Maintain appropriate inventory and product availability across locations.

Typical questions:

- Which product-store combinations are at risk of stockout?
- Which products have excess, aging, or slow-moving inventory?
- What inventory is available, reserved, in transit, or already on order?
- Can stock be transferred from one location to another?
- What should be replenished, when, and in what quantity?

Tasks:

- Review inventory position and demand signals.
- Investigate stockout and excess-inventory exceptions.
- Compare inventory across stores and distribution centers.
- Review replenishment and transfer recommendations.
- Approve, reject, or modify proposed actions.
- Track order receipt and the resulting availability.

### 3.3 Procurement manager

**Responsibility:** Manage supplier purchasing and delivery performance.

Typical questions:

- Which suppliers or purchase orders are late or at risk?
- Which late orders affect important products or stores?
- Are actual supplier lead times consistent with expected lead times?
- Which orders should be expedited, reallocated, or escalated?
- Are supplier issues recurring?

Tasks:

- Monitor open purchase orders and delivery milestones.
- Investigate late, short, or incomplete receipts.
- Prioritize supplier issues based on business impact.
- Contact suppliers and coordinate corrective action.
- Track delivery performance and recurring exceptions.

### 3.4 Category manager

**Responsibility:** Improve product-category sales, profitability, assortment, and promotion results.

Typical questions:

- Which products and categories are growing or declining?
- Are discounts generating incremental sales?
- Did a promotion improve gross margin or merely shift sales between periods or products?
- Which products should receive more, less, or different promotional support?
- Are results different across stores or channels?

Tasks:

- Review sales, units, margin, and category trends.
- Compare promotion results with an approved baseline.
- Investigate product, store, and channel differences.
- Review promotion recommendations.
- Adjust promotional plans or raise issues for approval.

---

## 4. Business workflows Acme runs

The following workflows describe how Acme operates and where software should support the work. They are business workflows, not a technical pipeline.

### 4.1 Monitor sales and business performance

**Business objective:** Understand whether the business is performing as expected and identify where intervention is needed.

Tasks:

1. Select a reporting period and relevant region, store, channel, or category.
2. Review net sales, units, gross margin, and margin percentage.
3. Compare results with plan, prior period, and prior-year performance where available.
4. Identify material changes and drill into contributing products, stores, or channels.
5. Record or assign follow-up actions.
6. Review whether performance recovers.

**Software should provide:**

- KPI summaries with clear definitions and comparison periods.
- Trends and breakdowns by relevant business attributes.
- Variance and exception views.
- Drill-down from summary results to the contributing business records.
- Ownership and follow-up status for material issues.

### 4.2 Manage inventory and product availability

**Business objective:** Keep enough inventory to serve expected demand without creating unnecessary excess.

Tasks:

1. Review inventory by product and location.
2. Understand on-hand, reserved, available, on-order, and in-transit quantities.
3. Compare inventory position with expected demand and replenishment policy.
4. Identify stockout risk, excess stock, and aging inventory.
5. Investigate the reason for each exception.
6. Consider replenishment, transfer, expedite, or hold options.
7. Approve or modify the action according to business authority.
8. Track execution and measure the effect on availability and inventory.

**Software should provide:**

- Inventory position and trend by product and location.
- Stockout-risk and excess-inventory queues.
- Demand and coverage context, when forecast data is available.
- Recommended action, rationale, expected impact, and confidence or limitations.
- Approval and execution status.
- Follow-up measurement after the action.

### 4.3 Purchase and receive products

**Business objective:** Secure the required products from suppliers in time to support demand.

Tasks:

1. Review purchasing requirements and inventory needs.
2. Create or review purchase orders.
3. Track ordered quantities, promised dates, and receiving locations.
4. Monitor shipment and receipt milestones.
5. Identify late, short, incomplete, or otherwise problematic orders.
6. Determine which affected products and locations face the greatest risk.
7. Contact suppliers, expedite, or revise the plan.
8. Measure supplier reliability and the impact of delivery problems.

**Software should provide:**

- Open purchase-order visibility.
- Ordered versus received quantity.
- Promised versus actual receipt dates.
- Late-order and lead-time exception lists.
- Supplier performance history.
- Links between a supplier issue, affected products, and inventory risk.

### 4.4 Plan and evaluate promotions

**Business objective:** Use promotions to create incremental business value, not just discounted revenue.

Tasks:

1. Select products, categories, locations, channels, and promotion periods.
2. Define the promotion mechanic, discount, and applicable conditions.
3. Review expected demand, product cost, and inventory availability.
4. Execute the promotion.
5. Monitor sales, units, discounts, and margin during execution.
6. Compare actual performance with an approved baseline or control methodology.
7. Evaluate incremental sales and incremental margin.
8. Record lessons and use them to improve future promotion decisions.

**Software should provide:**

- Promotion calendar and scope.
- Actual sales and margin during the promotion.
- Baseline methodology and comparison results.
- Incremental units, sales, and margin where validly measurable.
- Performance by product, store, category, and channel.
- Clear warnings when the baseline or required data is unavailable.

### 4.5 Review and act on software recommendations

**Business objective:** Turn analytics and predictions into useful, accountable business actions.

Tasks:

1. Receive a recommendation or exception alert.
2. Review the affected product, location, supplier, or promotion.
3. Understand the evidence, assumptions, and reason for the recommendation.
4. Accept, reject, defer, or modify the recommendation.
5. Obtain approval when required.
6. Execute the action in the appropriate operational system.
7. Track whether the action completed or failed.
8. Measure the resulting business outcome.
9. Provide feedback when the recommendation was incorrect or impractical.

**Software should provide:**

- A traceable recommendation identifier.
- Recommendation details, evidence, and creation time.
- User decision and decision reason.
- Approval history.
- Execution status and failure reason.
- Linkage to the business outcome being targeted.
- Feedback capture and an auditable history.

---

## 5. Business artifacts Acme uses

Artifacts are the business objects and records people create, review, approve, or use to run the workflows. They are described here in business language; their actual source-system representation must be discovered.

| Artifact | What it represents | Used in |
|---|---|---|
| Product / SKU | A product Acme sells or manages | Sales, inventory, purchasing, promotions |
| Product category | Business grouping of products | Category and executive analysis |
| Store / location | A store or distribution center | Sales, inventory, transfers, receiving |
| Supplier | Organization providing products | Procurement and supplier performance |
| Sales transaction / order | A customer purchase | Sales and margin analysis |
| Sales line | Product and quantity within a transaction | Product-level sales and returns |
| Inventory position | Stock position for a product at a location and time | Availability and replenishment |
| Inventory movement | Receipt, sale, transfer, adjustment, or other stock change | Inventory reconciliation and movement |
| Purchase order | Request to buy products from a supplier | Procurement and receiving |
| Purchase-order line | Product and quantity requested on an order | Lead time, receipt, and supplier analysis |
| Goods receipt | Record of products received | Supplier delivery and inventory |
| Promotion / campaign | A defined promotional activity | Promotion planning and evaluation |
| Promotion participation | Products and locations included in a promotion | Promotion performance |
| Demand forecast | Expected future demand for a product and location | Replenishment and planning |
| Replenishment policy | Rules for when and how much to reorder | Inventory decisions |
| Transfer request | Proposed or executed movement between locations | Inventory balancing |
| Recommendation | Software-generated proposed action | Decision support |
| Approval | Authorization or rejection of a proposed action | Governance and control |
| Workflow action | An action initiated by a user or software | Execution monitoring |
| Outcome assessment | Observed result after an action | Continuous improvement |

For each artifact, source discovery should establish its authoritative system, business identifier, lifecycle, relevant attributes, relationships, update frequency, and historical availability.

---

## 6. Business constraints, policies, and operating rules

Software recommendations must be feasible under Acme's operating rules. A mathematically attractive recommendation is not useful if the business cannot execute it.

The following are candidate rules to confirm with Acme. They are not assumed to be approved company policy.

### 6.1 Inventory and replenishment rules

- Available inventory must use an agreed definition of on-hand, reserved, held, and in-transit stock.
- Replenishment must consider demand, lead time, safety stock, and order constraints when those inputs exist.
- Orders must respect supplier minimum-order quantities and pack sizes, if applicable.
- Store or distribution-center capacity may limit replenishment.
- Products that are discontinued, blocked, or otherwise ineligible must not be recommended for replenishment.
- A transfer must not reduce the source location below its required inventory protection level.
- Inventory recommendations must identify stale or missing inventory and demand inputs.

### 6.2 Procurement rules

- Purchase orders must follow supplier, purchasing, and approval policies.
- Supplier lead time must distinguish expected, promised, and actual delivery.
- Partial receipts must be represented accurately.
- Expediting may involve additional cost and requires an authorized decision.
- A purchase order should not be treated as fully received merely because one line or partial quantity has arrived.

### 6.3 Promotion rules

- Promotions must respect their approved start/end dates, eligible products, locations, and channels.
- Discount levels and promotional costs must be visible.
- Promotion evaluation must use a documented baseline method.
- Incremental sales and margin must not be presented as causal impact unless the methodology supports that conclusion.
- Inventory availability and supply constraints should be considered when evaluating promotion results.
- Returns, cancellations, and overlapping promotions must be handled consistently.

### 6.4 Financial and measurement rules

- Currency and unit-of-measure conversions must be consistent.
- Net sales must define the treatment of discounts, returns, taxes, shipping, and cancellations.
- Gross margin must use an approved cost definition.
- Percentage KPIs must define denominator and zero-denominator behavior.
- Comparisons must use equivalent date windows and consistent filters.
- Targets, thresholds, and tolerance bands must be business-approved and versioned.

### 6.5 Workflow and governance rules

- Recommendations must identify their owner and current status.
- Actions above configured authority or financial thresholds require approval.
- Rejected, deferred, and modified recommendations should capture a reason where required.
- Executed actions must retain an audit trail.
- Users must only see information and perform actions permitted by their role.
- A failed action must not be counted as a completed action.
- Software must distinguish a recommendation being displayed from one being accepted, executed, or successful.

---

## 7. Results and KPIs Acme wants to monitor

Each KPI needs a business definition, calculation policy, owner, target or explicit no-target status, reporting grain, and required source evidence. Values and targets are intentionally not fabricated here.

### 7.1 Sales and profitability

| KPI | Business meaning | Why Acme monitors it |
|---|---|---|
| Net sales | Sales after agreed discounts and returns | Understand revenue performance |
| Units sold | Quantity sold | Understand product demand |
| Gross margin | Net sales less cost of goods sold | Measure product profitability |
| Gross margin % | Gross margin as a share of net sales | Compare profitability across products and categories |
| Average selling price | Net sales divided by units sold, under an agreed policy | Monitor price and mix changes |
| Sales versus plan | Actual net sales compared with approved plan | Identify performance gaps |

### 7.2 Inventory and availability

| KPI | Business meaning | Why Acme monitors it |
|---|---|---|
| On-hand inventory | Recorded physical stock at a point in time | Understand stock position |
| Available inventory | Stock available under the agreed availability policy | Support fulfillment and replenishment |
| Days of supply | Available inventory relative to expected daily demand | Identify shortage and excess risk |
| Stockout rate | Eligible product-location periods with stockout divided by eligible periods | Monitor availability |
| Excess inventory | Inventory above an approved policy or demand threshold | Reduce overstock |
| Aging inventory | Inventory grouped by time since receipt or another approved age basis | Identify slow-moving stock |
| Inventory turnover | Cost of goods sold relative to average inventory under an agreed period | Measure inventory productivity |

### 7.3 Supplier and procurement

| KPI | Business meaning | Why Acme monitors it |
|---|---|---|
| Supplier on-time rate | Due orders or lines received on time under an approved definition | Measure reliability |
| Average lead time | Time between defined order and receipt milestones | Improve planning |
| Lead-time variance | Difference between expected/promised and actual lead time | Detect supplier instability |
| Fill rate | Received quantity relative to ordered quantity | Measure fulfillment completeness |
| Late purchase orders | Orders or lines past their expected receipt date | Prioritize follow-up |

### 7.4 Promotion and category

| KPI | Business meaning | Why Acme monitors it |
|---|---|---|
| Promotion sales | Sales attributed to promotion scope under an agreed attribution rule | Monitor activity |
| Promotion lift % | Actual sales compared with an approved baseline | Evaluate incremental demand |
| Incremental units | Actual units less baseline units | Quantify additional volume |
| Incremental margin | Incremental revenue less relevant incremental costs | Determine economic value |
| Discount rate | Discount amount relative to an agreed sales base | Monitor promotional investment |
| Promotion ROI | Incremental benefit relative to promotion cost under an approved formula | Compare promotional effectiveness |

### 7.5 Software and operational effectiveness

| KPI | Business meaning | Why Acme monitors it |
|---|---|---|
| Recommendations presented | Recommendations actually shown to users | Understand software usage |
| Recommendation acceptance rate | Accepted recommendations divided by eligible recommendations presented | Assess recommendation usefulness |
| Recommendation rejection rate | Rejected recommendations divided by eligible recommendations presented | Identify potential quality or policy problems |
| Action completion rate | Successfully completed actions divided by accepted actions eligible for execution | Measure execution reliability |
| Time to resolve exception | Elapsed time from exception identification to resolution | Improve operational responsiveness |
| Outcome attainment rate | Actions that meet their defined outcome criteria divided by actions with measurable outcomes | Measure business effectiveness |
| Estimated versus realized impact | Difference between predicted and observed action impact | Improve recommendation quality |

**Important distinction:** acceptance is not business success. Acme needs to measure the full chain:

`Recommendation → User decision → Approved action → Execution → Observed outcome`

---

## 8. How Acme wants to use results to improve the business

Analytics should support a continuous improvement cycle.

### 8.1 Detect

Identify a meaningful deviation, risk, or opportunity.

Examples:

- Stockout risk is increasing in a region.
- A supplier's delivery reliability is declining.
- A promotion is increasing sales but reducing margin.
- Excess inventory is accumulating in selected stores.

### 8.2 Explain

Help the user understand what is driving the result.

Examples:

- Demand increased beyond the forecast.
- A purchase order is late.
- Inventory is concentrated in the wrong locations.
- Promotion discounts exceed the incremental margin generated.

The software should distinguish measured evidence from inferred explanations.

### 8.3 Decide

Present feasible options with supporting evidence.

Examples:

- Replenish from a supplier.
- Transfer inventory between stores.
- Expedite a purchase order.
- Change promotion scope or discount.
- Escalate a recurring supplier issue.

Recommendations should expose material constraints, expected benefits, costs, assumptions, and approval requirements.

### 8.4 Execute

Record the selected action, responsible person, approvals, execution status, and completion evidence.

### 8.5 Measure

Compare the observed result with the expected result and the appropriate baseline.

Examples:

- Did the stockout rate decline after replenishment?
- Did the transfer reduce excess without creating a shortage at the source store?
- Did expediting improve receipt timing enough to justify its cost?
- Did the promotion create incremental margin?
- Did the action resolve the original exception?

### 8.6 Learn

Use actual outcomes and user feedback to improve:

- Forecasts and demand assumptions.
- Replenishment parameters.
- Supplier lead-time assumptions.
- Promotion baselines and planning.
- Recommendation ranking and business rules.
- Workflow design and operational processes.

The platform should retain enough history to compare the recommendation, the decision, the action, and the observed outcome.

---

## 9. Dashboard experience expected by business users

The dashboard should be organized around the questions and workflows above.

### 9.1 Executive overview

The executive wants to see:

- Sales and gross margin versus plan.
- Availability and inventory health.
- Supplier performance.
- Promotion effectiveness.
- Largest exceptions and their business impact.
- Actions in progress and outcomes achieved.

### 9.2 Inventory and availability

The inventory manager wants to see:

- Product and store inventory position.
- Stockout risk and excess inventory.
- Demand and days-of-supply context.
- Replenishment and transfer recommendations.
- Action approval and execution status.

### 9.3 Supplier and procurement

The procurement manager wants to see:

- Supplier scorecards.
- Open and late purchase orders.
- Ordered versus received quantities.
- Promised versus actual delivery.
- Products and stores affected by supplier exceptions.
- Escalation and follow-up status.

### 9.4 Promotion and category

The category manager wants to see:

- Sales, units, and margin by category and product.
- Promotion calendar and performance.
- Actual versus baseline results.
- Incremental sales and margin where measurable.
- Product, store, and channel comparisons.
- Opportunities to improve future promotions.

### 9.5 Recommendation and action effectiveness

Managers want to see:

- Recommendations generated and presented.
- Acceptance, rejection, and deferral.
- Reasons for rejection or modification.
- Approval and execution status.
- Exceptions resolved.
- Expected versus realized business impact.

### 9.6 Common dashboard behaviors

Where the data and access policy permit, users should be able to:

- Filter by date, region, store, channel, category, product, and supplier.
- Compare current and historical periods.
- Drill from an aggregate KPI to its contributing business records.
- See KPI definitions, units, targets, and calculation caveats.
- Identify stale, missing, or incomplete data.
- Export or share permitted results.
- Navigate from an exception to its recommendation and action history.

---

## 10. Business questions that must be resolved

The software must not silently invent business policies. These questions need stakeholder confirmation.

| Area | Question requiring a business decision |
|---|---|
| Sales | How are returns, cancellations, taxes, and shipping treated in net sales? |
| Margin | Which cost definition is used for gross margin? |
| Inventory | What exactly counts as available inventory? |
| Stockout | Is stockout measured by a daily snapshot, intraday availability, or another measure? |
| Demand | Which forecast is authoritative, and at what product/location/time grain? |
| Replenishment | What are the safety-stock, reorder, pack-size, and minimum-order policies? |
| Transfers | Which locations can transfer to each other, and what are the cost and service constraints? |
| Supplier | Is on-time performance measured per order, per line, or quantity-weighted receipt? |
| Promotions | Which baseline methodology is approved? |
| Promotion ROI | Which costs and benefits are included? |
| Targets | Who owns and approves targets and thresholds? |
| Recommendations | Which actions require approval, and who can approve them? |
| Outcomes | How long after an action should its impact be evaluated? |
| Access | Which users can view, approve, execute, or change each business object? |

Unresolved questions should be captured as explicit requirements, not buried in implementation assumptions.

---

## 11. What this intent document does and does not define

### This document defines

- Acme's modeled business context and goals.
- Business personas and responsibilities.
- Tasks and operating workflows.
- Business artifacts used in those workflows.
- Candidate operating constraints and policy rules.
- Desired KPIs and how stakeholders use them.
- Dashboard questions, interactions, and improvement loops.
- Unresolved business decisions requiring confirmation.

### This document does not define

- Physical database structures.
- Source-system table or field names.
- Primary keys, foreign keys, or join paths.
- Fact and dimension tables.
- Star-schema grain decisions.
- SQL transformations or metric implementation.
- Whether required source data actually exists.

Those are outputs of the analytics compilation process, based on this document and the discovered source schemas.

---

## 12. Acceptance criteria for the business intent

The intent is ready for analytics compilation when:

1. Each business goal has an identifiable outcome.
2. Each persona has documented questions and tasks.
3. Each workflow identifies the artifacts it uses and produces.
4. Material business constraints and approval rules are documented or explicitly marked unresolved.
5. Each KPI has an agreed business meaning and calculation policy, or is marked pending.
6. Each desired dashboard result has an identified business purpose and user.
7. Recommendations can be connected to decisions, actions, and outcomes where applicable.
8. Missing information and stakeholder decisions are visible rather than assumed.

---

## 13. Relationship to the analytics compilation process

This document is the **business-intent input** to a separate compilation process.

The platform should combine:

- **Business intent:** this `intent.md` and its structured business specifications.
- **Source evidence:** discovered source catalogs, entities, fields, keys, relationships, history, and data quality.

The compiler should then produce:

1. Business concept catalog.
2. Business concept-to-source mappings.
3. KPI-to-source mappings and calculation definitions.
4. Candidate fact grains and conformed dimensions.
5. Relationship and join validation.
6. Missing-data and unresolved-policy report.
7. Approved analytics/star-schema specification.
8. Dashboard data contract.

The compiler must preserve lineage from each dashboard KPI back to its business definition and supporting source fields.

**Core principle:** Acme tells the platform what it needs to run and improve its business. The platform determines what analytical data structures are required and whether the available source data can support them.
