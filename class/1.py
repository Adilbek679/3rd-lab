class St:
    def init(any):
        any.str = ""
    def getString(any):
        any.str = input()
    def printString(any):
        print(any.str.upper())
    
x = St()
x.getString()
x.printString()