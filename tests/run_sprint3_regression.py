
import subprocess
import sys



test_modules = [
    "tests.test_employee",
    "tests.test_manager",
    "tests.test_department",
    "tests.test_leave_request",
    "tests.test_timesheet",
    "tests.test_performance_review",
    "tests.test_payroll_record",
    "tests.test_plant",
    "tests.test_employee_methods",
    "tests.test_employee_interface",
    "tests.test_department_interface",
    "tests.test_plant_interface",
    "tests.test_leave_request_interface",
    "tests.test_timesheet_interface",
    "tests.test_performance_review_interface",
    "tests.test_custom_exceptions",
    "tests.test_report_generator",
    "tests.test_employee_service",
    "tests.test_department_service",
    "tests.test_plant_service",
    "tests.test_leave_request_service",
    "tests.test_time_sheet_service",
    "tests.test_performance_review_service",
    "tests.test_concurrency",
    "tests.test_leave_integrity",
    "tests.test_reporting_integrity",
    "tests.test_review_integrity"
]



def main():
    passed = 0
    failed = []

    print("=" * 55)
    print("WORKHUB - SPRINT 3 REGRESSION TESTING")
    print("=" * 55)

    for index, module in enumerate(test_modules, 1):
        print(f"\n[{index}/{len(test_modules)}] {module}")

        result = subprocess.run(
            [sys.executable, "-m", module],
            capture_output=True,
            text=True
        )

        if result.returncode == 0:
            print("PASSED")
            passed += 1
        else:
            print("FAILED")
            failed.append(module)

            if result.stdout:
                print(result.stdout)

            if result.stderr:
                print(result.stderr)

    print("\n" + "=" * 55)
    print("REGRESSION TEST SUMMARY")
    print("=" * 55)

    print("Total Test Modules:", len(test_modules))
    print("Passed:", passed)
    print("Failed:", len(failed))

    if failed:
        print("\nFailed Modules:")

        for module in failed:
            print("-", module)

        sys.exit(1)

    print("\nALL SPRINT 3 REGRESSION TESTS PASSED")


if __name__ == "__main__":
    main()
