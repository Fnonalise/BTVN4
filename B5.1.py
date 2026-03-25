# ===== Bài 1: Quản lý Sách (Class & Object) =====

class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def display_info(self):
        print(f"Tên sách: {self.title}")
        print(f"Tác giả: {self.author}")
        print(f"Năm xuất bản: {self.year}")
        print()


print("=== Bài 1: Quản lý Sách ===")
book1 = Book("Dế Mèn Phiêu Lưu Ký", "Tô Hoài", 1941)
book2 = Book("Truyện Kiều", "Nguyễn Du", 1820)

book1.display_info()
book2.display_info()


# ===== Bài 2: Tài khoản Ngân hàng (Encapsulation) =====

class BankAccount:
    def __init__(self, account_number, balance=0):
        self.__account_number = account_number
        self.__balance = balance

    @property
    def account_number(self):
        return self.__account_number

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Nạp {amount:,} VND thành công. Số dư: {self.__balance:,} VND")
        else:
            print("Số tiền nạp phải lớn hơn 0.")

    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            print(f"Rút {amount:,} VND thành công. Số dư: {self.__balance:,} VND")
        elif amount > self.__balance:
            print("Số dư không đủ.")
        else:
            print("Số tiền rút phải lớn hơn 0.")

    def get_balance(self):
        return self.__balance


print("=== Bài 2: Tài khoản Ngân hàng ===")
acc = BankAccount("1234567890")
print(f"Số tài khoản: {acc.account_number}")
print(f"Số dư ban đầu: {acc.get_balance():,} VND")
acc.deposit(5000000)
acc.withdraw(2000000)
acc.withdraw(10000000)
print()


# ===== Bài 3: Kế thừa (Person → Student) =====

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        print(f"Tên: {self.name}")
        print(f"Tuổi: {self.age}")


class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id

    def display_info(self):
        super().display_info()
        print(f"Mã sinh viên: {self.student_id}")

    def study(self):
        print(f"{self.name} đang học bài.")


print("=== Bài 3: Kế thừa ===")
sv = Student("Nguyễn Văn A", 20, "SV001")
sv.display_info()
sv.study()
print()


# ===== Bài 4: Phương tiện Giao thông (Kế thừa + Đa hình) =====

class Vehicle:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def display_info(self):
        print(f"Hãng: {self.brand}")
        print(f"Model: {self.model}")
        print(f"Năm: {self.year}")


class Car(Vehicle):
    def __init__(self, brand, model, year, num_doors):
        super().__init__(brand, model, year)
        self.num_doors = num_doors

    def display_info(self):
        super().display_info()
        print(f"Số cửa: {self.num_doors}")


class Bike(Vehicle):
    def __init__(self, brand, model, year, bike_type):
        super().__init__(brand, model, year)
        self.bike_type = bike_type

    def display_info(self):
        super().display_info()
        print(f"Loại: {self.bike_type}")


print("=== Bài 4: Phương tiện Giao thông ===")
car = Car("Toyota", "Camry", 2023, 4)
bike = Bike("Giant", "Escape 3", 2022, "road")

for vehicle in [car, bike]:
    vehicle.display_info()
    print()
