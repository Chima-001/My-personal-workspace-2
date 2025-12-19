from datetime import datetime

class Vehicle:
    def __init__(self, brand, model, license_plate, price, rented = False):
        self.brand = brand
        self.model = model
        self.license_plate = license_plate
        self.rented = rented
        self.price = price
        self.lessee_name = None
        self.rental_date = None

    def information(self):
        print(f'\nBrand: {self.brand}\nModel: \'{self.model}\'\nLicense plate: \'{self.license_plate}\'')

    def rent_vehicle(self, lessee_name, rental_date):
        self.lessee_name = lessee_name
        self.rental_date = rental_date

        if self.rented:
            return f'Sorry, the {self.brand} \'{self.model}\' is not available now.\n'
        else:
            self.rented = True
            return f'{self.brand} \'{self.model}\' with license plate \'{self.license_plate}\' has been successfully rented to {self.lessee_name} on {self.rental_date}'# at ${self.price:.2f}/day.'
        
    def return_vehicle(self, return_date):
        temp_lessee_name = self.lessee_name
        if not self.rented:
            return f'{self.brand} \'{self.model}\' with license plate \'{self.license_plate}\' is not currently rented!'
        else:
            self.rented = False
            self.lessee_name = None
            self.rental_date = None
            return f'{self.brand} \'{self.model}\' with license plate \'{self.license_plate}\' has been returned by {temp_lessee_name} on {return_date}.'

    def rental_cost(self, days):
        if self.rented:
            total_cost = days * self.price
            return total_cost
        return 0.00
    
    def is_available(self):
        if self.rented == False:
            return f'Status: {self.brand} \'{self.model}\' ({self.license_plate}) is available for rent.'
        else:
            return f'Status: {self.brand} \'{self.model}\' ({self.license_plate}) is not available.'


class Car(Vehicle):
    def __init__(self, brand, model, license_plate, price, rented, num_doors, size, transmission, insurance):
        super().__init__(brand, model, license_plate, price, rented)
        self .num_doors = num_doors
        self.size = size
        self.transmission = transmission
        self.insurance = insurance

    def rental_cost(self, days):
        self.insurance *=  days
        base_cost = super().rental_cost(days)
        if self.rented:
            total_cost = base_cost + self.insurance
            return f'Total cost of rent for {self.brand} \'{self.brand}\' for \'{days}\' days plus a ${self.insurance} insurance fee is ${total_cost:.2f}.'
        else:
            return f'{self.__class__.__name__} not rented.'
        
    def information(self):
        super().information()
        return f'Number of doors: {self.num_doors}\nSize: {self.size}\nTransmission: {self.transmission}\nPrice: ${self.price:.2f}/day\nInsurance: ${self.insurance:.2f}/day'
    
class Truck(Vehicle):
    def __init__(self, brand, model, license_plate, price, rented, cargo_capacity, num_axles, truck_type, capacity_fee):
        super().__init__(brand, model, license_plate, price, rented)
        self.cargo_capacity = cargo_capacity
        self.num_axles = num_axles
        self.truck_type = truck_type
        self.capacity_fee = capacity_fee

    def rental_cost(self, days):
        base_cost = super().rental_cost(days)
        self.capacity_fee *= days
        if self.rented:
            total_cost = base_cost + self.capacity_fee
            return f'Total cost of rent for {self.brand} \'{self.brand}\' for \'{days}\' days plus a ${self.capacity_fee} capacity fee is ${total_cost:.2f}.'
        else:
            return f'{self.__class__.__name__} not rented.'
        
    def information(self):
        super().information()
        return f'Cargo capacity: {self.cargo_capacity}\nNumber of axles: {self.num_axles}\nTruck type: {self.truck_type}\nPrice: ${self.price:.2f}/day\nCapacity fee: ${self.capacity_fee:.2f}/day'

class Motorcycle(Vehicle):
    def __init__(self, brand, model, license_plate, price, rented, engine_size, bike_type, helmet_fee, passenger_capacity, insurance):
        super().__init__(brand, model, license_plate, price, rented)
        self.engine_size = engine_size
        self.bike_type = bike_type
        self.helmet_fee = helmet_fee
        self.passenger_capacity = passenger_capacity
        self.insurance = insurance

    def rental_cost(self, days):
        base_cost = super().rental_cost(days)
        self.helmet_fee *= days
        self.insurance *= days
        if self.rented:
            total_cost = base_cost + self.helmet_fee + self.insurance
            return f'Total cost of rent for {self.brand} \'{self.brand}\' for \'{days}\' days plus a helmet fee of ${self.helmet_fee:.2f} and insurance ${self.insurance:.2f} is ${total_cost:.2f}.'
        else:
            return f'{self.__class__.__name__} not rented.'
        
    def information(self):
        super().information()
        return f'Engine size: {self.engine_size}\nBike type: {self.bike_type}\nPassenger capacity: {self.passenger_capacity}\nPrice: ${self.price:.2f}/day\nHelmet fee: ${self.helmet_fee:.2f}/day\nInsurance: ${self.insurance:.2f}/day'
    

def main():
    fleet = []

    fleet.append(Car('Toyota', 'Camry', 'ABC123', 75.30, False, 4, 'Sedan', 'Automatic', 10))
    fleet.append(Car('Honda', 'Civic', 'CAR-103', 78, False, 4, 'Sedan', 'Automatic', 7))
    fleet.append(Car('Tesla', 'Model 3', 'TES-$600B', 200, False, 4, 'SUV', 'Automatic', 12))

    fleet.append(Truck('Mack', 'MRSK-20Y', 'XYZ789', 230, False, '20 Tons', 5, 'Pickup', 11))
    fleet.append(Truck('Ford', 'F-250', 'TRK-101', 200, False, '15 Tons', 5, 'Semi', 13))
    fleet.append(Truck('Freightliner', 'Cascadia', 'FRY-898', 200, False, '23 Tons', 5, 'Pickup', 17))

    fleet.append(Motorcycle('Yamaha', 'GSX-R750', 'MCY-456', 70, False, '1000cc', 'Sport', 5, 2, 15))
    fleet.append(Motorcycle('Harley-Davidson', 'Sportster', 'MOTO-202', 50, False, '900cc', 'Cruiser', 5, 2, 15))


    while True:
        print('\n:::::::: VEHICLE RENTAL SYSTEM ::::::::')
        print('\n1. View all available vehicles\n2. Rent a vehicle\n3. Return a vehicle\n4. Calculate rental cost\n5. Exit')
        try:
            choice = int(input('\nEnter your choice (1-5): '))
        except ValueError:
            print('Invalid! Input a number from 1-5\n')
            continue


        if choice == 1:
            for i, vehicle in enumerate(fleet, 1):
                print(f'\n--- Vehicle {i} ---')
                print(vehicle.information())


        elif choice == 2:
            available = []

            for vehicle in fleet:
                if not vehicle.rented:
                    available.append(vehicle)
            for i, veh in enumerate(available, 1):
                print(f'\n--- Vehicle {i} ---')
                print(veh.information())
            
            if not available:
                print('No vehicle available for rent.')
            else:
                while True:
                    try:
                        if len(available) == 1:
                            choice_num = int(input('\nEnter vehicle number (1) or \'0\' to go back: '))
                        else:
                            choice_num = int(input(f'\nEnter vehicle number (1-{len(available)}) or \'0\' to go back: '))

                    except ValueError:
                        if len(available) == 1:
                            print('Invalid input! Select the number \'1\': ')
                        else:
                            print(f'Invalid input! Select a number from \'1-{len(available)}\' or \'0\' to go back.')
                        continue

                    if choice_num > len(available) or choice_num < 0:
                        print('Invalid! Enter a valid number.')
                    elif choice_num == 0:
                        break

                    selected = available[choice_num - 1]

                    lessee_name = input('Enter your names: ')
                    rental_date = datetime.now()

                    print(selected.rent_vehicle(lessee_name, rental_date))
                    break
                

        elif choice == 3:
            on_rent = []

            for vehicle in fleet:
                if vehicle.rented:
                    on_rent.append(vehicle)

            for i, veh in enumerate(on_rent, 1):
                print(f'\n--- Vehicle {i} ---')
                print(veh.information())

            if not on_rent:
                print('No vehicle on rent.')
            else:
                while True:
                    try:
                        if len(on_rent) == 1:
                            choice_num = int(input('\nEnter vehicle number (1) or \'0\' to go back: '))
                        else:
                            choice_num = int(input(f'\nEnter vehicle number (1-{len(on_rent)}) or \'0\' to go back: '))

                    except ValueError:
                        if len(on_rent) == 1:
                            print('Invalid input! Select the number \'1\': ')
                        else:
                            print(f'Invalid input! Select a number from \'1-{len(on_rent)}\' or \'0\' to go back.')
                        continue
                    
                    if choice_num > len(on_rent) or choice_num < 0:
                        print('Invalid! Enter a valid number.')
                        continue
                    elif choice_num == 0:
                        break

                    selected = on_rent[choice_num - 1]
                    renturn_date = datetime.now()

                    print(selected.return_vehicle(renturn_date))
                    break

            
        elif choice == 4:
            on_rent = []

            for vehicle in fleet:
                if vehicle.rented:
                    on_rent.append(vehicle)

            for i, veh in enumerate(on_rent, 1):
                print(f'\n--- Vehicle {i} ---')
                print(veh.information())
            
            if not on_rent:
                print('No vehicle on rent.')
            else:
                while True:
                    try:
                        if len(on_rent) == 1:
                            choice_num = int(input('\nEnter vehicle number (1) or \'0\' to go back: '))
                        else:
                            choice_num = int(input(f'\nEnter vehicle number (1-{len(on_rent)}) or \'0\' to go back: '))

                    except ValueError:
                        if len(on_rent) == 1:
                            print('Invalid input! Select the number \'1\': ')
                        else:
                            print(f'Invalid input! Select a number from \'1-{len(on_rent)}\' or \'0\' to go back.')
                        continue

                    if choice_num > len(on_rent):
                        print('Invalid! Enter a valid number.')
                        continue
                    elif choice_num == 0:
                        break
                    else:
                        print('Please enter a valid positive number')

                    while True:
                        try:
                            days = int(input('\nEnter number of days on rent or \'0\' to go back: '))
                        except ValueError:
                            print('Invalid input! Days must be a number.')
                            continue

                        if days < 0:
                            print('Number cannot be negative! Enter valid number of days.')
                            continue
                        elif days == 0:
                            break
                        break
                        
                    selected = on_rent[choice_num - 1]

                    print(selected.rental_cost(days))
                    break
            

        elif choice == 5:
            print('::::: THANK YOU FOR PATRONIZING US. SEE YOU AGAIN SOMETIME :::::')
            break

        
        else:
            print('Invalid number! Select from 1-5\n')


if __name__ == "__main__":
    main()
    
#print(motor1.information())
#print(motor1.rent_vehicle('John Doe', '20-12-2025'))
#print(motor1.rental_cost(5))
#print(motor1.is_available())


#print(truck1.information())
#print(truck1.rent_vehicle('John Doe', '20-12-2025'))
#print(truck1.rental_cost(5))
#print(truck1.is_available())

#print(car1.information())
#print(car1.rent_vehicle('John Doe', '20-12-2025'))
#print(car1.return_vehicle('25-12-2025'))
#print(car1.rental_cost(5))
#print(car1.is_available())