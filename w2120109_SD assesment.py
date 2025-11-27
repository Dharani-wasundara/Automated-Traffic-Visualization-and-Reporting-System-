#Author:W.A.D.Wasundara
#Date:10/12/2024
#Student ID:w2120109
#iit student ID :20240770

# Task A:Input Validation
import csv

def validate_input():
    """
    Prompts the user for a date in DD MM YYYY format, validates the input for:
    - Correct data type
    - Correct range for day, month, and year
    """
    while True:
        try:
            date = int(input("Please enter the day of the survey (DD): "))
            if 1 <= date <= 31:#to check the date range
                break
            else:
                print("Day must be between 1 and 31.")
        except ValueError:
            print("Please enter a valid integer.")#to not get the value error

    while True:
        try:
            month = int(input("Please enter the month of the survey (MM): "))
            if 1 <= month <= 12:#to check the month range
                break
            else:
                print("Month must be between 1 and 12.")
        except ValueError:
            print("Please enter a valid integer.")#to not get the value error

    while True:
        try:
            year = int(input("Please enter the year of the survey (YYYY): "))
            if 2000 <= year <= 2024:#to check the year range
                break
            else:
                print("Year must be between 2000 and 2024.")
        except ValueError:
            print("Please enter a valid integer.")#to not get the value error

    return date, month, year#to return multiple values seperatly



def days_validation(date, month, year):
    #cheking the user input dates are valid or not
    is_leap_year = (year % 4 == 0)
    if month == 2:
        if is_leap_year and date <= 29:#for the february month only in a leap year there is 29 days
            return True
        elif not is_leap_year and date <= 28:#not in other years 29 or more days for Feb
            return True
        else:
            print("Invalid date for February.")
            return False
    elif month in [4, 6, 9, 11] and date == 31:#cheking there is right amount of days for the month
        print("This month only has 30 days.")
        return False
    else:
        return True


    

def validate_continue_input():
    """Prompts the user to decide whether to load another dataset:
    - Validates "Y" or "N" input""" 
    while True:
        continue_input=input("If you want to load another dataset enter Y or N").lower()#if user gave upper case 
        if continue_input=='y':
            return True
        elif continue_input=='n':
            return False
        else:
            print("please enter y or n: ")
            

pass  # Validation logic goes here




def process_csv_data(file_path):
     """
    Processes the CSV data for the selected date and extracts:
    - Total vehicles
    - Total trucks
    - Total electric vehicles
    - Two-wheeled vehicles, and other requested metrics
    """
     try:
        with open(file_path, 'r') as csv_file:
            csv_reader = csv.reader(csv_file)
            next(csv_reader)  # Skip header line

            #setting veriable values to zero
            total_vehicles=0
            total_trucks=0
            total_electric_vehicles=0
            total_two_wheeled_vehicles=0
            total_scooter_Elm_Avenue=0
            vehicles_to_north=0
            vehicles_not_turned=0
            total_bicycle=0
            over_speed=0
            Elm_Avenue_Rabbit_Road=0
            Hanley_Highway_Westway=0
            Peak_vehicles=0
            peak_hours_henley={}
            rainy_days=[]
            rainy_hours_in_day=0

            
            for line in csv_reader:
                # Access vehicle type from the appropriate column
                total_vehicles += 1

                #lines
                vehicle_type = line[8]
                elctric_Hybrid= line[9]
                vehicles_out=line[4]
                vehicles_in=line[3]
                Road=line[0]
                must_speed=int(line[6])
                had_speed=int(line[7])
                time=line[2]
                wether=line[5]
                out_comes = []

 
                #checking the conditions
                if vehicle_type == 'Truck':
                    total_trucks += 1
                if vehicle_type== 'Bicycle' or vehicle_type=='Motorcycle' or vehicle_type=='Scooter': # Handle multiple types potentially
                    total_two_wheeled_vehicles += 1
                if elctric_Hybrid =='True':
                    total_electric_vehicles+=1
                if Road=='Elm Avenue/Rabbit Road' and vehicles_out=='N' and vehicle_type=='Buss':#checking the number of busses headed to north###
                    vehicles_to_north+=1
                if vehicles_in==vehicles_out:#checking the vehicles that not turned
                    vehicles_not_turned+=1

                #precentage of trucks
                precentage_of_trucks=round((total_trucks/total_vehicles)*100)

                #The average number Bicycles per hour
                if vehicle_type== 'Bicycle':
                    total_bicycle+=1
                    bicycle_per_hour=round(total_bicycle/24)

                #The total number of vehicles recorded as over the speed limit
                if must_speed<had_speed:
                    over_speed+=1
                    
                #The total number of vehicles recorded through only Elm Avenue/Rabbit Road junction
                if Road=='Elm Avenue/Rabbit Road':
                    Elm_Avenue_Rabbit_Road+=1
                else:
                    Hanley_Highway_Westway+=1#The total number of vehicles recorded through only Hanley Highway/Westway junction

                #The percentage of vehicles through Elm Avenue/Rabbit Road that are Scooters
                if vehicle_type=='Scooter'and Road=='Elm Avenue/Rabbit Road':
                    total_scooter_Elm_Avenue+=1
                    
                precentage_of_scooter= int(round((total_scooter_Elm_Avenue/Elm_Avenue_Rabbit_Road)*100,1))

                #The number of vehicles recorded in the peak (busiest) hour on Hanley Highway/Westway

                if Road=='Hanley Highway/Westway':
                    hour=time.split(':')[0]
                    if hour in peak_hours_henley:
                        peak_hours_henley[hour]+=1
                    else:
                        peak_hours_henley[hour]=1
                        Peak_vehicles=max(peak_hours_henley.values())

                #The time or times of the peak (busiest) traffic hour (or hours) on Hanley Highway/Westway
                        peak_hours = max(peak_hours_henley, key=peak_hours_henley.get)

                #The total number of hours of rain on the selected date.
                    if 'Heavy Rain' in wether  or 'Light Rain' in wether :
                        rainy_days.append(hour)
                        rainy_days_outcome=set(rainy_days)
                        rainy_hours_in_day=len(rainy_days_outcome)
                    
                        
                        
  
        return [file_path,total_vehicles,total_trucks,total_two_wheeled_vehicles,
                    total_electric_vehicles,vehicles_to_north,vehicles_not_turned,precentage_of_trucks,
                    bicycle_per_hour,over_speed,Elm_Avenue_Rabbit_Road,Hanley_Highway_Westway,
                    precentage_of_scooter,Peak_vehicles,peak_hours,rainy_hours_in_day

            ]
     except FileNotFoundError:
         print(f"Error: File '{file_path}' not found.We only have 15th 16th and 21st june 2024 files")
         return None


def display_outcomes(out_comes):
    """
    Displays the calculated outcomes in a clear and formatted way.
    """
    return f"""
    *************************************************************************************************************
    Welcome to the survey
    *************************************************************************************************************

    1.The selected file is: {out_comes[0]}
    2.The total number of vehicles is: {out_comes[1]}
    3.The total number of trucks are : {out_comes[2]}
    4.The total number of two wheeled vehicles are : {out_comes[3]}
    5.The total number of electric vehicles are : {out_comes[4]}
    6.The  total number of buses to north is : {out_comes[5]}
    7.Number of Vehicles that are not turned is : {out_comes[6]}
    8.The precentahe of Trucks is :  {out_comes[7]},%
    9.The average number Bicycles per hour : {out_comes[8]}
    10.The total number of vehicles recorded as over the speed limit  is : {out_comes[9]}
    11.The total number of vehicles recorded through only Elm Avenue/Rabbit Road junction is : {out_comes[10]}
    12.The total number of vehicles recorded through only Hanley Highway/Westway junction is : {out_comes[11]}
    13.The percentage of vehicles through Elm Avenue/Rabbit Road that are Scooters is : {out_comes[12]},%
    14.The number of vehicles recorded in the peak (busiest) hour on Hanley Highway/Westway is : {out_comes[13]}
    15.The most vehicles were {(out_comes[14])}:00 and {int((out_comes[14]))+1}:00 
    16.The total number of hours of rain is : {out_comes[15]}
    
    *************************************************************************************************************
    End of the survay
    *************************************************************************************************************
                    

    
    """  
def save_results_to_file(out_come_A, file_name="results.txt"):
    """
    Saves the processed outcomes to a text file and appends if the program loops.
    """
    pass
    #saving outputs to the result.txt file
    with open(file_name, 'a') as file:
        file.write(out_come_A + "\n")


#calling the functions
while True:

    #assigning the values for the date,month,year by calling validation input function
    date, month, year = validate_input()

    #calling the days validation function and checking it's true or not to exicute to the bellow
    if not days_validation(date,month,year):
        continue
    #adding 0 to the user inputs, cuz file path is defined with zero
    if 1<=date<=10:
        
        day=f"0{date}"
    if 1<=month<10:
        month=f"0{month}"

    #truning date, month, year to string and creating the file path
    file_path='traffic_data'+str(date)+str(month)+str(year)+".csv"


    #calling the posses csv function to get the outcomes(arguments)
    out_comes = process_csv_data(file_path)

    
    if out_comes:
        #calling display outcomes function and assigning those to out come A bcz we cant print function
        out_come_A = display_outcomes(out_comes)
        print(out_come_A)
        save_results_to_file(out_come_A)

    #checking if the user want another file, if wanted the program will run again but if not the program will end
    if not validate_continue_input():
        print("Exiting from the survay . Thank you!")
        break

#REFERENCES
#Dictionaries in python-(https://youtu.be/daefaLgNkw0?si=owspj8MmtHpCj-VF)
#How to add zero to the user inputs-(https://youtu.be/DB9Cq6TSTuQ?si=hD14m4_HHikplWWx)/ chagpt
#Methods to print a funtion-chagpt
#To resolve some errors- chagpt and Gemini 
# if you have been contracted to do this assignment please do not remove this line


