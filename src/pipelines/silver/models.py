"""
Silver layer models for both pipelines in this project.

Bauplan version 0.1.x discovers model functions only from the project root
(src/pipelines/models.py), not from subdirectories. The silver and gold
models are therefore defined inline in ../models.py, organized by layer.

This file exists to preserve the medallion directory structure described in
docs/lakehouse.md. When bauplan adds recursive project scanning, the decorated
functions below should be moved here.

Silver base models in ../models.py:
  - customers         reads tpch_1.customer: c_custkey, c_name, c_nationkey, c_mktsegment
  - orders            reads tpch_1.orders: o_orderkey, o_custkey
  - lineitems         reads tpch_1.lineitem: l_orderkey, l_linenumber
  - nations           reads tpch_1.nation: n_nationkey, n_name, n_regionkey
  - regions           reads tpch_1.region: r_regionkey, r_name

Silver enriched models in ../models.py:
  - nations_with_region     joins nations ⋈ regions → n_nationkey, nation, region
  - customers_with_region   joins customers ⋈ nations_with_region → c_custkey, c_name,
                            c_mktsegment, nation, region
"""
