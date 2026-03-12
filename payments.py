class Payments:
    def __init__(self,amount,date,receiver,sender):
        self.amount=amount
        self.date=date
        self.receiver=receiver
        self.sender=sender
    def showPayment(self):
        print("The method of payment ")
    def returnConfirmation(self,isConfirmed):
        return isConfirmed

class creditCardPayment(Payments):
    def __init__(self,payercardno,receivercardno,amount,date,receiver,sender):
        super().init(self,amount,date,receiver,sender)
        self.payercardno=payercardno
        self.receivercardno=receivercardno
    def showPayment(self):
        super().showPayment()
        print("Credit Card Payment")
    def returnConfirmation(self):
       isConfirmed=input("Is the payment confirmed , (y/n)")
       if isConfirmed.upper()=="Y":
           return True
       elif isConfirmed.upper()=="N":
           return False
       else:
           return False
class upiPayment(Payments):
    def __init__(self,scanner,amount,date,receiver,sender):
        super().init(self,amount,date,receiver,sender)
        self.scanner=scanner

class payPalPayment(Payments):
     def __init__(self,amount,date,receiver,sender):
        super().init(self,amount,date,receiver,sender)
