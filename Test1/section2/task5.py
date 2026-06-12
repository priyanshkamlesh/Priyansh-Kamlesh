""""Create a Login System: (4 Marks)
• Private variable __password = 'python@123'
• Private variable __attempts = 3
• Method login(password):
→ Wrong password: attempts -= 1, show remaining
→ If attempts == 0: raise AccountLockedError
→ Correct: print 'Login successful!'
• Handle AccountLockedError with finally block."""

class AccountLockedError(Exception):
    pass


class LoginSystem:
    def __init__(self):
        self.__password = "python@123"
        self.__attempts = 3

    def login(self, password):
        if password == self.__password:
            print("Login successful!")
        else:
            self.__attempts -= 1
            print("Wrong password try again ")

            if self.__attempts == 0:
                raise AccountLockedError("Account locked!")
ls = LoginSystem()
try:
    ls.login("Wrong1")
    ls.login("Wrong2")
    ls.login("Wrong3")
except AccountLockedError as error:
    print(error)
finally:
    print("Login Completed!!!")