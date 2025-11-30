from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "hello"


def quiz():
    score = 0
    qus = [{"qustion":"What is indepandents day of bangladesh?","answer":"1971"},{"qustion":"what is pythn file extension?","answer":".py"},{"qustion":"which programing hero wonners?","answer":"jhonkor Mahbub"}]
    
    print("quiz game a panake shagotom")
    print("----------------------------------------------------------")
    for q in qus:
        user_ans = input(q["qustion"] + " Ans: ")

        if( user_ans.strip().lower() == q["answer"].strip().lower()):
            print("Congratulation your ans is right")
            score += 1
        else:
            print("sorry! your answer is wrong")
            print()

    print("tmr score",score,"/",len(qus))
    if(score == len(qus)):
        print("congratulaton your all ansewr is right")
    elif(score >=2):
        print("your level is good ")
    else:
        print("Practices must be agin")


quiz()