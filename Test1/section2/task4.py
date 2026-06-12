""""Create class AgeVerification: (4 Marks)
• Method set_age(age):
→ If age < 0 : raise ValueError
→ If age < 18 : raise custom UnderAgeError
→ If age > 100 : raise custom InvalidAgeError
→ Else : print 'Valid age!'
• Handle all exceptions with finally block."""
class underage():
    pass
class InvalidageError():
    pass

class AgeVerification():
    def set_age(self,age):
        if age < 0 :
           print ("Negative age")
        if age < 18 and age > 0:
            print("underage")
        if age > 100:
            print("Invalidage")
        elif age > 0 :
            print("Valid age")

obj = AgeVerification()

try:
    age = int(input("Enter your age : "))
    obj.set_age(age)
except ValueError as e :
    print(e)
except underage as ua:
    print(ua)
except InvalidageError as ie:
    print(ie)
finally:
    print("Completed")