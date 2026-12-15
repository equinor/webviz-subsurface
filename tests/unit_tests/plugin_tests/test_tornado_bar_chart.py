import pandas as pd

from webviz_subsurface._components.tornado._tornado_bar_chart import TornadoBarChart
from webviz_subsurface._components.tornado._tornado_data import TornadoData


def test_labels_for_sensitivity_with_single_case() -> None:
    """A sensitivity with a single case has a label for one of the bars only"""
    input_df = pd.DataFrame(
        columns=["REAL", "SENSNAME", "SENSCASE", "SENSTYPE", "VALUE"],
        data=[
            [0, "A", "p10_p90", "mc", 10.0],
            [1, "A", "p10_p90", "mc", 20.0],
            [2, "B", "deep", "scalar", 12.0],
        ],
    )
    tornado_data = TornadoData(dframe=input_df, reference="A")
    bar_chart = TornadoBarChart(
        tornado_data,
        plotly_theme={"layout": {"colorway": ["red", "blue"]}},
        number_format=".1f",
    )
    row = list(tornado_data.tornadotable["sensname"]).index("B")

    assert (
        bar_chart.hover_labels()[row] == "<b>Sensname: B</b><br>deep: <b>-20.0 %</b> "
    )
    assert (
        bar_chart.bar_labels("low")[row]
        == "<b>-20.0 %</b>, True: 12.0 , <br><b>Case: deep</b> "
    )
    assert bar_chart.bar_labels("high")[row] == "<b>0.0 %</b>, True: 15.0 , "
