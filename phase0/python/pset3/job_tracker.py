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


def main():

    company = input("Company: ").strip()
    role = input("Role: ").strip() 
    salary = job_tracker("salary: ")
    print(f"Logged: {role} at {company}, ${salary}")



def job_tracker(prompt):
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print("Salary must be a number")
            pass
       



main()

    