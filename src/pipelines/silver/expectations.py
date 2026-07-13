"""
Silver layer expectations for both pipelines in this project.

See silver/models.py for the note on bauplan project structure. Silver
expectations are defined inline in ../expectations.py.

Expectations for customers:
  - test_customers_custkey_unique           c_custkey has no duplicates
  - test_customers_custkey_no_nulls         c_custkey is never null
  - test_customers_name_no_nulls            c_name is never null
  - test_customers_nationkey_no_nulls       c_nationkey is never null

Expectations for orders:
  - test_orders_orderkey_unique             o_orderkey has no duplicates
  - test_orders_orderkey_no_nulls           o_orderkey is never null
  - test_orders_custkey_no_nulls            o_custkey is never null

Expectations for lineitems:
  - test_lineitems_orderkey_no_nulls        l_orderkey is never null
  - test_lineitems_linenumber_no_nulls      l_linenumber is never null

Expectations for nations:
  - test_nations_nationkey_unique           n_nationkey has no duplicates
  - test_nations_name_no_nulls              n_name is never null
  - test_nations_regionkey_no_nulls         n_regionkey is never null

Expectations for regions:
  - test_regions_regionkey_unique           r_regionkey has no duplicates
  - test_regions_name_no_nulls              r_name is never null

Expectations for nations_with_region:
  - test_nations_with_region_nation_unique          each nation appears once
  - test_nations_with_region_region_no_nulls        region is never null
  - test_nations_with_region_region_accepted_values region in the five TPC-H regions

Expectations for customers_with_region:
  - test_customers_with_region_custkey_unique          each customer appears once
  - test_customers_with_region_name_no_nulls           c_name is never null
  - test_customers_with_region_region_no_nulls         region is never null
  - test_customers_with_region_region_accepted_values  region in the five TPC-H regions
"""
