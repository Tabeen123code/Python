class Locker:
    def __init__(self, pin):
        self.__pin = pin

    def check_pin(self, entered_pin):
        return entered_pin == self.__pin

    def change_pin(self, old_pin, new_pin):
        if old_pin != self.__pin:
            print("Incorrect current pin.")
            return

        if len(new_pin) != 4 or not new_pin.isdigit():
            print("PIN must contain exactly 4 digits.")
            return

        self.__pin = new_pin
        print("PIN changed successfully.")

locker = Locker("9999")
entered = input("Enter your PIN: ")
if locker.check_pin(entered):
    print("Access granted.")
else:
    print("Access denied.")

locker.change_pin("9999", "1234")