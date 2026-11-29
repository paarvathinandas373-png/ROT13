import random
list = ["Lantern", "Whisper", "Compass", "Velvet", "Glacier", "Puzzle", "Orchard", "Echo", "Canyon", "Kettle", "Sparrow", "Marble", "Horizon", "Fossil", "Turbine", "Meadow", "Cinder", "Prism", "Harbor", "Nimbus"]
decode = random.choice(list)
def rot13(text):
    word = ""
    for i in text:
        if 'a' <= i <= 'z':
            word += chr((ord(i)-ord('a')+13)%26+ord('a'))
        elif 'A' <= i <= 'Z':
            word += chr((ord(i)-ord('A')+13)%26+ord('A'))
        else:
            word += i      
    return word
print("the word to be decoded is:", rot13(decode))
while True:
    user_input = input("Enter your decoded word: ")
    if user_input.lower()==decode.lower():
        print("Congratulations!, your answer is correct")
        break
    else:
        choice = input("Incorrect answer, try again(y,n)?")
        if choice.lower() == 'n':
            print("The correct answer is:", decode)
            break