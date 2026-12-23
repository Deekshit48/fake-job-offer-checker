"""Fake Job Offer Checker - simple rule-based scoring."""
RED_FLAGS = {
 "registration fee":25,"processing fee":25,"training fee":20,"pay":15,"otp":25,
 "aadhaar":15,"pan card":10,"bank account":15,"no interview":20,"whatsapp only":10,
 "bit.ly":10,"gmail.com":10,"urgent":5,"limited seats":5,"guaranteed job":15,
}
def check_offer(text):
    t=text.lower(); score=0; flags=[]
    for word,points in RED_FLAGS.items():
        if word in t: score+=points; flags.append(word)
    score=min(score,100)
    verdict="Very likely FAKE" if score>=60 else "Risky - verify carefully" if score>=30 else "Looks mostly genuine"
    return {"score":score,"verdict":verdict,"flags":flags}
if __name__=="__main__":
    print(check_offer(input("Paste job offer: ")))
