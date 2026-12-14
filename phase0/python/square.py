def main():

    n = int(input("enter your number ? "))
    M = int(input("enter your mass in kilograms ? "))
    print(square(n))
    print(Einstein(M))

def square(n):
    return n*n


def Einstein(M):
    return int(M *(3000000000**2))

main()

