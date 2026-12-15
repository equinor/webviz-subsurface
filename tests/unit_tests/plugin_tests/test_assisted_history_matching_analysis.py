import numpy as np
import pandas as pd

from webviz_subsurface.plugins._assisted_history_matching_analysis import _get_zzdata


def test_get_zzdata_blanks_observations_without_active_obs() -> None:
    joint_ks = pd.DataFrame(
        {"WOPR:OP_1": [0.2, 0.4], "WWCT:OP_1": [0.6, 0.8]},
        index=["FWL", "MULTFLT_F1"],
    )
    active_info = pd.DataFrame(
        {"WOPR:OP_1": ["0 active/3"], "WWCT:OP_1": ["3 active/3"]}, index=["ratio"]
    )

    zz_data = _get_zzdata(
        joint_ks, ["FWL", "MULTFLT_F1"], ["WOPR:OP_1", "WWCT:OP_1"], active_info
    )

    np.testing.assert_array_equal(zz_data, [[np.nan, 0.6], [np.nan, 0.8]])
    assert joint_ks["WOPR:OP_1"].tolist() == [0.2, 0.4]
