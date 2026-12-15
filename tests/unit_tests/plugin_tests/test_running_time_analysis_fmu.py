from pathlib import Path

import pytest

from webviz_subsurface.plugins._running_time_analysis_fmu import make_status_df


@pytest.mark.usefixtures("app")
def test_hoverinfo_of_realization_not_started(testdata_folder: Path) -> None:
    """Realization 91 is not part of iter-3, and is therefore added as a
    realization which is not started, with running times without values.
    """
    status_df = make_status_df(
        {
            "iter-3": str(
                testdata_folder / "01_drogon_ahm" / "realization-9[0-2]" / "iter-3"
            )
        },
        "status.json",
    )
    job_status_df = status_df.loc["job"]
    hoverinfo = job_status_df[job_status_df["JOB_ID"] == 46].set_index("REAL")[
        "HOVERINFO"
    ]

    assert hoverinfo.to_dict() == {
        90: "Real: 90<br>Job: #46<br>RMS<br>Running time: 321.0 s<br>Status: Success",
        91: "Real: 91<br>Job: #46<br>RMS<br>Running time: nan s"
        "<br>Status: Realization not started",
        92: "Real: 92<br>Job: #46<br>RMS<br>Running time: 316.0 s<br>Status: Success",
    }
    assert job_status_df["HOVERINFO"].notna().all()
