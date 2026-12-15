
import json
from pathlib import Path

import pandas as pd
import streamlit as st

from analyzer import analyze_log


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Test Log Analyzer",
    page_icon="🛰️",
    layout="wide"
)

PROJECT_DIR = Path(__file__).resolve().parent
REPORT_PATH = PROJECT_DIR / "reports" / "test_report.json"


# --------------------------------------------------
# CUSTOM DESIGN
# --------------------------------------------------

st.markdown("""
<style>
    .stApp {
        background-color: #0B1220;
        color: #E5E7EB;
    }

    [data-testid="stHeader"] {
        background-color: #0B1220;
    }

    h1, h2, h3 {
        color: #F8FAFC;
    }

    .subtitle {
        color: #94A3B8;
        font-size: 14px;
        margin-top: -12px;
        letter-spacing: 0.5px;
    }

    [data-testid="stMetric"] {
        background-color: #151F30;
        border: 1px solid #263449;
        padding: 18px;
        border-radius: 10px;
    }

    [data-testid="stMetricLabel"] {
        color: #94A3B8;
    }

    [data-testid="stMetricValue"] {
        color: #F8FAFC;
    }

    .section-label {
        color: #94A3B8;
        font-size: 12px;
        font-weight: 600;
        letter-spacing: 1.5px;
        margin-bottom: 12px;
    }

    hr {
        border-color: #263449;
    }

    [data-testid="stDataFrame"] {
        border: 1px solid #263449;
        border-radius: 8px;
    }
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# LOAD REPORT
# --------------------------------------------------

def load_report():
    if not REPORT_PATH.exists():
        return None

    try:
        with open(REPORT_PATH, "r") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        return None


report = load_report()

if report is None:
    st.error("Unable to load the test report. Run main.py first.")
    st.stop()


summary = report["summary"]
report_info = report.get("report_info", {})


# --------------------------------------------------
# LOAD INDIVIDUAL TEST RUNS
# --------------------------------------------------

def load_run_comparison():

    log_folder = PROJECT_DIR / report_info.get(
        "log_folder", "sample_logs"
    )

    if not log_folder.exists():
        return pd.DataFrame()

    run_results = []

    for log_path in sorted(log_folder.glob("*.log")):

        try:
            results = analyze_log(log_path)

            run_results.append({
                "Test Run": log_path.stem,
                "Passed": results["passed"],
                "Failed": results["failed"],
                "Warnings": results["warnings"],
                "Pass Rate": results["pass_rate"],
                "Runtime": results["total_duration"]
            })

        except (OSError, ValueError, KeyError):
            continue

    return pd.DataFrame(run_results)


run_df = load_run_comparison()


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("TEST LOG ANALYZER")

st.markdown(
    '<p class="subtitle">'
    'AUTOMATED TEST ANALYSIS '
    '| EXECUTION PERFORMANCE '
    '| FAILURE MONITORING'
    '</p>',
    unsafe_allow_html=True
)

st.divider()


# --------------------------------------------------
# SYSTEM OVERVIEW
# --------------------------------------------------

st.markdown(
    '<p class="section-label">SYSTEM OVERVIEW</p>',
    unsafe_allow_html=True
)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "TEST RUNS",
    summary["test_runs"]
)

col2.metric(
    "TOTAL TESTS",
    summary["total_tests"]
)

col3.metric(
    "PASS RATE",
    f'{summary["overall_pass_rate"]:.1f}%'
)

col4.metric(
    "TOTAL RUNTIME",
    f'{summary["total_runtime"]:.2f}s'
)

st.write("")


# --------------------------------------------------
# TEST EXECUTION STATUS
# --------------------------------------------------

st.markdown(
    '<p class="section-label">TEST EXECUTION STATUS</p>',
    unsafe_allow_html=True
)

status_left, status_right = st.columns([1, 1.5])

with status_left:

    col1, col2, col3 = st.columns(3)

    col1.metric("PASSED", summary["passed"])
    col2.metric("FAILED", summary["failed"])
    col3.metric("WARNINGS", summary["warnings"])

    st.write("")

    st.markdown("**Overall Pass Rate**")

    st.progress(
        min(max(summary["overall_pass_rate"] / 100, 0), 1)
    )


with status_right:

    st.subheader("Test Result Distribution")

    status_df = pd.DataFrame({
        "Status": ["Passed", "Failed", "Warnings"],
        "Count": [
            summary["passed"],
            summary["failed"],
            summary["warnings"]
        ]
    })

    if summary["total_tests"] > 0:

        donut_spec = {
            "mark": {
                "type": "arc",
                "innerRadius": 48,
                "outerRadius": 82,
                "stroke": "#0B1220",
                "strokeWidth": 3
            },
            "encoding": {
                "theta": {
                    "field": "Count",
                    "type": "quantitative"
                },
                "color": {
                    "field": "Status",
                    "type": "nominal",
                    "scale": {
                        "domain": [
                            "Passed",
                            "Failed",
                            "Warnings"
                        ],
                        "range": [
                            "#22C55E",
                            "#EF4444",
                            "#F59E0B"
                        ]
                    },
                    "legend": {
                        "orient": "bottom",
                        "labelColor": "#CBD5E1",
                        "title": None
                    }
                },
                "tooltip": [
                    {
                        "field": "Status",
                        "type": "nominal"
                    },
                    {
                        "field": "Count",
                        "type": "quantitative"
                    }
                ]
            },
            "view": {
                "stroke": None
            },
            "background": "#0B1220"
        }

        st.vega_lite_chart(
            status_df,
            donut_spec,
            width="stretch",
            height=260
        )

    else:
        st.info("No test results available.")


st.divider()


# --------------------------------------------------
# ISSUES DETECTED
# --------------------------------------------------

st.markdown(
    '<p class="section-label">ISSUES DETECTED</p>',
    unsafe_allow_html=True
)

left, right = st.columns(2)

with left:

    st.subheader("Failed Tests")

    failed_tests = report.get("failed_tests", [])

    if failed_tests:

        st.dataframe(
            pd.DataFrame(failed_tests),
            width="stretch",
            hide_index=True
        )

    else:
        st.success("No failed tests detected.")


with right:

    st.subheader("Warnings")

    warnings = report.get("warnings", [])

    if warnings:

        st.dataframe(
            pd.DataFrame(warnings),
            width="stretch",
            hide_index=True
        )

    else:
        st.success("No warnings detected.")


st.divider()


# --------------------------------------------------
# PERFORMANCE ANALYSIS
# --------------------------------------------------

st.markdown(
    '<p class="section-label">PERFORMANCE ANALYSIS</p>',
    unsafe_allow_html=True
)

left, right = st.columns(2)

with left:

    st.subheader("Slowest Tests")

    slowest_tests = report.get("slowest_tests", [])

    if slowest_tests:

        slow_df = pd.DataFrame(slowest_tests).copy()

        if "duration" in slow_df.columns:

            slow_df["duration"] = slow_df["duration"].map(
                lambda value: f"{value:.2f}s"
            )

        st.dataframe(
            slow_df,
            width="stretch",
            hide_index=True
        )

    else:
        st.info("No execution data available.")


with right:

    st.subheader("Recurring Failures")

    recurring = report.get("recurring_failures", [])

    if recurring:

        recurring_df = pd.DataFrame(recurring).copy()

        if "failure_rate" in recurring_df.columns:

            recurring_df["failure_rate"] = recurring_df[
                "failure_rate"
            ].map(lambda value: f"{value:.1f}%")

        st.dataframe(
            recurring_df,
            width="stretch",
            hide_index=True
        )

    else:
        st.success("No recurring failures detected.")


st.divider()


# --------------------------------------------------
# EXECUTION TIME ANALYSIS
# --------------------------------------------------

st.markdown(
    '<p class="section-label">EXECUTION TIME ANALYSIS</p>',
    unsafe_allow_html=True
)

st.subheader("Average Test Durations")

average_durations = report.get("average_test_durations", [])

if average_durations:

    duration_df = pd.DataFrame(average_durations).copy()

    duration_chart = {
        "mark": {
            "type": "bar",
            "cornerRadiusEnd": 4,
            "color": "#60A5FA"
        },
        "encoding": {
            "y": {
                "field": "test",
                "type": "nominal",
                "sort": "-x",
                "axis": {
                    "title": None,
                    "labelColor": "#CBD5E1",
                    "labelLimit": 220
                }
            },
            "x": {
                "field": "average_duration",
                "type": "quantitative",
                "title": "Average Duration (seconds)",
                "axis": {
                    "titleColor": "#94A3B8",
                    "labelColor": "#94A3B8",
                    "gridColor": "#263449"
                }
            },
            "tooltip": [
                {
                    "field": "test",
                    "type": "nominal"
                },
                {
                    "field": "average_duration",
                    "type": "quantitative",
                    "format": ".2f",
                    "title": "Average Duration (s)"
                }
            ]
        },
        "background": "#0B1220",
        "view": {
            "stroke": None
        }
    }

    st.vega_lite_chart(
        duration_df,
        duration_chart,
        width="stretch",
        height=300
    )

else:
    st.info("No test duration data available.")


st.divider()


# --------------------------------------------------
# TEST RUN COMPARISON
# --------------------------------------------------

st.markdown(
    '<p class="section-label">TEST RUN COMPARISON</p>',
    unsafe_allow_html=True
)

st.subheader("Execution Results by Run")

if not run_df.empty:

    comparison_chart = run_df.melt(
        id_vars=["Test Run"],
        value_vars=["Passed", "Failed", "Warnings"],
        var_name="Status",
        value_name="Tests"
    )

    comparison_spec = {
        "mark": {
            "type": "bar",
            "cornerRadiusEnd": 3
        },
        "encoding": {
            "x": {
                "field": "Test Run",
                "type": "nominal",
                "axis": {
                    "title": None,
                    "labelColor": "#CBD5E1",
                    "labelAngle": 0,
                    "labelLimit": 160
                }
            },
            "y": {
                "field": "Tests",
                "type": "quantitative",
                "title": "Number of Tests",
                "axis": {
                    "titleColor": "#94A3B8",
                    "labelColor": "#94A3B8",
                    "gridColor": "#263449"
                }
            },
            "color": {
                "field": "Status",
                "type": "nominal",
                "scale": {
                    "domain": [
                        "Passed",
                        "Failed",
                        "Warnings"
                    ],
                    "range": [
                        "#22C55E",
                        "#EF4444",
                        "#F59E0B"
                    ]
                },
                "legend": {
                    "orient": "bottom",
                    "labelColor": "#CBD5E1",
                    "title": None
                }
            },
            "tooltip": [
                {"field": "Test Run"},
                {"field": "Status"},
                {"field": "Tests"}
            ]
        },
        "stack": "zero",
        "background": "#0B1220",
        "view": {
            "stroke": None
        }
    }

    st.vega_lite_chart(
        comparison_chart,
        comparison_spec,
        width="stretch",
        height=280
    )

    display_runs = run_df.copy()

    display_runs["Pass Rate"] = display_runs[
        "Pass Rate"
    ].map(lambda value: f"{value:.1f}%")

    display_runs["Runtime"] = display_runs[
        "Runtime"
    ].map(lambda value: f"{value:.2f}s")

    st.dataframe(
        display_runs,
        width="stretch",
        hide_index=True
    )

else:

    st.info(
        "No individual test runs were found for comparison."
    )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "TEST LOG ANALYZER | "
    "PYTHON • STREAMLIT • PANDAS • PYTEST"
)
