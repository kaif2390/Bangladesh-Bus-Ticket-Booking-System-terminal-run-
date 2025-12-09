
                seats = int(input("Enter Number of Seats to Book: "))
                admin.book_ticket(bus_number, name, phone, seats)
            except ValueError:
                print("Please enter a valid number")