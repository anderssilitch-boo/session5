name = input("whats your name?")
print("nice to meet you", name)
age = input("how old are you?")
try:
    age = int(age)
    print("you were born in", 2025-age, "damn u old asf")
except ValueError:
    print("that is not a proper age/number")
except NameError:
    print("you are misspelling something")
else:
    print("you are good")
finally:
    print("this will be done nomatter what")