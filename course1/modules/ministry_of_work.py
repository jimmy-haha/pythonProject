import art
from textblob import TextBlob
import pyttsx3

engine = pyttsx3.init()
engine.say("Hello employee, I hope you had a great day of work, it's time to submit your wellness statement")
engine.runAndWait()

print('enter your employee wellness statement: ')
phrase = input('> ')
blob = TextBlob(phrase)
print(blob.sentiment)

while blob.sentiment.polarity < 0.5:
    engine.say("Hello employee, that was not a positive wellness statement, please try again...")
    engine.runAndWait()
    print('please be more positive: ')
    phrase = input('> ')
    blob = TextBlob(phrase)  # 这里while不创建新的作用域, blob会覆盖外面的变量
    
print(art.art("smile"))
print('we appreciate you too')
engine.say('oh that is so great to here, we here at the ministry of work appreciate you too')
engine.runAndWait()
