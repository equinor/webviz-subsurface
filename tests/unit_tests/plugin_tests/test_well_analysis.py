import pandas as pd

from webviz_subsurface.plugins._well_analysis._types import PressurePlotMode

# pylint: disable=line-too-long
from webviz_subsurface.plugins._well_analysis._views._well_control_view._utils._well_control_figure import (
    get_filtered_smry,
)


def test_get_filtered_smry_without_end_date() -> None:
    """A network without end date is valid for the rest of the simulation"""
    smry = pd.DataFrame(
        {
            "DATE": pd.to_datetime(["2018-01-01", "2018-02-01", "2018-03-01"]),
            "REAL": [0, 0, 0],
            "WMCTL:A1": [1.0, 1.0, 2.0],
            "WTHP:A1": [50.0, 45.0, 40.0],
        }
    )
    node_network = {
        "start_date": "2018-02-01",
        "end_date": None,
        "nodes": [{"name": "A1", "label": "THP", "pressure": "WTHP:A1"}],
    }

    df = get_filtered_smry(
        node_network, "WMCTL:A1", PressurePlotMode.SINGLE_REAL, real=0, smry=smry
    )

    assert list(df["DATE"]) == list(pd.to_datetime(["2018-02-01", "2018-03-01"]))
    assert list(df["WTHP:A1"]) == [45.0, 40.0]
