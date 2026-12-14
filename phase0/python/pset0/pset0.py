def main():

    word = input("enter your statement ")
    mass = int(input("enter your mass in kilograms ? "))
    dollars = dollars_to_float(input("How much was the meal? "))
    percent = percent_to_float(input("What percentage would you like to tip? "))
    tip = dollars * percent
    print(f"Leave ${tip:.2f}")


    
    print(einstein(mass))
    
    print(indoor(word))
    print(playback_speed(word))
    print(convert(word))



def indoor(x):
    return x.lower()

def playback_speed(x):
    return x.replace(" " , "...")

def convert(x):
    return x.replace(":)", "🙂").replace(":(", "🙁")

def einstein(M):
    return int(M *(300000000**2))

def dollars_to_float(d):
    return float(d.strip("$"))


def percent_to_float(p):
    return float(float(p.strip("%"))/100)

main()