sc = int(input("enter your score :"))

if sc > 200:
    print("high score ")

elif sc > 175 and sc < 199:
    print("good score ")

elif sc > 100 and sc < 149:
    print("average ")

elif sc <100:
    print("need improvement")
else :
    print("low score ")