def analyze_log(file_path):
    with open(file_path, "r") as file:
        log_data = file.read()

    lines = log_data.splitlines()

    passed = 0
    failed = 0
    warnings = 0

    failed_tests = []
    warning_tests = []
    test_durations = []

    current_test = None
    current_status = None

    total_duration = 0

    for line in lines:

        if line.startswith("TEST:"):
            current_test = line.replace("TEST:", "").strip()

        elif line.startswith("STATUS:"):
            status = line.replace("STATUS:", "").strip()
            current_status = status

            if status == "PASS":
                passed += 1

            elif status == "FAIL":
                failed += 1

            elif status == "WARNING":
                warnings += 1

        elif line.startswith("ERROR:") and current_test:
            error_message = line.replace("ERROR:", "").strip()

            failed_tests.append({
                "test": current_test,
                "error": error_message
            })

        elif line.startswith("WARNING:") and current_test:
            warning_message = line.replace("WARNING:", "").strip()

            warning_tests.append({
                "test": current_test,
                "warning": warning_message
            })

        elif line.startswith("DURATION:"):
            duration = line.replace("DURATION:", "").replace("s", "").strip()
            duration = float(duration)

            total_duration += duration

            if current_test:
                test_durations.append({
                    "test": current_test,
                    "duration": duration,
                    "status": current_status
                })

    total_tests = passed + failed + warnings

    if total_tests > 0:
        pass_rate = (passed / total_tests) * 100
    else:
        pass_rate = 0

    return {
        "passed": passed,
        "failed": failed,
        "warnings": warnings,
        "total_tests": total_tests,
        "pass_rate": pass_rate,
        "total_duration": total_duration,
        "failed_tests": failed_tests,
        "warning_tests": warning_tests,
        "test_durations": test_durations
    }