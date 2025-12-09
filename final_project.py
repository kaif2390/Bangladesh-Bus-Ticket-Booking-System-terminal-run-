
class Bus:
    def __init__(self, number, route, total_seats):
        self.number = number
        self.route = route
        self.total_seats = total_seats
        self.booked_seats = 0

    def available_seats(self):
        return self.total_seats - self.booked_seats

    def book_seat(self, seats):
        if self.available_seats() >= seats:
            self.booked_seats += seats
            print(f"{seats} seats booked successfully")
            return True
        else:
            print("Not enough seats available.")
            return False



class Passenger:
    def __init__(self, name, phone, bus):
        self.name = name
        self.phone = phone
        self.bus = bus



class Admin:
    def __init__(self, username, password):
        self.username = username
        self.password = password

    def login(self, username, password):
        return self.username == username and self.password == password



class BusSystem:
    def __init__(self):
        self.buses = []
        self.passengers = []

    def add_bus(self, number, route, seats):
        bus = Bus(number, route, seats)
        self.buses.append(bus)
        print(f"Bus {number} added to the system.")

    def show_buses(self):
        if not self.buses:
            print("No buses available.")
            return
        print("All Buses:")
        for bus in self.buses:
            print(f"Bus Number: {bus.number}, Route: {bus.route}, Available Seats: {bus.available_seats()}")

    def book_ticket(self, bus_number, name, phone, seats):
        for bus in self.buses:
            if bus.number == bus_number:
                if bus.book_seat(seats):
                    passenger = Passenger(name, phone, bus)
                    self.passengers.append(passenger)
                    print(f"Ticket booked for {name}. Fare:{seats * 500}")
                return
        print("Bus not found.")



admin_user = Admin("kaif", "1234")
bus_system = BusSystem()



def admin_menu():
    username = input("Enter Admin Username: ")
    password = input("Enter Admin Password: ")
    if not admin_user.login(username, password):
        print("Wrong username or password.")
        return

    print("Admin login successful.")

    while True:
        print(" Admin Menu ")
        print("1. Add Bus")
        print("2. View All Buses")
        print("3. Logout")
        choice = input("Enter choice: ")

        if choice == "1":
            number = input("Enter Bus Number: ")
            route = input("Enter Route: ")
            
            seats = int(input("Enter Total Seats: "))
            bus_system.add_bus(number, route, seats)
            
        elif choice == "2":
            bus_system.show_buses()
        elif choice == "3":
            print("Logging out successfully...")
            break
        else:
            print("Invalid choice. Try again.")



def user_menu():
    while True:
        print("User Menu")
        print("1. Admin Login")
        print("2. Book Ticket")
        print("3. View Buses")
        print("4. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            admin_menu()
        elif choice == "2":
            bus_number = input("Enter Bus Number: ")
            name = input("Enter Passenger Name: ")
            phone = input("Enter Passenger Phone: ")
            try:
                seats = int(input("Enter Number of Seats to Book: "))
                if seats <= 0:
                    print("Please enter a positive number of seats.")
                    continue
                bus_system.book_ticket(bus_number, name, phone, seats)
            except ValueError:
                print("Please enter a valid number.")
        elif choice == "3":
            bus_system.show_buses()
        elif choice == "4":
            print("Exiting system...")
            break
        else:
            print("Invalid choice. Try again.")

user_menu()
