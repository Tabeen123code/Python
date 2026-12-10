import random
def ansc(uans, corrans):
    return uans.lower() == corrans.lower()

questions = ["Capital of France?", "132 + 567 =?", "Clour of sky?"]
nq = random.choice(questions)

print("Questions: ", nq)
print("Correct: ", ansc("Rome", "Rome"))