# import modules and classes
from classdef import Driver, Car, CustomerCall, TaxiRun

# main function to run the application
def main():
    # define profiles and menu options
    profiles = {'Driver': '1', 'Customer': '2', 'Admin': '3'}
    driv_opts = ['1', 'E'] # driver options
    cust_opts = ['1', 'E'] # customer options
    adm_opts = ['1', '2', '3', '4', 'E'] # admin options

    print(f'{70 * '-'}\n| ------- WELCOME TO TAXIPY: YOUR FAVOURITE TAXI CALL SERVICE ------ |\n{70 * '-'}')

    while True:
        profile = get_profile(profiles)

        # Check for profile and call corresponsing menu
        if profile == profiles['Driver']:
            driv_opt = driver_menu(driv_opts)
            if driv_opt == driv_opts[0]:
                register_driver()
            elif not exit_menu(driv_opt):
                break

        elif profile == profiles['Customer']:
            cust_opt = customer_menu(cust_opts)
            if cust_opt == cust_opts[0]:
                log_call()
            elif not exit_menu(cust_opt):
                break

        elif profile == profiles['Admin']:
            adm_opt = admin_menu(adm_opts)
            if adm_opt == adm_opts[0]:
                Driver.print_file()
            elif adm_opt == adm_opts[1]:
                CustomerCall.print_file()
            elif adm_opt == adm_opts[2]:
                assign_taxi()
            elif adm_opt == adm_opts[3]:
                complete_run()
            elif not exit_menu(adm_opt):
                break

        else:
            # Check for pending runs and ask to record all runs
            for run in TaxiRun.runs:
                if run.status == TaxiRun.status_options[0]:
                    print('You still have active taxi runs. Automatic completion of all remaining runs...')
                    complete_all()
                    break

            if TaxiRun.runs:
                run_history = input('Would you like to record all completed taxi runs? (YES/NO): ')
                while True:
                    if run_history.upper() == 'YES':
                        record_runs()
                        break
                    elif run_history.upper() == 'NO':
                        break
                    else:
                        print('Please enter "YES" or "NO"')
            
            print('Exiting the program...')
            break


# prompts user for profile type
def get_profile(options):

    max_attempts = 3
    attempts = 0

    while attempts < max_attempts:
        # get user input and check if valid
        choice = input('*** Select your profile: \n 1. Driver (Enter "1")\n 2. Customer (Enter "2")\n 3. Admin (Enter "3")\n - Enter "E" to exit\n')
        if choice in options.values() or choice.upper() == 'E':
            return choice.upper()
        else:
            print('Error - Please enter a valid input.')
            attempts += 1
    
    print('You exceeded the attempt limit.')

# shows driver menu and returns option
def driver_menu(options):

    max_attempts = 3
    attempts = 0

    while attempts < max_attempts:
        # get driver input and check if valid
        choice = input('*** Select an option\n 1. Register as a driver (Enter "1")\n - Enter "E" to exit\n')
        if choice.upper() in options:
            return choice.upper()
        else:
            print('Error - Please enter a valid input.')
            attempts += 1
    
    print('You exceeded the attempt limit.')

# shows customer menu and returns option
def customer_menu(options):

    max_attempts = 3
    attempts = 0

    while attempts < max_attempts:
        # get customer input and check if valid
        choice = input('*** Select an option\n 1. Request a taxi (Enter "1")\n - Enter "E" to exit\n')
        if choice.upper() in options:
            return choice.upper()
        else:
            print('Error - Please enter a valid input.')
            attempts += 1

    print('You exceeded the attempt limit.')

# shows admin menu and returns option
def admin_menu(options):

    max_attempts = 3
    attempts = 0

    while attempts < max_attempts:
        # get admin input and check if valid
        choice = input('*** Select an option\n 1. List all registered taxi drivers (Enter "1")\n 2. List all current customer calls (Enter "2")\n 3. Assign taxi driver to a customer (Enter "3")\n 4. Complete taxi run (Enter "4")\n - Enter "E" to exit\n')
        if choice.upper() in options:
            return choice.upper()
        else:
            print('Error - Please enter a valid input.')
            attempts += 1

    print('You exceeded the attempt limit.')

# exit to go back to menu
def exit_menu(option):
    if str(option).upper() == 'E':
        print('exiting...')
        return True
    else:
        return False

# get input and register new taxi driver
def register_driver():

    print('Please enter the following information:')
    
    # get driver input and check if valid
    name = license_code = phone = model = plate = ''
    while not all([name, license_code, phone, model, plate]):
        if not name:
            name = input('Name: ').strip()
        if not license_code:
            license_code = input('Driving License: ').strip()
        if not phone:
            phone = input('Phone: ').strip()
        if not model:
            model = input('Car Model: ').strip()
        if not plate:
            plate = input('Plate Number: ').strip()
        
        if not all([name, license_code, phone, model, plate]):
            print('Error - All fields are required. Please try again.')
            continue

        try:
            # create driver object and save to drivers file
            driver = Driver(name, license_code, phone, Car(model, plate))
            driver.add_to_file()
            print('Successfully Registered!')
            break
        except Exception as ex:
            print(f'Error - Unable to register driver: {ex}')

# get input and log new customer call
def log_call():

    print('Please enter the following information:')

    # get customer input and check if valid
    while True:
        customer_name = input('Name: ').strip()
        pickup_address = input('Pickup Address: ').strip()
        destination = input('Destination: ').strip()

        if not all([customer_name, pickup_address, destination]):
            print('Error - Please enter all required fields.')
            continue

        try:
            # create customer call object and save to calls file
            call = CustomerCall(customer_name, pickup_address, destination)
            call.add_to_file()
            print('Successful Call Log!')
            break
        except Exception as ex:
            print(f'Error - Unable to log customer call: {ex}')
            continue

# assign taxi driver to customer call
def assign_taxi():

    # read drivers file and get list of drivers
    driver_list = Driver.load_file()
    if not driver_list:
        print('Error - driver file is empty.')
        return

    # get available driver and create object
    driver_obj = None
    for driver in driver_list:
        if driver[1]['Status'] == Driver.status_options[0]:
            driver_obj = Driver.create_obj(driver[1])
            break
    if driver_obj == None:
        print("No available drivers.")
        return

    # read calls file and get list of calls
    call_list = CustomerCall.load_file()
    if not call_list:
        print("Error - customer call file empty.")
        return

    # get first (earliest) call and create object
    selected_call = call_list[0]
    call_obj = None
    call_obj = CustomerCall.create_obj(selected_call[1])
    if call_obj == None:
        print('Error - unable to create call object')
        return
    call_obj.update_time(selected_call[1])

    try:
        # create taxi run object and add to runs list
        run_obj = TaxiRun(driver_obj, call_obj)
        TaxiRun.runs.append(run_obj)
    except Exception as ex:
        print(f'Error - Unable to create taxi run: {ex}')

    # change driver status to 'Out'
    driver_obj.update_status()

    try:
        # update driver objects and save to file
        driver_dict = driver_obj.create_dict()
        for driver in driver_list:
            driver_dict_copy = {}
            for key, value in driver_dict.items():
                if key != 'Status':
                    driver_dict_copy[key] = value
            driver_copy = {}
            for key, value in driver[1].items():
                if key != 'Status':
                    driver_copy[key] = value
            if driver_copy == driver_dict_copy:
                driver[1]['Status'] = driver_dict['Status']
    except KeyError:
        print('Error - missing key in driver data')
        return
    Driver.save_to_file(driver_list)

    # remove assigned call from calls file
    call_list.remove(selected_call)
    call_list_copy = []
    num = 1
    for call in call_list:
        tuple_copy = (num, call[1])
        call_list_copy.append(tuple_copy)
        num += 1
    call_list = call_list_copy
    CustomerCall.save_to_file(call_list)

    print('**** Taxi driver successfully assigned to customer call! ****')
    print(run_obj)

# free taxi driver to complete selected taxi run
def complete_run():
    
    # get number of runs
    run_count = len(TaxiRun.runs)
    if run_count == 0:
        print("No runs found.")
        return
    print(f'There are currently {run_count} runs. Which driver do you want to free? ')
    
    i = 0
    for run in TaxiRun.runs:
        print(f'** RUN {i + 1} ** Driver Name: {run.driver.name} - Driver License: {run.driver.license_code}')
        i += 1
    
    try:
        # get user input and check if valid
        index = int(input('Enter the run number for the driver you want to free: '))
        if index <=0 or index > run_count:
            print('Error - Invalid run number')
            return
    except ValueError:
        print('Error - Invalid input')
        return

    # update driver and run statuses
    selected_run = TaxiRun.runs[index - 1]
    driver_free = selected_run.driver
    driver_free.update_status()
    selected_run.update_status()
    
    # load drivers file and save updated list
    driver_list = Driver.load_file()
    if not driver_list:
        print('Error - driver file is empty')
        return
    driver_found = False
    for driver in driver_list:
        if driver[1]['Name'] == driver_free.name and driver[1]['License Code'] == driver_free.license_code:
            driver[1]['Status'] = driver_free.status
            driver_found = True
            break
    if not driver_found:
        print('Error - driver not found')
    Driver.save_to_file(driver_list)

    # check for remaining active runs
    pending_runs = 0
    for run in TaxiRun.runs:
        if run.status != TaxiRun.status_options[1]:
            pending_runs += 1
    
    print('The taxi run has been completed successfully.')
    print(f'You still have {pending_runs} more runs to complete.')

# complete all active taxi runs
def complete_all():

    driver_list = Driver.load_file()
    if not driver_list:
        print('Error - driver file is empty')
        return
    
    # update status for runs and drivers
    for run in TaxiRun.runs:
        run.driver.update_status()
        run.update_status()

        # find driver to update status
        for driver in driver_list:
            if (driver[1]['Name'] == run.driver.name and driver[1]['License Code'] == run.driver.license_code):
                driver[1]['Status'] = run.driver.status
                break

    Driver.save_to_file(driver_list)
    print('All taxi runs have been completed successfully.')

# save all active runs in file log
def record_runs():

    # add each run to runs file
    for run in TaxiRun.runs:
        run.add_to_file()

    print('All taxi runs have been recorded.')


if __name__ == '__main__':
    main()

