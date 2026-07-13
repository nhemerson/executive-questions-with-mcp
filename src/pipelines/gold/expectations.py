"""
Gold layer expectations for the nation-region mapping pipeline.

See silver/models.py for the note on bauplan project structure. Gold
expectations are defined inline in ../expectations.py.

Expectations for nation_region_mapping:
  - test_nation_region_mapping_nation_unique          each nation appears once
  - test_nation_region_mapping_nation_no_nulls        nation is never null
  - test_nation_region_mapping_region_no_nulls        region is never null
  - test_nation_region_mapping_region_accepted_values region in the five TPC-H regions
"""
