class Transport:
    def __init__(self, name, route, fare, booking_list=[]):
        self.name = name
        self.route = route
        self.fare = fare
        self.list_of_booking = booking_list
    
    def book_trip(self):
        book_trip_dict = {

            'Route': self.route,
            'Fare': self.fare
        }
        self.list_of_booking.append(book_trip_dict)
        print('\nBooking...',
              '\nTrip successfully booked!')
    
    def calculate_fare(self):
        pass

class Bus(Transport):
    def __init__(self, name, route, fare, seat_number):
        super().__init__(name, route, fare)
        self.seat_number = seat_number

    def book_trip(self):
        super().book_trip()
        bus_book_trip_dict = {
            'Seat Number':self.seat_number
        }
        self.list_of_booking.append(bus_book_trip_dict)

    
    def calculate_fare(self):
        super().calculate_fare()
        print('\n===== TRIP DETAILS =====',
              '\n\nTransport Type: Bus',
              f'\nPassenger: {self.name}',
              f'\nRoute: {self.route}',
              f'\nSeat Number: {self.seat_number}',
              f'\nTotal Fare: PHP {self.fare}')
        
class Taxi(Transport):
    def __init__(self, name, route, fare, distance_traveled):
        super().__init__(name, route, fare)
        self.distance_traveled = distance_traveled
    
    def book_trip(self):
        super().book_trip()
        taxi_book_trip_dict = {
            'Distance Traveled':self.distance_traveled
        }
        self.list_of_booking.append(taxi_book_trip_dict)
        
    def calculate_fare(self):
        total_fare = self.fare * self.distance_traveled
        print('\n===== TRIP DETAILS =====',
              '\n\nTransportation Type: Taxi',
              f'\nPassenger: {self.name}',
              f'\nRoute: {self.route}',
              f'\nTotal Fare: PHP {total_fare}')
        
class Motorcycle(Transport):
    def __init__(self, name, route, fare, helmet_availablity_status):
        super().__init__(name, route, fare)
        self.helmet_status = helmet_availablity_status

    def book_trip(self):
        super().book_trip()
        motorcycle_book_trip_dict = {
            'Helmet Availability':self.helmet_status,
            'Safety Fee':20
        }
        self.list_of_booking.append(motorcycle_book_trip_dict)
    
    def calculate_fare(self):
        super().calculate_fare()
        total_motor_fare = self.fare + 20
        print('\n===== TRIP DETAILS =====',
              '\n\nTransport Type: Motorcycle',
              f'\nPassenger: {self.name}',
              f'\nRoute: {self.route}',
              f'\nSafety Fee: 20',
              f'\nTotal Fare: PHP {total_motor_fare}')



    



    











#main program
book_trip_list = []
print('===== SMART TRANSPORT BOOKING SYSTEM =====')

print('\nChoose Transportation Type:',
      '\n1. Bus',
      '\n2. Taxi',
      '\n3. Motorcycle Ride',
      '\n4. Exit')

while True:
    choose = input('Choose: ')
    if choose == '1':
        print('===== BUS BOOKING =====')
        bus_passenger_name = input('\nPassenger Name: ')
        bus_passenger_route = input('Route: ')
        bus_passenger_base_fare = int(input('Base Fare: '))
        bus_passenger_seat_number = input('Seat Number: ')
        
        bus = Bus(bus_passenger_name, bus_passenger_route, bus_passenger_base_fare, bus_passenger_seat_number)
        bus.book_trip()
        bus.calculate_fare()
    
    elif choose == '2':
        taxi_passenger_name = input('Passenger Name: ')
        taxi_passenger_route = input('Route: ')
        taxi_base_fare = int(input('Base Fare: '))
        taxi_distance_traveled = int(input('Distance Traveled (km): '))
        
        taxi = Taxi(taxi_passenger_name, taxi_passenger_route, taxi_base_fare, taxi_distance_traveled)
        taxi.book_trip()
        taxi.calculate_fare()
        
    
    elif choose == '3':
        motorcycle_passenger_name = input('Passenger Name: ')
        motorcycle_route = input('Route: ')
        motocycle_base_fare = int(input('Base Fare: '))
        motorcycle_helmet_availability = input('Helmet Available: ')

        motorcycle = Motorcycle(motorcycle_passenger_name, motorcycle_route, motocycle_base_fare, motorcycle_helmet_availability)
        motorcycle.book_trip()
        motorcycle.calculate_fare()
    
    elif choose == '4':
        print('Exiting System....')
        break  
    
    else:
        print('Invalid Choice please try again!')