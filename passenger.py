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
            print(f"{seats} seat booked successfully!")
        else:
            print("Not enough seats available.")




class Passenger:
    def __init__(self, name, phone, bus):
        self.name = name
        self.phone = phone
        self.bus = bus




class Admin:
    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.buses = []
        self.passengers = []


    def login(self, username, password):
        return self.username == username and self.password == password


    def add_bus(self, number, route, seats):
        bus = Bus(number, route, seats)
        self.buses.append(bus)
        print(f"Bus {number} added to the system.")


    def show_buses(self):
        if not self.buses:
            print("No buses in the system.")
            return
        print("All Buses:")
        for bus in self.buses:
            print(f"Bus Number: {bus.number}, Route: {bus.route}, Available Seats: {bus.available_seats()}")


    def book_ticket(self, bus_number, name, phone, seats):
        for bus in self.buses:
            if bus.number == bus_number:
                if bus.available_seats() >= seats:
                    bus.book_seat(seats)
                    passenger = Passenger(name, phone, bus)
                    self.passengers.append(passenger)
                    print(f" Ticket booked for {name}. Fare: 500")
                    return
                else:
                    print("Not enough seats available.")
                    return
        print("Bus not found.")






admin = Admin("kaif","1234")


def admin_menu():
    username = input("Enter Admin Username: ")
    password = input("Enter Admin Password: ")
    if not admin.login(username, password):
        print("Wrong password and username")
        return


    print("Admin login successful.")


    while True:
        print("Admin Menu:")
        print("1. Add Bus")
        print("2. View All Buses")
        print("3. Logout")
        choice = input("Enter choice: ")


        if choice == "1":
            number = input("Enter Bus Number: ")
            route = input("Enter Route: ")
            try:
                seats = int(input("Enter Total Seats: "))
                admin.add_bus(number, route, seats)
            except ValueError:
                print("Please enter a valid number for seats.")
        elif choice == "2":
            admin.show_buses()
        elif choice == "3":
            print("Logging out successfully...")
            break
        else:
            print("Invalid choice.")




def user_menu():
    while True:
        print("User Menu:")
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
                admin.book_ticket(bus_number, name, phone, seats)
            except ValueError:
                print("Please enter a valid number")
        elif choice == "3":
            admin.show_buses()
        elif choice == "4":
            print("Exiting system...")
            break
        else:
            print("Invalid choice.")






user_menu()



