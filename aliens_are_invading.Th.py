aliens = 2
password = "MARCUSISTHEBEST"
print("Quickly! Aliens are invading the planet.")
print("You need to activate the global defence platforms.")
print("Hope you know the password, for earth's sake...")
print()
print("--------------------------------------------------")
print("       WELCOME TO THE GLOBAL DEFENCE NETWORK       ")
print("--------------------------------------------------")
print()
guess = input("please enter the passcode").upper()
while guess != password:
    print()
    print("INCORRECT PASSCODE")
    print()
    aliens = aliens ** 2
    print("there are",aliens,"aliens on earth")
    if aliens > 7400000000:
        break
    guess = input("please enter the passcode").upper()
if aliens > 8000000000:
    print("Noooooo! The aliens have outnumbered os.All is lost.")
else:
    print("Hooray! We won the fight and the world is saved")
    
        
    