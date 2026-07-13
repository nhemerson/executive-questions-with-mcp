"""
Nation-region mapping pipeline — expectations for all layers.

Bauplan discovers decorated functions from this file at run time. Expectations
are organized in layer order below (silver base → silver enriched → gold).
"""

import bauplan
from bauplan.standard_expectations import (
    expect_column_accepted_values,
    expect_column_all_unique,
    expect_column_no_nulls,
)

# ---------------------------------------------------------------------------
# Silver base expectations — nations
# ---------------------------------------------------------------------------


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


# ---------------------------------------------------------------------------
# Silver base expectations — regions
# ---------------------------------------------------------------------------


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


# ---------------------------------------------------------------------------
# Silver enriched expectations — nations_with_region
# ---------------------------------------------------------------------------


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


# ---------------------------------------------------------------------------
# Gold expectations — nation_region_mapping
# ---------------------------------------------------------------------------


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
