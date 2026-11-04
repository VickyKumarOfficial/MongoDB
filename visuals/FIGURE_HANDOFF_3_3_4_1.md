# Figures and live-document handoff for Sections 3.3 and 4.1

These are author-created schematic examples. They are not measured results and do not rank database performance. Both PNGs were checked at full resolution. Editable versions are now in the live Google Doc because image upload required sign-in. The PNGs remain optional alternate assets; do not paste them as duplicate figures.

## Section 3.3: order modeling

**File:** `figure_3_3_order_models.png`

**Live placement:** after the paragraph that introduces embedding and referencing, before the longer discussion of when either choice is suitable. Final screenshot: `section_3_3_in_doc.png`.

**Original PNG caption (alternate):** Figure 2. Three ways to represent the same illustrative order: embedded MongoDB items, referenced MongoDB items, and normalized relational tables. The drawing is an author-created synthesis of MongoDB's embedding, referencing, and relationship-design guidance [L]–[N] and PostgreSQL's foreign-key documentation. It illustrates structure and update responsibilities, not comparative speed. The editable live version has a shorter caption and a separate source note.

**Coverage check against the draft:** The three panels cover where order items live, how references connect records, the separate-table relational model, and the possibility of duplicated mutable shared product details. The figure does not cover every case for choosing a model, document-size limits, multi-document transactions, or `$lookup` performance. Keep those explanations in prose.

**Prose handled in the live Doc:** The definition of embedding, the standalone reference definition, and the normalized-table definition were struck. The opening sentence naming the two options and the detailed trade-offs remain.

**Independent source checks:** [MongoDB embedded data](https://www.mongodb.com/docs/manual/data-modeling/embedding/), [MongoDB referenced data](https://www.mongodb.com/docs/manual/data-modeling/referencing/), [MongoDB relationship mapping](https://www.mongodb.com/docs/manual/data-modeling/schema-design-process/map-relationships/), [MongoDB atomicity](https://www.mongodb.com/docs/manual/core/write-operations-atomicity/), [MongoDB `$lookup`](https://www.mongodb.com/docs/manual/reference/operator/aggregation/lookup/), and [PostgreSQL foreign keys](https://www.postgresql.org/docs/current/ddl-constraints.html). The order, customer, item, and product IDs are invented teaching examples.

## Section 4.1: query processing

**File:** `figure_4_1_query_path.png`

**Live placement:** the current small, uncaptained diagram was removed and an editable five-stage flow inserted near the end of Section 4.1. Final screenshot: `section_4_1_in_doc.png`. The removed original is saved as `existing_4_1_original.png`.

**Original PNG caption (alternate):** Figure 3. Simplified read-query path in MongoDB. This author-created schematic draws on Tao et al.'s query-processing study [51] and MongoDB's wire-protocol, query-plan, and WiredTiger documentation. It is a conceptual `find()` path, not a version-specific call graph. Journal and checkpoints are storage-recovery features rather than steps in returning a read result. The editable live version has its own caption and source note.

**Coverage check against the draft and existing figure:** The replacement keeps the application/driver, wire protocol, plan selection, execution, and storage engine. It separates planner from executor and makes the result path legible. It does not replace the text on MVCC, the version-limited optimizer experiment, or Cabral et al.'s conceptual query work; keep those paragraphs.

**Independent source checks:** [Tao et al., author preprint](https://15799.courses.cs.cmu.edu/spring2025/papers/23-mongodb/tao-adc2024.pdf), [MongoDB wire protocol](https://www.mongodb.com/docs/manual/reference/mongodb-wire-protocol/), [MongoDB query plans](https://www.mongodb.com/docs/manual/core/query-plans/), and [MongoDB WiredTiger](https://www.mongodb.com/docs/manual/core/wiredtiger/). The current query-plan manual describes mechanisms beyond the MongoDB 7.0.1 setup studied by Tao et al.; the diagram therefore avoids naming a particular plan-selection algorithm.

**Prose handled in the live Doc:** The first sentence of the paragraph beginning “A query travels from the utility...” was struck. The study-specific details and caveats remain.

**Bibliography note:** Section 4.1 cites [13] and [16], but the current consolidated reference area does not list those numbers. Tao et al. also appears as [51]. Reconcile these references before submission, then update the caption number if the figure sequence changes.
