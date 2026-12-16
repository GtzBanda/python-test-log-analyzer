# Python Test Log Analyzer

A Python-based test log analysis project built to practice software testing, log processing, failure detection, performance analysis, and automated reporting.

## Live Demo

[Open the Python Test Log Analyzer](https://python-test-log-analyzer-5vdhq3z2eqfl8tr2zp7yaf.streamlit.app/)

## What It Does

The project processes sample spacecraft subsystem test logs and analyzes software test execution results, including:

- Test execution summaries
- Passed and failed tests
- Failure messages
- Warning detection
- Test execution times
- Performance trends
- Recurring failures
- Comparisons between test runs

Python extracts relevant information from the logs and generates structured JSON reports. A Streamlit dashboard presents the results in an organized, interactive interface.

## Software Testing

The project uses `pytest` to test and validate the log analysis functionality.

Testing focuses on ensuring that the application correctly processes test logs, identifies results, detects issues, and generates structured reports.

## Dashboard

The dashboard provides:

- Overall test execution summaries
- Test status distribution
- Failure and warning details
- Execution performance analysis
- Slowest test identification
- Recurring failure detection
- Comparisons between test runs
- Organized test results and reports

## Technologies

- Python
- pytest
- Streamlit
- Pandas
- JSON
- Git & GitHub

## Project Purpose

This project was created to build practical experience with software testing, log analysis, debugging, performance monitoring, and automated reporting using sample spacecraft subsystem test data.

The project analyzes existing test results. It does not directly execute spacecraft hardware tests, control spacecraft subsystems, or connect to live satellite telemetry systems.
