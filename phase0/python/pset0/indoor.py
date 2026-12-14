def main():

    word = input("enter your statement ")
    Mass = int(input("enter your mass in kilograms ? "))
    
    print(Einstein(Mass))
    
    print(indoor(word))
    print(playback_speed(word))
    print(convert(word))



def indoor(x):
    return x.lower()

def playback_speed(x):
    return x.replace(" " , "...")

def convert(x):
    return x.replace(":)", "🙂").replace(":(", "🙁")

def Einstein(M):
    return int(M *(300000000**2))

main()