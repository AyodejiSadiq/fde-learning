def main():

    #camel = input("camelCase: ")
    #print(camelCase(camel))
    
    
    #coke_machine()

    '''plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")
'''
    item = input("Item: ").strip().lower()
    fruit(item)

def camelCase(camelCase):
    snake = ""

    for name in camelCase:
        if name.isupper():
            snake = snake + "_" + name.lower()
        else:
            snake = snake + name
    return snake 



def coke_machine():
    amount_due = 50
  
    while amount_due > 0:
        print("Amount Due:", amount_due)
        coin = int(input("Insert Coin: "))

        if coin in [25, 10, 5]:
            amount_due = amount_due - coin

    print("Change Owed:", abs(amount_due))
   


def twttr(word):
    for _ in "aeiouAEIOU":
        word = word.replace(_ , "")

    return word

def is_valid(s):
      if not 2 <= len(s) <= 6:
          return False
      if not s.isalnum():
          return False
      if not s[:2].isalpha():
          return False

      seen_digit = False
      for c in s:
          if c.isdigit():
              if not seen_digit and c == "0":
                  return False
              seen_digit = True
          elif seen_digit:
              return False

      return True
                    
                    
def fruit(item):
      fruits = {
          "apple": 130,
          "avocado": 50,
          "banana": 110,
          "cantaloupe": 50,
          "grapefruit": 60,
          "grapes": 90,
          "honeydew melon": 50,
          "kiwifruit": 90,
          "lemon": 15,
          "lime": 20,
          "nectarine": 60,
          "orange": 80,
          "peach": 60,
          "pear": 100,
          "pineapple": 50,
          "plums": 70,
          "strawberries": 50,
          "sweet cherries": 100,
          "tangerine": 50,
          "watermelon": 80,
      }

      if item in fruits:
          print("Calories:", fruits[item])


    
        


main()