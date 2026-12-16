integer =[0,1,2,3,4]
binary = ["0", "1", "10", "11", "100"]

binary_dict = {intgr:binry for intgr,binry in zip(integer,binary)}

print(binary_dict)


list = [1,4,3,2,6,7]
invrse= [-1*i for i in list]
print(invrse)


integer = [1, -1, 2, -2, 3, -3]
sqr= {i*i for i in integer}
print(sqr)