import pandas as pd

from webviz_subsurface.plugins._swatinit_qc._business_logic import SwatinitQcDataModel


def test_resample_dataframe_weights_flagged_points() -> None:
    dframe = pd.DataFrame(
        {
            "QC_FLAG": ["WATER", "PC_SCALED"] + ["SWL_TRUNC"] * 6,
            "SWATINIT": [1.0, 0.5, 0.2, 0.2, 0.3, 0.3, 0.4, 0.4],
        }
    )

    resampled = SwatinitQcDataModel.resample_dataframe(dframe, max_points=6)

    assert len(resampled) == 6
    weight_per_flag = {"WATER": 0.1, "PC_SCALED": 0.5, "SWL_TRUNC": 1.0}
    assert list(resampled["sample_weight"]) == [
        weight_per_flag[flag] for flag in resampled["QC_FLAG"]
    ]


def test_resample_dataframe_when_max_points_exceeds_sum_of_weights() -> None:
    """Mostly water gives a sum of weights (3.6) below the requested 8 points"""
    dframe = pd.DataFrame(
        {
            "QC_FLAG": ["WATER"] * 6 + ["PC_SCALED"] * 2 + ["SWL_TRUNC"] * 2,
            "SWATINIT": [1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 0.5, 0.6, 0.2, 0.3],
        },
        index=range(100, 110),
    )

    resampled = SwatinitQcDataModel.resample_dataframe(dframe, max_points=8)

    assert len(resampled) == 8
    assert resampled.index.is_unique
    assert resampled[dframe.columns].equals(dframe.loc[resampled.index])
