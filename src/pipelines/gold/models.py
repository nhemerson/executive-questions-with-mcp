"""
Gold layer models for both pipelines in this project.

See silver/models.py for the note on bauplan project structure. Gold
models are defined inline in ../models.py.

Gold models in ../models.py:
  - nation_region_mapping        reads nations_with_region; one row per nation with
                                 its region assignment. materialization_strategy='REPLACE'
                                 (issue #5)

  - lineitem_count_by_customer   reads customers_with_region + orders + lineitems;
                                 one row per customer with total line item count
                                 and the customer's home region.
                                 materialization_strategy='REPLACE'
                                 (issue #6)
"""
