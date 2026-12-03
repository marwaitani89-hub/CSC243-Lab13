
class Locker:

    def __init__(self, name, pin):
        self.name = str(name).strip()
        self.__pin = int(pin)
        self.__closed = True
        self.__wrong = 0

    def get_wrong(self):
        return self.__wrong

    def is_closed(self):
        return self.__closed

    def __stuck(self):
        return self.__wrong >= 3

    def is_stuck(self):
        return self.__stuck()

    def close(self):
        if self.__stuck():
            print("Locker stuck.")
        elif self.__closed:
            print("Already closed.")
        else:
            self.__closed = True
            print("Closed.")

    def set_pin(self, pin):
        if self.__closed:
            print("Cannot change pin.")
        else:
            self.__pin = int(pin)
            print("Pin changed.")

    def __str__(self):
        if self.__stuck():
            return "Locker " + self.name + ": stuck"
        elif self.__closed:
            return "Locker " + self.name + ": closed"
        else:
            return "Locker " + self.name + ": open"

    def open(self, pin):
        if self.__stuck():
            print("Locker stuck.")

        elif not self.__closed:
            print("Already open.")

        elif int(pin) != self.__pin:
            self.__wrong += 1
            print("Wrong pin.")

            if self.__stuck():
                print("Locker stuck.")

        else:
            self.__closed = False
            self.__wrong = 0
            print("Open.")


# Main

box = Locker(" A12 ", 4410)

print(box)
print(box.is_closed())
print(box.get_wrong())
print(box.is_stuck())

box.close()
box.set_pin(1000)
print(box)

box.open(1111)
print(box.get_wrong())

box.open(2222)
print(box.get_wrong())

box.open(4410)
print(box)
print(box.get_wrong())
print(box.is_closed())

box.set_pin(5500)
box.open(5500)
box.close()
print(box)

box.open(4410)
box.open(1234)
box.open(9999)
print(box.is_stuck())
print(box)

box.open(5500)
box.close()
box.set_pin(1)

