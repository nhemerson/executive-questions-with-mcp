"""
Medallion pipeline — two business questions on the TPC-H dataset.

  Issue #5 — Nation-region mapping: which region each nation belongs to.
  Issue #6 — Line item count by customer: total line items per customer,
              segmented by the customer's home region (not supplier region).

Bauplan discovers decorated functions from this file at run time. The code is
organized in layer order (silver base → silver enriched → gold) to mirror the
medallion structure in docs/lakehouse.md.
"""

import bauplan

# =============================================================================
# SILVER BASE
# =============================================================================

# ---------------------------------------------------------------------------
# Silver base — customers
# ---------------------------------------------------------------------------


@bauplan.python("3.12", pip={"polars": "1.37"})
@bauplan.model()
def customers(
    customer=bauplan.Model(
        "tpch_1.customer",
        columns=["c_custkey", "c_name", "c_nationkey", "c_mktsegment"],
    ),
):
    import polars as pl

    return (
        pl.DataFrame(customer)
        .select(["c_custkey", "c_name", "c_nationkey", "c_mktsegment"])
        .to_arrow()
    )


# ---------------------------------------------------------------------------
# Silver base — orders
# ---------------------------------------------------------------------------


@bauplan.python("3.12", pip={"polars": "1.37"})
@bauplan.model()
def orders(
    order=bauplan.Model(
        "tpch_1.orders",
        columns=["o_orderkey", "o_custkey"],
    ),
):
    import polars as pl

    return (
        pl.DataFrame(order)
        .select(["o_orderkey", "o_custkey"])
        .to_arrow()
    )


# ---------------------------------------------------------------------------
# Silver base — lineitems
# ---------------------------------------------------------------------------


@bauplan.python("3.12", pip={"polars": "1.37"})
@bauplan.model()
def lineitems(
    lineitem=bauplan.Model(
        "tpch_1.lineitem",
        columns=["l_orderkey", "l_linenumber"],
    ),
):
    import polars as pl

    return (
        pl.DataFrame(lineitem)
        .select(["l_orderkey", "l_linenumber"])
        .to_arrow()
    )


# ---------------------------------------------------------------------------
# Silver base — nations
# ---------------------------------------------------------------------------


@bauplan.python("3.12", pip={"polars": "1.37"})
@bauplan.model()
def nations(
    nation=bauplan.Model(
        "tpch_1.nation",
        columns=["n_nationkey", "n_name", "n_regionkey"],
    ),
):
    import polars as pl

    return (
        pl.DataFrame(nation)
        .select(["n_nationkey", "n_name", "n_regionkey"])
        .to_arrow()
    )


# ---------------------------------------------------------------------------
# Silver base — regions
# ---------------------------------------------------------------------------


@bauplan.python("3.12", pip={"polars": "1.37"})
@bauplan.model()
def regions(
    region=bauplan.Model(
        "tpch_1.region",
        columns=["r_regionkey", "r_name"],
    ),
):
    import polars as pl

    return (
        pl.DataFrame(region)
        .select(["r_regionkey", "r_name"])
        .to_arrow()
    )


# =============================================================================
# SILVER ENRICHED
# =============================================================================

# ---------------------------------------------------------------------------
# Silver enriched — nations with their region
# Stable reference join: attaches the five TPC-H regions to each nation.
# Shared by nation_region_mapping (issue #5) and customers_with_region (issue #6).
# ---------------------------------------------------------------------------


@bauplan.python("3.12", pip={"polars": "1.37"})
@bauplan.model()
def nations_with_region(
    nations=bauplan.Model("nations"),
    regions=bauplan.Model("regions"),
):
    import polars as pl

    df_nations = pl.DataFrame(nations)
    df_regions = pl.DataFrame(regions)
    return (
        df_nations.join(df_regions, left_on="n_regionkey", right_on="r_regionkey")
        .select(
            [
                pl.col("n_nationkey"),
                pl.col("n_name").alias("nation"),
                pl.col("r_name").alias("region"),
            ]
        )
        .to_arrow()
    )


# ---------------------------------------------------------------------------
# Silver enriched — customers enriched with their nation and region
# Attaches the stable geography hierarchy to each customer entity.
# Detection trigger: customers_with_region and nation_region_mapping both
# need the nation→region lookup, so that join lives in nations_with_region
# (above) and is reused here rather than duplicated in gold.
# ---------------------------------------------------------------------------


@bauplan.python("3.12", pip={"polars": "1.37"})
@bauplan.model()
def customers_with_region(
    customers=bauplan.Model(
        "customers",
        columns=["c_custkey", "c_name", "c_nationkey", "c_mktsegment"],
    ),
    nations_with_region=bauplan.Model(
        "nations_with_region",
        columns=["n_nationkey", "nation", "region"],
    ),
):
    import polars as pl

    cust = pl.DataFrame(customers)
    nwr = pl.DataFrame(nations_with_region)
    return (
        cust.join(nwr, left_on="c_nationkey", right_on="n_nationkey")
        .select(
            [
                pl.col("c_custkey"),
                pl.col("c_name"),
                pl.col("c_mktsegment"),
                pl.col("nation"),
                pl.col("region"),
            ]
        )
        .to_arrow()
    )


# =============================================================================
# GOLD
# =============================================================================

# ---------------------------------------------------------------------------
# Gold — nation-region mapping (issue #5)
# Grain: one row per nation.
# ---------------------------------------------------------------------------


@bauplan.python("3.12", pip={"polars": "1.37"})
@bauplan.model(materialization_strategy="REPLACE")
def nation_region_mapping(
    nations_with_region=bauplan.Model(
        "nations_with_region",
        columns=["nation", "region"],
    ),
):
    import polars as pl

    return (
        pl.DataFrame(nations_with_region)
        .group_by(["nation", "region"])
        .agg(pl.len().alias("count"))
        .sort(["region", "nation"])
        .to_arrow()
    )


# ---------------------------------------------------------------------------
# Gold — line item count by customer (issue #6)
# Grain: one row per customer (all 150 000 customers).
# Metric: count of line items across all orders placed by the customer.
# Segmented by the customer's home region (not supplier region).
#
# Join path: customers_with_region → orders (left) → lineitems (left)
# l_linenumber is counted rather than l_orderkey because Polars drops the
# right join key after each join, leaving l_linenumber as the non-null
# sentinel for matched line items.
# ---------------------------------------------------------------------------


@bauplan.python("3.12", pip={"polars": "1.37"})
@bauplan.model(materialization_strategy="REPLACE")
def lineitem_count_by_customer(
    customers_with_region=bauplan.Model(
        "customers_with_region",
        columns=["c_custkey", "c_name", "region"],
    ),
    order_data=bauplan.Model(
        "orders",
        columns=["o_orderkey", "o_custkey"],
    ),
    lineitem_data=bauplan.Model(
        "lineitems",
        columns=["l_orderkey", "l_linenumber"],
    ),
):
    import polars as pl

    cwr = pl.DataFrame(customers_with_region)
    ord_df = pl.DataFrame(order_data)
    li_df = pl.DataFrame(lineitem_data)

    # Left join preserves all customers; l_linenumber is null for customers
    # with no matching line items and is therefore a correct count sentinel.
    return (
        cwr.join(ord_df, left_on="c_custkey", right_on="o_custkey", how="left")
        .join(li_df, left_on="o_orderkey", right_on="l_orderkey", how="left")
        .group_by(["c_custkey", "c_name", "region"])
        .agg(pl.col("l_linenumber").count().alias("lineitem_count"))
        .sort("lineitem_count", descending=True)
        .to_arrow()
    )
