class Iterator:
    def __init__(self,limit):
        self.limit=limit
        self.prev = 1
        self.next = 1
        self.n=0
    def __iter__(self):
        return self
    def __next__(self):
        if self.n<self.limit:
            curr =self.prev+self.next
            self.prev = self.next
            self.next = curr
            self.n+=1
            return curr
        else:
            raise StopIteration


i= Iterator(5)
itr = iter(i)
print(next(itr))
print(next(itr))
print(next(itr))
print(next(itr))
print(next(itr))
print(next(itr))