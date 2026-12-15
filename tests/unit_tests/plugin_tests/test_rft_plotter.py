import pandas as pd
import pytest

from webviz_subsurface.plugins._rft_plotter._types import ColorAndSizeByType
from webviz_subsurface.plugins._rft_plotter._views._map_view._utils import MapFigure

# pylint: disable=line-too-long
from webviz_subsurface.plugins._rft_plotter._views._sim_vs_obs_view._utils._crossplot_figure import (
    find_sim_range,
    size_color_settings,
)


@pytest.fixture(name="ertdf")
def fixture_ertdf() -> pd.DataFrame:
    """Two realizations of one RFT point in each of two wells, where the
    text column INACTIVE_INFO is without values, as it is for active points.
    """
    return pd.DataFrame(
        {
            "WELL": ["OP_1", "OP_1", "OP_2", "OP_2"],
            "DATE": ["2000-02-01"] * 4,
            "ZONE": ["UpperReek"] * 4,
            "TVD": [1600.0, 1600.0, 1650.0, 1650.0],
            "ENSEMBLE": ["iter-0"] * 4,
            "REAL": [0, 1, 0, 1],
            "EAST": [1000.0, 1000.0, 2000.0, 2000.0],
            "NORTH": [5000.0, 5000.0, 6000.0, 6000.0],
            "SIMULATED": [100.0, 110.0, 200.0, 220.0],
            "OBSERVED": [104.0, 104.0, 190.0, 190.0],
            "DIFF": [-4.0, 6.0, 10.0, 30.0],
            "ABSDIFF": [4.0, 6.0, 10.0, 30.0],
            "STDDEV": [7.0, 7.0, 14.0, 14.0],
            "YEAR": [2000] * 4,
            "INACTIVE_INFO": pd.Series([None] * 4, dtype="str"),
        }
    )


def test_find_sim_range_with_empty_text_column(ertdf: pd.DataFrame) -> None:
    # Mean simulated pressure per point is 105 and 210, the observations 104 and 190
    assert find_sim_range(ertdf) == pytest.approx([93.4, 220.6])


def test_size_color_settings_with_empty_text_column(ertdf: pd.DataFrame) -> None:
    sizeref, cmin, cmax = size_color_settings(
        ertdf, sizeby=ColorAndSizeByType.MISFIT, colorby=ColorAndSizeByType.STDDEV
    )

    assert sizeref == pytest.approx(18.5)
    assert cmin == pytest.approx(7.0)
    assert cmax == pytest.approx(13.3)


def test_map_figure_with_empty_text_column(ertdf: pd.DataFrame) -> None:
    figure = MapFigure(
        ertdf,
        ensemble="iter-0",
        zones=["UpperReek"],
        min_date="2000-01-01",
        max_date="2000-12-31",
    )
    figure.add_misfit_plot(
        sizeby=ColorAndSizeByType.MISFIT, colorby=ColorAndSizeByType.STDDEV
    )

    trace = figure.traces[0]
    assert list(trace["text"]) == ["OP_1", "OP_2"]
    assert list(trace["x"]) == [1000.0, 2000.0]
    assert list(trace["marker"]["size"]) == [5.0, 20.0]
