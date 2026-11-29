# P32 — Detailed evidence notes

[Project overview](README.md) · [Evidence](evidence.md)

**Current status:** Data-center inventories complete; separate order open. Both data-center inventories were reported complete by October 14. Lab inventory and requested needs were incomplete; the separate strategic-spares order was not confirmed approved, placed or received.

These selected passages retain technical detail and historical checkpoints from the supplied summaries. “The user” means the portfolio author. References to recordings/configuration exports describe the inventory’s earlier review; those underlying artifacts were not newly supplied or re-inspected for this build. Earlier checkpoints do not override the current conclusion above. New examples mentioned in source material are not historical implementation evidence.

### P32 — Strategic data-center spare-stock inventory and order preparation

This project is distinct from the OOBM hardware requisition. The user requested and developed a two-data-center inventory/order planning structure covering Cisco, Palo Alto, F5, Riverbed, Pure Storage and other appliances, plus optics, fiber, copper, power and related accessories. The user specifically required separate site sheets and vendor/variant distinctions rather than treating all optics with the same speed as interchangeable.

The source workbook has separate site tabs and a stock-guide tab. One reported site inventory contains **169 physical items across 34 count entries**. Entries retain exact part labels and revision differences; example families include Cisco GLC-TE, GLC-T, GLC-SX-MMD, GLC-SX-MM, GLC-LH-SMD and GLC-LH-SM, plus higher-speed optics and seven QSFP-to-SFP+ adapters. Existing detailed P32 notes preserve the remaining identified parts and uncertain labels. Counting an item is not evidence of qualification or a successful compatibility test.

The workbook distinguishes on-hand, reserved, incoming and target quantities, exact specification, connector/form factor, length/color, stocking decision, count date and notes. Its order calculation is conditional on a sufficiently specified item and complete quantities; unknowns remain blank. Candidate rows and the stock guide are planning aids, not a statement that every listed technology is deployed or that any target is a vendor requirement. Blank inventory at a site is unknown, not zero. Cable-family stock targets must not be multiplied across every listed color/length variant.

The September 17–21 discussion broadens the scope to the separate strategic-spares order. The October 14 update says inventories for both data centers were complete, the lab inventory had started but had not progressed for approximately two weeks, and requested hardware needs were still pending from colleagues. No source confirms that the separate spare-stock order was approved, placed, received or reconciled. Keep the completed inventory effort and open order-preparation effort distinct. The OOBM PR submission cannot be used as proof that this separate order was submitted.


---

### P32 — Spare inventory, hardware readiness and procurement support

The user completed spare-hardware inventories at two data centers; a lab inventory remained partially complete pending requests. A 21 September 2026 inventory record identifies 169 items across 34 entries for one data center, including seven Cisco QSFP-to-SFP+ adapters. The 169 items and 34 entries are not totals for both data centers, and adapters/optics must not be described as 169 network appliances.

The inventory includes Palo Alto, F5, Finisar, Intel, Dell, Avago and Cisco hardware/optics context. The user reconciled labels, part numbers and revisions rather than assuming similarly shaped optics were interchangeable. Some candidate part labels, including AFBR-79EBMZ, AFBR-79EQPZ and SFP-GB-GE-T, still required confirmation; they remain uncertain labels rather than verified deployed models.

This work supports operational readiness, hardware identification, inventory accuracy and procurement planning. No dollar savings or reduction in repair time was measured. Related OOBM procurement involved an HLD, partially completed LLD, quotes and a submitted purchase request, with finance/bundling delays. These are real design/procurement responsibilities but not a completed OOBM deployment.
