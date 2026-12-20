"""Check the schema of a published quality summary without accessing project data."""
PROJECTS = {"ERP reporting", "Retail forecasting", "Sales activity", "Trade analytics", "Telecom churn"}


def validate(checks):
    if set(checks) != PROJECTS:
        raise ValueError("Unexpected set of public project labels")
    for row in checks.values():
        if set(row) != {"tests_passed", "coverage_percent"}:
            raise ValueError("Only aggregate test results can be published")
        if type(row["tests_passed"]) is not int or row["tests_passed"] < 1:
            raise ValueError("Invalid passing test count")
        if type(row["coverage_percent"]) not in (float, int) or not 0 < row["coverage_percent"] <= 100:
            raise ValueError("Invalid coverage")
