def match_words(words):
    ctr=0
    empty_list=[]
    for word in words:
        if len(word)>1 and word[0]==word[-1]:
            ctr+=1
            empty_list.append(word)

    print("list of words",empty_list)
    return ctr

count=match_words(["tacocat","hello","kayak","games","homwework"])
print("number of words:",count)