from analyzer import analyze_log


def test_all_tests_pass():
    results = analyze_log("sample_logs/test_run_02.log")

    assert results["total_tests"] == 6
    assert results["passed"] == 6
    assert results["failed"] == 0
    assert results["warnings"] == 0
    assert results["pass_rate"] == 100.0


def test_failed_tests_are_detected():
    results = analyze_log("sample_logs/test_run_01.log")

    assert results["failed"] == 2
    assert len(results["failed_tests"]) == 2


def test_warnings_are_detected():
    results = analyze_log("sample_logs/test_run_01.log")

    assert results["warnings"] == 1
    assert len(results["warning_tests"]) == 1


def test_pass_rate_is_calculated_correctly():
    results = analyze_log("sample_logs/test_run_01.log")

    assert results["pass_rate"] == 50.0


def test_total_duration_is_calculated():
    results = analyze_log("sample_logs/test_run_01.log")

    assert round(results["total_duration"], 2) == 47.33


def test_failed_test_details_are_correct():
    results = analyze_log("sample_logs/test_run_01.log")

    failed_tests = results["failed_tests"]

    assert failed_tests[0]["test"] == "Communication_Link"
    assert failed_tests[0]["error"] == "Timeout after 30 seconds"


def test_warning_details_are_correct():
    results = analyze_log("sample_logs/test_run_01.log")

    warnings = results["warning_tests"]

    assert warnings[0]["test"] == "Telemetry_Output"
    assert warnings[0]["warning"] == (
        "Response time exceeded expected threshold"
    )


def test_test_durations_are_recorded():
    results = analyze_log("sample_logs/test_run_01.log")

    durations = results["test_durations"]

    assert len(durations) == 6
    assert durations[0]["test"] == "Power_On"
    assert durations[0]["duration"] == 2.41

def test_malformed_log_does_not_crash():
    results = analyze_log("test_data/malformed.log")

    assert results["passed"] == 2
    assert results["failed"] == 1
    assert results["total_tests"] == 3