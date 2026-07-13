"""
Silver layer expectations for the nation-region mapping pipeline.

See silver/models.py for the note on bauplan project structure. Silver
expectations are defined inline in ../expectations.py.

Expectations for nations:
  - test_nations_nationkey_unique      n_nationkey has no duplicates
  - test_nations_name_no_nulls         n_name is never null
  - test_nations_regionkey_no_nulls    n_regionkey is never null

Expectations for regions:
  - test_regions_regionkey_unique      r_regionkey has no duplicates
  - test_regions_name_no_nulls         r_name is never null

Expectations for nations_with_region:
  - test_nations_with_region_nation_unique          each nation appears once
  - test_nations_with_region_region_no_nulls        region is never null
  - test_nations_with_region_region_accepted_values region in the five TPC-H regions
"""
