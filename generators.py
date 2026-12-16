def squares():
        num=1
        while True:
            yield num*num
            num=num+1


for s in squares():
    if s>100:
        break

    print(s)


