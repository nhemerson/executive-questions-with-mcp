"""
Medallion pipeline — expectations for all layers.

Covers both the nation-region mapping pipeline (issue #5) and the line item
count by customer pipeline (issue #6). Organized in layer order:
silver base → silver enriched → gold.
"""

import bauplan
from bauplan.standard_expectations import (
    expect_column_accepted_values,
    expect_column_all_unique,
    expect_column_no_nulls,
)

# =============================================================================
# SILVER BASE — customers
# =============================================================================


@bauplan.expectation()
@bauplan.python("3.12")
def test_customers_custkey_unique(
    data=bauplan.Model("customers", columns=["c_custkey"]),
):
    return expect_column_all_unique(data, "c_custkey")


@bauplan.expectation()
@bauplan.python("3.12")
def test_customers_custkey_no_nulls(
    data=bauplan.Model("customers", columns=["c_custkey"]),
):
    return expect_column_no_nulls(data, "c_custkey")


@bauplan.expectation()
@bauplan.python("3.12")
def test_customers_name_no_nulls(
    data=bauplan.Model("customers", columns=["c_name"]),
):
    return expect_column_no_nulls(data, "c_name")


@bauplan.expectation()
@bauplan.python("3.12")
def test_customers_nationkey_no_nulls(
    data=bauplan.Model("customers", columns=["c_nationkey"]),
):
    return expect_column_no_nulls(data, "c_nationkey")


# =============================================================================
# SILVER BASE — orders
# =============================================================================


@bauplan.expectation()
@bauplan.python("3.12")
def test_orders_orderkey_unique(
    data=bauplan.Model("orders", columns=["o_orderkey"]),
):
    return expect_column_all_unique(data, "o_orderkey")


@bauplan.expectation()
@bauplan.python("3.12")
def test_orders_orderkey_no_nulls(
    data=bauplan.Model("orders", columns=["o_orderkey"]),
):
    return expect_column_no_nulls(data, "o_orderkey")


@bauplan.expectation()
@bauplan.python("3.12")
def test_orders_custkey_no_nulls(
    data=bauplan.Model("orders", columns=["o_custkey"]),
):
    return expect_column_no_nulls(data, "o_custkey")


# =============================================================================
# SILVER BASE — lineitems
# =============================================================================


@bauplan.expectation()
@bauplan.python("3.12")
def test_lineitems_orderkey_no_nulls(
    data=bauplan.Model("lineitems", columns=["l_orderkey"]),
):
    return expect_column_no_nulls(data, "l_orderkey")


@bauplan.expectation()
@bauplan.python("3.12")
def test_lineitems_linenumber_no_nulls(
    data=bauplan.Model("lineitems", columns=["l_linenumber"]),
):
    return expect_column_no_nulls(data, "l_linenumber")


# =============================================================================
# SILVER BASE — nations
# =============================================================================


@bauplan.expectation()
@bauplan.python("3.12")
def test_nations_nationkey_unique(
    data=bauplan.Model("nations", columns=["n_nationkey"]),
):
    return expect_column_all_unique(data, "n_nationkey")


@bauplan.expectation()
@bauplan.python("3.12")
def test_nations_name_no_nulls(
    data=bauplan.Model("nations", columns=["n_name"]),
):
    return expect_column_no_nulls(data, "n_name")


@bauplan.expectation()
@bauplan.python("3.12")
def test_nations_regionkey_no_nulls(
    data=bauplan.Model("nations", columns=["n_regionkey"]),
):
    return expect_column_no_nulls(data, "n_regionkey")


# =============================================================================
# SILVER BASE — regions
# =============================================================================


@bauplan.expectation()
@bauplan.python("3.12")
def test_regions_regionkey_unique(
    data=bauplan.Model("regions", columns=["r_regionkey"]),
):
    return expect_column_all_unique(data, "r_regionkey")


@bauplan.expectation()
@bauplan.python("3.12")
def test_regions_name_no_nulls(
    data=bauplan.Model("regions", columns=["r_name"]),
):
    return expect_column_no_nulls(data, "r_name")


# =============================================================================
# SILVER ENRICHED — nations_with_region
# =============================================================================


@bauplan.expectation()
@bauplan.python("3.12")
def test_nations_with_region_nation_unique(
    data=bauplan.Model("nations_with_region", columns=["nation"]),
):
    return expect_column_all_unique(data, "nation")


@bauplan.expectation()
@bauplan.python("3.12")
def test_nations_with_region_region_no_nulls(
    data=bauplan.Model("nations_with_region", columns=["region"]),
):
    return expect_column_no_nulls(data, "region")


@bauplan.expectation()
@bauplan.python("3.12")
def test_nations_with_region_region_accepted_values(
    data=bauplan.Model("nations_with_region", columns=["region"]),
):
    return expect_column_accepted_values(
        data,
        "region",
        accepted_values=["AFRICA", "AMERICA", "ASIA", "EUROPE", "MIDDLE EAST"],
    )


# =============================================================================
# SILVER ENRICHED — customers_with_region
# =============================================================================


@bauplan.expectation()
@bauplan.python("3.12")
def test_customers_with_region_custkey_unique(
    data=bauplan.Model("customers_with_region", columns=["c_custkey"]),
):
    return expect_column_all_unique(data, "c_custkey")


@bauplan.expectation()
@bauplan.python("3.12")
def test_customers_with_region_name_no_nulls(
    data=bauplan.Model("customers_with_region", columns=["c_name"]),
):
    return expect_column_no_nulls(data, "c_name")


@bauplan.expectation()
@bauplan.python("3.12")
def test_customers_with_region_region_no_nulls(
    data=bauplan.Model("customers_with_region", columns=["region"]),
):
    return expect_column_no_nulls(data, "region")


@bauplan.expectation()
@bauplan.python("3.12")
def test_customers_with_region_region_accepted_values(
    data=bauplan.Model("customers_with_region", columns=["region"]),
):
    return expect_column_accepted_values(
        data,
        "region",
        accepted_values=["AFRICA", "AMERICA", "ASIA", "EUROPE", "MIDDLE EAST"],
    )


# =============================================================================
# GOLD — nation_region_mapping (issue #5)
# =============================================================================


@bauplan.expectation()
@bauplan.python("3.12")
def test_nation_region_mapping_nation_unique(
    data=bauplan.Model("nation_region_mapping", columns=["nation"]),
):
    return expect_column_all_unique(data, "nation")


@bauplan.expectation()
@bauplan.python("3.12")
def test_nation_region_mapping_nation_no_nulls(
    data=bauplan.Model("nation_region_mapping", columns=["nation"]),
):
    return expect_column_no_nulls(data, "nation")


@bauplan.expectation()
@bauplan.python("3.12")
def test_nation_region_mapping_region_no_nulls(
    data=bauplan.Model("nation_region_mapping", columns=["region"]),
):
    return expect_column_no_nulls(data, "region")


@bauplan.expectation()
@bauplan.python("3.12")
def test_nation_region_mapping_region_accepted_values(
    data=bauplan.Model("nation_region_mapping", columns=["region"]),
):
    return expect_column_accepted_values(
        data,
        "region",
        accepted_values=["AFRICA", "AMERICA", "ASIA", "EUROPE", "MIDDLE EAST"],
    )


# =============================================================================
# GOLD — lineitem_count_by_customer (issue #6)
# =============================================================================


@bauplan.expectation()
@bauplan.python("3.12")
def test_lineitem_count_by_customer_custkey_unique(
    data=bauplan.Model("lineitem_count_by_customer", columns=["c_custkey"]),
):
    return expect_column_all_unique(data, "c_custkey")


@bauplan.expectation()
@bauplan.python("3.12")
def test_lineitem_count_by_customer_custkey_no_nulls(
    data=bauplan.Model("lineitem_count_by_customer", columns=["c_custkey"]),
):
    return expect_column_no_nulls(data, "c_custkey")


@bauplan.expectation()
@bauplan.python("3.12")
def test_lineitem_count_by_customer_name_no_nulls(
    data=bauplan.Model("lineitem_count_by_customer", columns=["c_name"]),
):
    return expect_column_no_nulls(data, "c_name")


@bauplan.expectation()
@bauplan.python("3.12")
def test_lineitem_count_by_customer_region_no_nulls(
    data=bauplan.Model("lineitem_count_by_customer", columns=["region"]),
):
    return expect_column_no_nulls(data, "region")


@bauplan.expectation()
@bauplan.python("3.12")
def test_lineitem_count_by_customer_region_accepted_values(
    data=bauplan.Model("lineitem_count_by_customer", columns=["region"]),
):
    return expect_column_accepted_values(
        data,
        "region",
        accepted_values=["AFRICA", "AMERICA", "ASIA", "EUROPE", "MIDDLE EAST"],
    )


@bauplan.expectation()
@bauplan.python("3.12")
def test_lineitem_count_by_customer_count_no_nulls(
    data=bauplan.Model("lineitem_count_by_customer", columns=["lineitem_count"]),
):
    return expect_column_no_nulls(data, "lineitem_count")
