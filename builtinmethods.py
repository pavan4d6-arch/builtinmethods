class seq():
    def __init__(self,start,end):
        self.start=start
        self.end=end
    def __iter__(self):
        return self
    def __next__(self):
        if self.start>self.end:
            raise StopIteration
        ele=self.start
        self.start=self.start+5
        return ele

obj=seq(10,25)
itobj=iter(obj)
print(itobj)
while True:
    try:
        print(next(itobj))
    except StopIteration:
        break
       
    