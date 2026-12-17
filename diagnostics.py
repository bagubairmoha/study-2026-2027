n = int(input("до какого числа нам читать сумму : "))
cum = 0
for i in range(1,n+1):
    cum += i
print(f"сумма чисил от 1 до {n} = {cum}")

cpck = [int(x) for x in input("ведди числа через пробел : ").split()]
gotof = [x for x in cpck if x % 2 == 0]
print(f"четные чесла  {gotof}")

cpck2 = [int(x) for x in input("ведди числа через пробел : ").split()] 
gotof1 = []
for i in cpck2:
    if i % 2 == 0 :
        gotof1.append(i)
gotof1 = list(set(list(gotof1)))
print(f"четные чесла  {gotof1}")

def dalah(s):
    return s[::-1]
print(dalah("привет"))

class book:
    def __init__(self,t,a):
        self.title = t
        self.author = a
    def info(self):
        return f"{self.title} - {self.author}"
b = book("Война и мир","лев")
print(b.info())