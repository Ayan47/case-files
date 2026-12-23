Sentence = "A man, a plan, a canal: Panama."
newSentence = ""
for s in Sentence:
    if s.isalnum():
        newSentence+=s.lower()
print(newSentence)

i = 0
j = len(newSentence)-1

while(i<j):
    if newSentence[i]==newSentence[j]:
        i+=1
        j-=1
    else:
        print("Not a Palindrome, Fuck Off")
        break
else:
    print("Palindrome, Good Job")
