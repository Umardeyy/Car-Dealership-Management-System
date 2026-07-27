class Car:
    def __init__(self, car_id, brand, model, year, price):
        self.car_id = car_id
        self.brand = brand
        self.model = model
        self.year = year
        self.price = price
        self.available = True

    def display(self):
        status = "Available" if self.available else "Sold"
        print(f"ID: {self.car_id}")
        print(f"Car: {self.brand} {self.model}")
        print(f"Year: {self.year}")
        print(f"Price: ${self.price}")
        print(f"Status: {status}")
        print("-" * 30)


class Dealership:
    def __init__(self):
        self.inventory = []

    def add_car(self):
        car_id = input("Enter Car ID: ")
        brand = input("Brand: ")
        model = input("Model: ")
        year = input("Year: ")
        price = float(input("Price: "))

        car = Car(car_id, brand, model, year, price)
        self.inventory.append(car)

        print("\nCar added successfully!\n")

    def view_inventory(self):
        if not self.inventory:
            print("Inventory is empty.\n")
            return

        print("\n----- Inventory -----")
        for car in self.inventory:
            car.display()

    def search_car(self):
        search = input("Enter Car ID: ")

        for car in self.inventory:
            if car.car_id == search:
                car.display()
                return

        print("Car not found.\n")

    def sell_car(self):
        search = input("Enter Car ID to sell: ")

        for car in self.inventory:
            if car.car_id == search:
                if car.available:
                    car.available = False
                    print("Car sold successfully!\n")
                else:
                    print("Car already sold.\n")
                return

        print("Car not found.\n")

    def remove_car(self):
        search = input("Enter Car ID to remove: ")

        for car in self.inventory:
            if car.car_id == search:
                self.inventory.remove(car)
                print("Car removed successfully!\n")
                return

        print("Car not found.\n")


def menu():
    dealership = Dealership()

    while True:
        print("\n===== Car Dealership Management System =====")
        print("1. Add Car")
        print("2. View Inventory")
        print("3. Search Car")
        print("4. Sell Car")
        print("5. Remove Car")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            dealership.add_car()

        elif choice == "2":
            dealership.view_inventory()

        elif choice == "3":
            dealership.search_car()

        elif choice == "4":
            dealership.sell_car()

        elif choice == "5":
            dealership.remove_car()

        elif choice == "6":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    menu()
