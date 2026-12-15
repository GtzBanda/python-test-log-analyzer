import os
import json
from datetime import datetime

from analyzer import analyze_log


log_folder = "sample_logs"
report_folder = "reports"

total_runs = 0
total_tests = 0
total_passed = 0
total_failed = 0
total_warnings = 0
total_duration = 0

all_failed_tests = []
all_warning_tests = []
all_test_durations = []

failure_counts = {}
test_duration_totals = {}
test_duration_counts = {}


for file_name in os.listdir(log_folder):

    if file_name.endswith(".log"):

        file_path = os.path.join(log_folder, file_name)

        print("\n==============================")
        print(f"ANALYZING: {file_name}")
        print("==============================")

        results = analyze_log(file_path)

        print(f"Total Tests: {results['total_tests']}")
        print(f"Passed: {results['passed']}")
        print(f"Failed: {results['failed']}")
        print(f"Warnings: {results['warnings']}")
        print(f"Pass Rate: {results['pass_rate']:.1f}%")
        print(f"Total Duration: {results['total_duration']:.2f}s")

        total_runs += 1
        total_tests += results["total_tests"]
        total_passed += results["passed"]
        total_failed += results["failed"]
        total_warnings += results["warnings"]
        total_duration += results["total_duration"]

        all_failed_tests.extend(results["failed_tests"])
        all_warning_tests.extend(results["warning_tests"])
        all_test_durations.extend(results["test_durations"])

        # Track recurring failures
        for failed_test in results["failed_tests"]:

            test_name = failed_test["test"]

            if test_name in failure_counts:
                failure_counts[test_name] += 1
            else:
                failure_counts[test_name] = 1

        # Track test durations
        for test in results["test_durations"]:

            test_name = test["test"]
            duration = test["duration"]

            if test_name in test_duration_totals:
                test_duration_totals[test_name] += duration
                test_duration_counts[test_name] += 1
            else:
                test_duration_totals[test_name] = duration
                test_duration_counts[test_name] = 1


# Calculate overall pass rate

if total_tests > 0:
    overall_pass_rate = (total_passed / total_tests) * 100
else:
    overall_pass_rate = 0


# Calculate slowest tests

sorted_tests = sorted(
    all_test_durations,
    key=lambda test: test["duration"],
    reverse=True
)

slowest_tests = sorted_tests[:5]


# Calculate recurring failures

recurring_failures = []

for test_name, failures in failure_counts.items():

    failure_rate = (failures / total_runs) * 100

    recurring_failures.append({
        "test": test_name,
        "failures": failures,
        "total_runs": total_runs,
        "failure_rate": failure_rate
    })


recurring_failures.sort(
    key=lambda test: test["failures"],
    reverse=True
)


# Calculate average test durations

average_durations = []

for test_name in test_duration_totals:

    average_duration = (
        test_duration_totals[test_name]
        / test_duration_counts[test_name]
    )

    average_durations.append({
        "test": test_name,
        "average_duration": average_duration
    })


average_durations.sort(
    key=lambda test: test["average_duration"],
    reverse=True
)


# Build report

report = {
    "report_info": {
        "report_type": "Automated Test Analysis Report",
        "generated_at": datetime.now().isoformat(),
        "log_folder": log_folder
    },

    "summary": {
        "test_runs": total_runs,
        "total_tests": total_tests,
        "passed": total_passed,
        "failed": total_failed,
        "warnings": total_warnings,
        "overall_pass_rate": overall_pass_rate,
        "total_runtime": total_duration
    },

    "failed_tests": all_failed_tests,

    "warnings": all_warning_tests,

    "slowest_tests": slowest_tests,

    "recurring_failures": recurring_failures,

    "average_test_durations": average_durations
}


# Create reports folder

os.makedirs(report_folder, exist_ok=True)


# Save JSON report

report_path = os.path.join(
    report_folder,
    "test_report.json"
)

with open(report_path, "w") as report_file:

    json.dump(
        report,
        report_file,
        indent=4
    )


# Console summary

print("\n")
print("========================================")
print("OVERALL TEST SUMMARY")
print("========================================")

print(f"Test Runs: {total_runs}")
print(f"Total Tests: {total_tests}")
print(f"Passed: {total_passed}")
print(f"Failed: {total_failed}")
print(f"Warnings: {total_warnings}")
print(f"Overall Pass Rate: {overall_pass_rate:.1f}%")
print(f"Total Runtime: {total_duration:.2f}s")


if all_failed_tests:

    print("\nFAILED TESTS")
    print("----------------------------------------")

    for test in all_failed_tests:

        print(f"Test: {test['test']}")
        print(f"Error: {test['error']}")
        print()


if all_warning_tests:

    print("WARNINGS")
    print("----------------------------------------")

    for test in all_warning_tests:

        print(f"Test: {test['test']}")
        print(f"Warning: {test['warning']}")
        print()


print("SLOWEST TESTS")
print("----------------------------------------")

for test in slowest_tests:

    print(
        f"{test['test']} - "
        f"{test['duration']:.2f}s - "
        f"{test['status']}"
    )


if recurring_failures:

    print("\nRECURRING FAILURES")
    print("----------------------------------------")

    for test in recurring_failures:

        print(f"{test['test']}")
        print(
            f"Failures: {test['failures']} / "
            f"{test['total_runs']} runs"
        )
        print(
            f"Failure Rate: "
            f"{test['failure_rate']:.1f}%"
        )
        print()


print("AVERAGE TEST DURATIONS")
print("----------------------------------------")

for test in average_durations:

    print(
        f"{test['test']} - "
        f"{test['average_duration']:.2f}s"
    )


print("\n")
print("========================================")
print("REPORT GENERATED")
print("========================================")
print(f"Saved to: {report_path}")