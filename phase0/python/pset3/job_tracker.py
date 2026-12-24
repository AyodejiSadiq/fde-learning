'''
Project: job_tracker.py, v1

  What it does: logs one job application.

  Requirements:
  1. Ask for the company name.
  2. Ask for the role.
  3. Ask for the salary. If the input isn't a whole number, print Salary must be a number and ask again. Keep going until it's valid.
  4. Print one summary line.

  Rules:
  - The salary-asking logic goes in its own function, which takes the prompt text and returns the number.
  - Use try/except. No crashing, whatever the user types.
  - Use a main() function.
  - Remove extra spaces from what the user types.

  It has to produce exactly this:
  Company: Ramp
  Role: Data Analyst
  Salary: lots
  Salary must be a number
  Salary: 85k
  Salary must be a number
  Salary: 85000
  Logged: Data Analyst at Ramp, $85000


'''

import csv
import datetime
import os

SAVE_FILE = "applications.csv"
FIELDS = ["company", "role", "salary", "date"]


def main():
    applications = load_applications(SAVE_FILE)
    print(f"Loaded {len(applications)} saved applications")

    collect_application(applications)

    for application in applications:
        print(f"Logged: {application['role']} at {application['company']}, ${application['salary']} on {application['date']}")


def get_salary(prompt):
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print("Salary must be a number")


def collect_application(applications):
    while True:
        company = input("Company: ").strip()
        role = input("Role: ").strip()

        if has_duplicates(applications, company, role):
            print(f"You already logged {role} at {company}")
            continue

        salary = get_salary("Salary: ")
        add_another = input("Add another? (y/n) ").lower()
        application = {"company": company, "role": role, "salary": salary, "date": datetime.date.today()}
        applications.append(application)
        save_application(SAVE_FILE, application)

        if add_another == "n":
            break


def has_duplicates(applications, company, role):
    for application in applications:
        if application["company"].lower() == company.lower() and application["role"].lower() == role.lower():
            return True
    return False


def load_applications(filename):
    if not os.path.exists(filename):
        return []
    applications = []
    with open(filename) as file:
        reader = csv.DictReader(file)
        for row in reader:
            row["salary"] = int(row["salary"])
            applications.append(row)
    return applications


def save_application(filename, application):
    is_new_file = not os.path.exists(filename)
    with open(filename, "a", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        if is_new_file:
            writer.writeheader()
        writer.writerow(application)


if __name__ == "__main__":
    main()
