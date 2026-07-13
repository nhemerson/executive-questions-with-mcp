"""
Nation-region mapping pipeline — medallion layers: silver base, silver enriched, gold.

Bauplan discovers decorated functions from this file at run time. The code is
organized in layer order below (silver base → silver enriched → gold) to
mirror the medallion structure described in docs/lakehouse.md.
"""

import bauplan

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


# ---------------------------------------------------------------------------
# Silver enriched — nation joined with its region (stable reference join)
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
# Gold — nation-region mapping: one row per nation with its region assignment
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
