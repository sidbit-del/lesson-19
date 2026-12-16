list_l=[3,10,7,75,38,100]
print("list:",list_l)
count=0
for number in list_l:
    count+=number

average=count/len(list_l)
print("average:",average,"sum:",count)
list_l.sort()
print("largest:",list_l[-1],"smallest:",list_l[0])

