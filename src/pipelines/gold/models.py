"""
Gold layer model for the nation-region mapping pipeline.

See silver/models.py for the note on bauplan project structure. The gold
model is defined inline in ../models.py.

Gold model included in ../models.py:
  - nation_region_mapping  reads nations_with_region, groups by nation + region,
                           emits one row per nation with count=1 (each nation
                           belongs to exactly one region).
                           materialization_strategy='REPLACE'
"""
