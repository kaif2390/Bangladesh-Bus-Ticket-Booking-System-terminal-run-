class Bus:
    def __init__(self, number, route, total_seat):
        self.number = number
        self.route = route
        self.total_seat = total_seat
        self.booked_seat = 0

    def available_seats(self):
        return self.total_seat - self.booked_seat

    def book_seat(self, seat):
        if self.available_seats() >= seat:
            self.booked_seat += seat
            print(f"{seat} Ticket booked successfully.")
        else:
            print("Booking not possible.")

class Passenger:
    def __init__(self, name, phone, bus):
        self.name = name
        self.phone = phone
        self.bus = bus

class BusSystem:
    def __init__(self):
        self.buses = []
        self.passengers = []

    def add_bus(self, bus):
        self.buses.append(bus)

    def book_ticket(self, bus_number, name, phone, seat):
        for bus in self.buses:
            if bus.number == bus_number:
                if bus.available_seats() >= seat:
                    bus.book_seat(seat)
                    passenger = Passenger(name, phone, bus)
                    self.passengers.append(passenger)
                    print(f"Ticket booked for {name}. Fare:{seat * 500}")
                    return
                else:
                    print("Booking Not Possible ")
                    return
        print("No Bus Found")

    def show_buses(self):
        if not self.buses:
            print("No buses in the system.")
            return
        print("All Buses:")
        for bus in self.buses:
            print(f"Bus Number: {bus.number}, Route: {bus.route}, Available Seats: {bus.available_seats()}")

class Admin:
    def __init__(self, username, password):
        self.username = username
        self.password = password

    def login(self, username, password):
        if username == self.username and password == self.password:
            return True
        else:
            return False

def admin_menu(admin, bus_system):
    username = input("Enter The Username: ")
    password = input("Enter The Password: ")

    if not admin.login(username, password):
        print("Wrong username or password")
        return
    else:
        print("Admin Login Successful")

    while True:
        print("Admin Menu")
        print("1 : Add Bus")
        print("2 : View All Buses")
        print("3 : Logout")
    
        choice = int(input("Enter Your Choice: "))

        if choice == 1:
            number = input("Enter Bus number: ")
            route = input("Enter Bus route: ")
            seats = int(input("Enter total seats: "))
            bus = Bus(number, route, seats)
            bus_system.add_bus(bus)
            print("Bus added successfully.")

        elif choice == 2:
            bus_system.show_buses()

        elif choice == 3:
            print("Logout ")
            break

        else:
            print("Enter a valid Choice ")

def user_menu(bus_system, admin):
    while True:
        print("User Menu")
        print("1 : Admin Login")
        print("2 : Book Ticket")
        print("3 : View All Buses")
        print("4 : Exit")

        choice = int(input("Enter your Choice: "))

        if choice == 1:
            admin_menu(admin, bus_system)

        elif choice == 2:
            bus_number = input("Enter Bus Number: ")
            name = input("Enter your Name: ")
            phone = input("Enter your Phone: ")
            try:
                seats = int(input("Enter Number of Seats to Book: "))
                if seats <= 0:
                    print("Please enter a positive number of seats.")
                    continue
                bus_system.book_ticket(bus_number, name, phone, seats)
            except ValueError:
                print("Please enter a valid number.")

        elif choice == 3:
            bus_system.show_buses()

        elif choice == 4:
            print("Exit ")
            break

        else:
            print("Enter Valid Choice ")

bus_system = BusSystem()
admin = Admin("kaif", "1234")
user_menu(bus_system, admin)
