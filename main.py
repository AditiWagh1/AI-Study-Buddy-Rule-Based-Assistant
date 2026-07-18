import datetime
import time
name=input("Enter your name")
presentHour=datetime.datetime.now().hour

if 5<=presentHour<12:
    print("good Morining ",name)
elif 12<=presentHour<17:
    print("good Afternoon ",name)
elif 17<=presentHour<=20:
    print("Good Evening ",name)
else:
    print("Good Night ",name)


print("Namaste! Welcome to Your Chatbot!")
print("You can ask me anything,Type 'bye' to exit from the bot")
responses={
    "hello":"Hi welcome.How can I help you?",
    "how are you":"I am fine.Thank you",
    "who are you":"I am smarrt AI chatbot",
    "motivate me":"Keep going",
    "happy":"Great to hear that",
    "what are functions":"Resuable block of code"
}

def getresponsebot(userQuestion):
    userQuestion=userQuestion.lower()
    for eachkey in responses:
        if eachkey in userQuestion:
            return responses[eachkey]
        
    return "I am not able to tell that I am still in learning mode"


userInput=input("Please ask your question")
reply=getresponsebot(userInput)
print("Bot Response: ",reply)

while True:
    userInput=input("Please ask your question:")
    reply=getresponsebot(userInput)
    print("Bot Response: ",reply)

    if "bye" in userInput.lower():
        break