# if statement: runs only when the condition is true
age = int(input("How old are you? "))

if age >= 18:
    Print("You can vote!")
    print("congratulations!")

    print("Vote check complete!")

    #if/else: choose one of two paths 
    temp = int(input("what's the temerature outside? "))

    if temp < 10:
         print("It's cold, wear a jacket.")
    else:
        print("No jacket needed.")

print("Weather check done.")

# if/elif/else: handle multiple specific cases 
score = int(input("what's your core out of 100?"))

if score >= 90:
     print("A")