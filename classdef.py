from datetime import datetime

class Driver:

    status_options = ['Available', 'Out']
    filename = 'drivers.txt'

    # initialize driver object with attributes
    def __init__(self, name, license_code, phone, car) -> None:
        self.name = name
        self.license_code = license_code
        self.phone = phone
        self.car = car
        self.status = type(self).status_options[0]

    # override string representation
    def __str__(self) -> str:
        return f'Name: {self.name} | License Code: {self.license_code} | Phone: {self.phone} | Car Model: {self.car.model} | Car Plate: {self.car.plate} | Status: {self.status}'

    # add object to drivers file
    def add_to_file(self) -> None:

        driver_list = type(self).load_file()
        try:
            prev_num = driver_list[len(driver_list) - 1][0]
        except IndexError:
            prev_num = 0
        driver_dict = self.create_dict()
        driver_list.append((prev_num + 1, driver_dict))
        type(self).save_to_file(driver_list)

    # create dictionary from driver object
    def create_dict(self) -> dict[str, str]:
        return {'Name': self.name, 'License Code': self.license_code, 'Phone': self.phone, 'Car Model': self.car.model, 'Car Plate': self.car.plate, 'Status': self.status}

    # switch driver status
    def update_status(self) -> 'Driver':
        if self.status == type(self).status_options[0]:
            self.status = type(self).status_options[1]
        else:
            self.status = type(self).status_options[0]
        return self

    # load drivers list from file
    @classmethod
    def load_file(cls) -> list:
        return read_file(cls.filename)

    # print drivers list from file
    @classmethod
    def print_file(cls) -> None:

        driver_list = read_file(cls.filename)
        if not driver_list:
            print('Error - file is empty.')
            return

        print('LIST OF REGISTERED TAXI DRIVERS:')

        for driver in driver_list:
            num = driver[0]
            print(f'******** DRIVER {num} ********')
            counter = 0
            for key, value in driver[1].items():
                if counter == len(driver[1]) - 1:
                    print(f'{key}: {value}')
                else:
                    print(f'{key}: {value}', end=' | ')
                counter += 1          

    # save drivers list to file
    @classmethod
    def save_to_file(cls, driver_list) -> None:
        return write_file(cls.filename, driver_list, 1)

    # create driver object from dictionary
    @classmethod
    def create_obj(cls, driver_dict) -> 'Driver | None':
        if not driver_dict:
            print('Error - dictionary is empty')
            return None
        return cls(driver_dict['Name'], driver_dict['License Code'], driver_dict['Phone'], Car(driver_dict['Car Model'], driver_dict['Car Plate'])) 


class Car:

    # initialize car object with attributes
    def __init__(self, model, plate) -> None:
        self.model = model
        self.plate = plate


class CustomerCall:

    filename = 'calls.txt'

    # initialize call object with attributes
    def __init__(self, customer_name, pickup_address, destination) -> None:
        self.customer_name = customer_name
        self.pickup_address = pickup_address
        self.destination = destination
        self.call_time = datetime.now()

    # override string representation
    def __str__(self) -> str:
        return f'Customer Name: {self.customer_name} | Pickup Address: {self.pickup_address} | Destination: {self.destination} | Call Time: {self.call_time}'
    
    # add object to calls file
    def add_to_file(self) -> None:

        call_list = type(self).load_file()
        try:
            prev_num = call_list[len(call_list) - 1][0]
        except IndexError:
            prev_num = 0
        call_dict = self.create_dict()
        call_list.append((prev_num + 1, call_dict))
        type(self).save_to_file(call_list)
    
    # create dictionary from call object
    def create_dict(self) -> dict[str, str]:

        if isinstance(self.call_time, str):
            try:
                self.call_time = datetime.strptime(self.call_time, '%Y-%m-%d %H:%M:%S')
            except ValueError:
                print("Error: Invalid datetime format in call_time.")
                return {}
        return {'Customer Name': self.customer_name, 'Pickup Address': self.pickup_address, 'Destination': self.destination, 'Call Time': self.call_time.strftime('%Y-%m-%d %H:%M:%S')}
    
    # update call time from dictionary
    def update_time(self, call_dict) -> 'CustomerCall | None':
        if not call_dict:
            print('Error - dictionary is empty')
            return None
        self.call_time = call_dict['Call Time']
        return self
    
    # load calls list from file
    @classmethod
    def load_file(cls) -> list:
        return read_file(cls.filename)
    
    # print calls list from file
    @classmethod
    def print_file(cls) -> None:

        call_list = read_file(cls.filename)
        if not call_list:
            print('Error - file is empty.')
            return
        
        print('LIST OF CURRENT CUSTOMER CALLS:')
        for call in call_list:
            num = call[0]
            print(f'******** CALL {num} ********')

            for key, value in call[1].items():
                print(f'{key}: {value}', end=' | ')
            
            wait_time = datetime.now() - datetime.strptime(call[1]['Call Time'], '%Y-%m-%d %H:%M:%S')

            secs = round(wait_time.total_seconds())
            days = secs // 86400
            hours = (secs % 86400) // 3600
            minutes = (secs % 3600) // 60
            seconds = secs % 60

            print(f'Wait Time: {days} days, {hours:02}:{minutes:02}:{seconds:02}')

    # save calls list to file
    @classmethod
    def save_to_file(cls, call_list) -> None:
        return write_file(cls.filename, call_list, 2)
    
    # create call object from dictionary
    @classmethod
    def create_obj(cls, call_dict) -> 'CustomerCall | None':
        if not call_dict:
            print('Error - dictionary is empty')
            return None
        return cls(call_dict['Customer Name'], call_dict['Pickup Address'], call_dict['Destination']) 


class TaxiRun:

    runs = []
    filename = 'runs.txt'
    status_options = ['Pending', 'Done']

    # initialize run object with attributes
    def __init__(self, driver, call) -> None:
        self.driver = driver
        self.call = call
        self.status = type(self).status_options[0]

    # overload string representation
    def __str__(self) -> str:
        return f'DRIVER LINKED TO THIS TAXI RUN:\n{str(self.driver)}\nCUSTOMER CALL LINKED TO THIS TAXI RUN:\n{str(self.call)}\n****** TAXI RUN STATUS: {self.status}'
    
    # switch run status
    def update_status(self) -> 'TaxiRun':
        if self.status == type(self).status_options[0]:
            self.status = type(self).status_options[1]
        else:
            self.status = type(self).status_options[0]
        return self
    
    # create list from driver/call dictionaries
    def create_list(self) -> list:
        driver_dict = self.driver.create_dict()
        call_dict = self.call.create_dict()
        return [driver_dict, call_dict]

    # add object to runs file
    def add_to_file(self) -> None:

        run_list = type(self).load_file()

        try:
            prev_num = run_list[len(run_list) - 1][0]
        except IndexError:
            prev_num = 0

        run_sublist = self.create_list()
        run_sublist.insert(0, prev_num + 1)
        run_list.append(run_sublist)
        type(self).save_to_file(run_list)

    # load runs list from file
    @classmethod
    def load_file(cls) -> list:
        return read_logfile(cls.filename)

    # save runs list to file
    @classmethod
    def save_to_file(cls, run_list) -> None:
        return write_file(cls.filename, run_list, 3)


# read file and return list of tuples of int and dictionary
def read_file(filename):

    ls = []
    try:
        with open(filename, 'r') as f:
            # skip first 2 lines
            f.readline()
            f.readline()
            while True:
                # check for header and get number
                header = f.readline()
                if '********' in header:
                    dct = {}
                    num = ''
                    for char in header:
                        if char.isdigit():
                            num += char
                    num = int(num)

                    # get data from file and append to tuple 
                    for line in f:
                        if '~' in line:
                            pair = (num, dct)
                            # append tuple to list
                            ls.append(pair)
                            break
                        line = line.split(' > ')
                        line[1] = line[1][:-1] # remove new line
                        dct[line[0]] = line[1]
                else:
                    break
    except FileNotFoundError:
        print('File does not exist. Creating new one.')
        with open(filename, 'w') as f:
            pass
  
    return ls

# read file and return list of lists of int and dictionaries
def read_logfile(filename):

    ls = []
    try:
        with open(filename, 'r') as f:
            # skip first 2 lines
            f.readline()
            f.readline()

            while True:
                # check for header and get number
                header = f.readline()
                if '********' in header:
                    num = ''
                    for char in header:
                        if char.isdigit():
                            num += char
                    num = int(num)

                    driver_dct = {}
                    call_dct = {}
                    reading_driver = True

                    # get data from file and append to list
                    for line in f:
                        if '~' in line:
                            ls.append([num, driver_dct, call_dct])
                            break
                        line = line.strip().split(' || ')
                        for pair in line:
                            key_value = pair.split(' > ')
                            if len(key_value) != 2:
                                continue

                            key, value = key_value

                            if key == 'Status' and reading_driver:
                                driver_dct[key] = value
                            elif key == 'Customer Name':
                                reading_driver = False
                                call_dct[key] = value
                            elif reading_driver:
                                driver_dct[key] = value
                            else:
                                call_dct[key] = value

                else:
                    break

    except FileNotFoundError:
        print('File does not exist. Creating new one.')
        with open(filename, 'w'):
            pass

    return ls

# write list of tuples to file
def write_file(filename, ls, option):

    with open(filename, 'w') as f:
        if option == 3: # taxi run option
            f.write('LIST OF ALL TAXI RUNS:\n\n')
            # get taxi run number
            for element in ls:
                num = element[0]
                f.write(f'******** TAXI RUN {num} ********\n')
                # write run driver/call data in file
                for dct in element[1:]:
                    counter = 0
                    for key, value in dct.items():
                        if counter == len(dct) - 1:
                            f.write(f'{key} > {value}')
                        else:
                            f.write(f'{key} > {value} || ')
                        counter += 1
                    f.write('\n')
                f.write('~\n')
        else:
            if option == 1: # driver option
                f.write('LIST OF REGISTERED TAXI DRIVERS:\n\n')
            if option == 2: # customer call option
                f.write('LIST OF CURRENT CUSTOMER CALLS:\n\n')
            for element in ls:
                # get driver/call number
                num = element[0]
                if option == 1:
                    f.write(f'******** DRIVER {num} ********\n')
                else:
                    f.write(f'******** CALL {num} ********\n')
                # write driver/call data in file
                for key, value in element[1].items():
                    f.write(f'{key} > {value}\n')
                f.write('~\n')
        
