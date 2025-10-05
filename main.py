sentence="I am in eighth grade. In eight grade, I enjoy it very much. I am Charvik."
frequency={}
sentence=sentence.split()
print(sentence)
for i in sentence :
    if i in frequency:
        frequency[i]+=1
    else:
        frequency[i]=1
print(frequency)
        