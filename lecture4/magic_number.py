import random
print("Welcome to the Magic Number Game!(0 - 100)")
mynum = random.randint(0, 100)
ntries = -1
yourguess = -1
while ntries < 7 and yourguess != mynum:
    msg = str(ntries) + ">> "
    if (ntries == 6):
        msg = "Last chance>> "
    yourguess = int(input(msg))
    if yourguess < mynum:
        print("Your guess is too low")
    elif yourguess > mynum:
        print("Your guess is too high")
    ntries += 1

if yourguess == mynum:
    print("Yes It's my number! You win!")
else:
    print("Sorry, you lose. My number is", mynum)