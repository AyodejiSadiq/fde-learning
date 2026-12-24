from job_tracker import has_duplicates


def test_empty_list():
    assert has_duplicates([], "Ramp", "Data Analyst") == False


def test_same_company_same_role():
    applications = [{"company": "Ramp", "role": "Data Analyst", "salary": 85000, "date": "2026-12-23"}]
    assert has_duplicates(applications, "Ramp", "Data Analyst") == True


def test_same_company_different_role():
    applications = [{"company": "Ramp", "role": "Data Analyst", "salary": 85000, "date": "2026-12-23"}]
    assert has_duplicates(applications, "Ramp", "Solutions Consultant") == False


def test_ignores_capital_letters():
    applications = [{"company": "Ramp", "role": "Data Analyst", "salary": 85000, "date": "2026-12-23"}]
    assert has_duplicates(applications, "ramp", "data analyst") == True
