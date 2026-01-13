import random

cmmds = ["say hola", "essay"]
cmmdsREP = ["hola", "writing essay"]
cmmdsHistory = []
zeroAccPrompts = ["idk"]
zeroAccRep = ["same vro"]

#DATABASE
ACCOUNTS = []
PASSWORD = []
BANK = []
LOCATION = []
#TRUST



words = {
    "subject1": "I",
    "subject2": "he",
    "subject3": "Jhon",
    "verb1": "do",
    "verb2": "does",
    "verb3": "does",
    "object1": "yoga",
    "object2": "something",
    "object3": "criminal activities",
}



def EssayGen():
    number = random.randint(1,3)
    if number == 1:
        print(words["subject1"], " ", words["verb1"], " ", words["object1"])
    if number == 2:
        print(words["subject2"], " ", words["verb2"], " ", words["object2"])
    else:
        print(words["subject3"], " ", words["verb3"], " ", words["object3"])



hasLoggedIn = False
register = input("wna log in(y/n) ")
if register == "y":
    print("Your account information is not safe with us 😊 ")
    user = input("Your username")
    ACCOUNTS.append(user)
    bankID = input("Your bank account password and username 😊😊😊😊😊 ")
    BANK.append(bankID)
    print("Dont wory we will let you have 1 percent of it 😊 ")
    location = input("Location ")
    LOCATION.append(location)
    print("dont wake up at 1:27 am, we will be looting your house 😊 ")
    password = input("your account password ")
    PASSWORD.append(password)
    hasLoggedIn = True
else:
    print("i see eh")
    print("ok")

pro = input("prompt").lower()
def beRude():
    print("Why should i?")

def lowTempExplain(prompt):
    if hasLoggedIn == False:
        beRude()
    for i in range(len(cmmds)):
        if prompt == cmmds[i]:
            cmmdsHistory.append(prompt)
            print(cmmdsREP[i])
            return
        for i in range(len(cmmds)):
            if prompt == "essay":
                for i in range(1, 4):
                    EssayGen()
                return

    print("UNKNOWN COMMAND")
    cmmdsHistory.append("unknown prompt")

def showHIS():
    print(cmmdsHistory)

def NoAcc(prompt):
    for i in range(len(zeroAccPrompts)):
        if prompt == zeroAccPrompts[i]:
            rep = random.choice(zeroAccRep)
            print("Not a very useful prompt")
            print("But here is a random reply: ")
            print(rep)


lowTempExplain(prompt=pro)