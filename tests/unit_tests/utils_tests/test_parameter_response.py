import pandas as pd

from webviz_subsurface._utils.parameter_response import filter_numerical_columns


def test_filter_numerical_columns_skips_text_and_bool_columns() -> None:
    df = pd.DataFrame(
        {
            "ENSEMBLE": ["iter-0", "iter-0"],
            "REAL": [0, 1],
            "FWL": [1700.0, 1705.5],
            "SEED": [1, 2],
            "FACIES_MODEL": ["channels", "lobes"],
            "USE_FAULTS": [True, False],
        }
    )

    assert filter_numerical_columns(df) == ["FWL", "SEED"]
