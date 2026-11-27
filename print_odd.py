max = input("Enter a max number: ")
odd = []
for i in range(0,int(max)):
    if i%2!=0:
        odd.append(i)

print("odd numbers:",odd)