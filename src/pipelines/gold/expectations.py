"""
Gold layer expectations for both pipelines in this project.

See silver/models.py for the note on bauplan project structure. Gold
expectations are defined inline in ../expectations.py.

Expectations for nation_region_mapping (issue #5):
  - test_nation_region_mapping_nation_unique          each nation appears once
  - test_nation_region_mapping_nation_no_nulls        nation is never null
  - test_nation_region_mapping_region_no_nulls        region is never null
  - test_nation_region_mapping_region_accepted_values region in the five TPC-H regions

Expectations for lineitem_count_by_customer (issue #6):
  - test_lineitem_count_by_customer_custkey_unique          each customer appears once
  - test_lineitem_count_by_customer_custkey_no_nulls        c_custkey is never null
  - test_lineitem_count_by_customer_name_no_nulls           c_name is never null
  - test_lineitem_count_by_customer_region_no_nulls         region is never null
  - test_lineitem_count_by_customer_region_accepted_values  region in the five TPC-H regions
  - test_lineitem_count_by_customer_count_no_nulls          lineitem_count is never null
"""
