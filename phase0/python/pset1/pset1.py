def main():
    
    #result = input("What is the answer to the Great Question of Life, the Universe and Everything ?").strip().lower()
    #greeting = input("Greeting: ").strip().lower()
    #filename = input("File name: ").lower().strip()
    #interpret = input("Expression: ").split()
    time = input("What time is it? ").strip()
    meal(convert(time))
    #print(deep(result))
    #print(bank (greeting))
    #print(extensions(filename))
    #print(interpreter(interpret))
    
def deep(answer):

    match answer:
        case "42" | "forty-two" | "forty two":
            return "Yes"
        case _:
            return "No" 


def bank(answer):
    if answer.startswith("hello"):
        return "$0"
    
    elif  answer.startswith("h"):   
        return "$20"

    else:
        return "$100"

def extensions(file):
          
    if file.endswith(".gif"):
        return ("image/gif")
        
    elif file.endswith(".jpg") or file.endswith(".jpeg"):
        return ("image/jpeg")
                
    elif file.endswith(".png"):
        return ("image/png")

    elif file.endswith(".pdf"):
        return ("application/pdf")

    elif file.endswith(".txt"):
        return ("text/plain")

    elif file.endswith(".zip"):
        return ("application/zip")

    else:
        return ("application/octet-stream")        

def interpreter(interpret):

    x = float(interpret[0])
    y = interpret[1] 
    z = float(interpret[2])

    if y == "+":
        answer = float(x + z)
    elif y == "-":
        answer = float(x - z)
    elif y == "*":
        answer = float(x * z)
    elif y == "/":
        answer = float(x / z)
    else:
        answer = "Unknown operator"

    return answer

def meal(time):

    if 7 <= time <= 8:
        print("breakfast time")
    elif 12 <= time <= 13:
        print("lunch time")
    elif 18 <= time <= 19:
        print("dinner time")

def convert(time):
    hours, minutes = time.split(":")
    return int(hours) + int(minutes)/60

main()
