# we redo a code here to be sure we understand it 



def main():

    company = input("Enter the company you have applied to: ").split(",")
    print( has_duplicates(company))


    def has_duplicates(companies):

        seen = set()

        for company in companies:
            company = company.strip()
            if company in seen:
                return True

            seen.append(company)

        return False
    main()