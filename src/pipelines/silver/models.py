"""
Silver layer models for the nation-region mapping pipeline.

Bauplan version 0.1.x discovers model functions only from the project root
(src/pipelines/models.py), not from subdirectories. The silver and gold
models are therefore defined inline in ../models.py, organized by layer.

This file exists to preserve the medallion directory structure described in
docs/lakehouse.md. When bauplan adds recursive project scanning, the decorated
functions below should be moved here and ../models.py should import them.

Silver base models included in ../models.py:
  - nations         reads tpch_1.nation, selects n_nationkey, n_name, n_regionkey
  - regions         reads tpch_1.region, selects r_regionkey, r_name

Silver enriched model included in ../models.py:
  - nations_with_region  joins nations ⋈ regions, produces nation + region columns
"""
