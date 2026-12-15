# Test Log Analyzer

A Python-based test log analysis tool that processes software test execution logs, identifies failures and warnings, evaluates execution performance, and presents the results through an interactive Streamlit dashboard.

## Project Overview

The Test Log Analyzer was developed to make software test results easier to interpret and evaluate.

Instead of manually reviewing individual test logs, the application extracts important execution data and organizes it into a centralized dashboard. This allows users to quickly identify failed tests, monitor execution times, recognize recurring failures, and compare results across multiple test runs.

The project uses sample spacecraft subsystem test logs to demonstrate its analysis and reporting capabilities.

## Key Features

- **Automated Log Analysis:** Processes test execution logs and extracts relevant test results.
- **Execution Summaries:** Displays total test runs, test counts, pass rates, and overall runtime.
- **Failure Detection:** Identifies failed tests and displays their associated error messages.
- **Warning Detection:** Highlights tests that generate performance or execution warnings.
- **Performance Analysis:** Identifies the slowest tests and calculates average execution durations.
- **Recurring Failure Detection:** Identifies tests that fail across multiple test runs.
- **Test Run Comparison:** Compares execution results across separate test runs.
- **Interactive Dashboard:** Presents analyzed data through visualizations, metrics, and organized tables.

## How It Works

The application follows a straightforward analysis workflow:

1. Test execution logs are provided as input.
2. Python processes the logs and extracts test results.
3. The analyzer generates a structured JSON report.
4. Streamlit reads the report and displays the results in an interactive dashboard.

## Dashboard

The dashboard provides a centralized view of test execution results, including system overview metrics, test status distribution, detected issues, performance analysis, and comparisons between test runs.

## Technologies Used

- **Python** – Log processing and data analysis.
- **Streamlit** – Interactive dashboard development.
- **Pandas** – Data organization and manipulation.
- **JSON** – Structured test report generation and storage.
- **Pytest** – Software testing and test validation.

## Project Structure

```text
PythonProject3/
│
├── analyzer.py
├── main.py
├── dashboard.py
│
├── reports/
│   └── test_report.json
│
├── sample_logs/
│   ├── test_run_01.log
│   └── test_run_02.log
│
├── test_data/
│
└── tests/
```

## Project Scope

This project demonstrates log analysis and reporting using sample test execution data. It does not directly execute spacecraft hardware tests, control spacecraft subsystems, or connect to live satellite telemetry systems.

The focus is on processing existing test results and presenting useful information for software testing, troubleshooting, and performance evaluation.

---

**Project:** Test Log Analyzer  
**Focus:** Software Testing | Test Log Analysis | Performance Monitoring