# Learning focus: tabular aggregation contract checks
import pytest

pd = pytest.importorskip("pandas")


def test_groupby_sum_by_category():
    df = pd.DataFrame(
        {
            "category": ["A", "A", "B"],
            "value": [10, 5, 7],
        }
    )

    grouped = df.groupby("category", as_index=False)["value"].sum()
    got = dict(zip(grouped["category"], grouped["value"]))
    assert got == {"A": 15, "B": 7}
