from abc import ABC, abstractmethod

class a(ABC):
    def move(self):
        pass

class main(a):
    def move(self):
       print('I can walk and run')

class SSS(a):
    def move(self):
        print('I can crawl')

class rank(a):
    def move(self):
       print('I can bark')

class L(a):
    def move(self):
        print('I can roar')

R = main()
R.move()

W = SSS()
W.move()

R = rank()
R.move()

W = L()
W.move()
