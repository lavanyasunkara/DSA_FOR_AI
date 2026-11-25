exp = [2200,2350,2600,2130,2190]


print(exp[2]-exp[1]," is the extra amount spent in feb month")


print(exp[0]+exp[1]+exp[2]," is the total expense in first quarter")


print("Any month has exact expense of 2000?", 2000 in exp)

exp.append(1980)
print(exp,"List after adding june expense")
exp[3]=exp[3]-200
print("After april correction, list is",exp)


