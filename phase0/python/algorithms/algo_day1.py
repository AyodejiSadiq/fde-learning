#problem 1: write a function has_duplicate(companies) that return True if you have applied to any company twice and false otherwise.




def main():

    company = input("What company have you applied to? ").split(",")
    print(has_duplicates(company))

def has_duplicates(companies):

    seen = set()
    for company in companies:
        company = company.strip()
        if company in seen:
            return True

        seen.append(company)

        
    return False



main()

    