# This program dermines the sizes of the components of a domestic solar system
print("Do You Want To Detemine The Right Sizes of the  Components of Your SoLar System?")
print("Let Us Help You:")

#get applinces specifications from the user
number_of_app = int(input("Type the number of appliances you intend to use: "))
apps_specs = []
for app in range(number_of_app):
    app_power = int(input(F"What is the rating of appliance {app + 1} in Watts?: "))
    app_operation_time = int(input(F"How many hours does appliance {app + 1} operates per day?: "))
    app_specs = [app_power, app_operation_time]
    apps_specs.append(app_specs)

#determine the daily energy demand of the household
daily_energy_demand = 0
system_power = 0
for app_spec in apps_specs:
    daily_energy_demand += app_spec[0]*app_spec[1]
    system_power += app_spec[0]

#sizing the solar pannel    
Wp = daily_energy_demand//(5*0.8)

#sizing the inverter
inverter_size = system_power*5

#sizing the charge controler
battery_voltage = int(input("What is the voltage of the battery you intend to use in  volts: "))
charge_controler_size = (1.25*system_power)//battery_voltage

#sizing the battery
doa = int(input("How many days without sunshine do you want your system to run: " ))
battery_capacity = (daily_energy_demand*doa)//(battery_voltage*0.8*0.5)

#list of system requirements
print("You need the foolwong items for your  solar system:")
print(F" A solar pannel or array of: {Wp} Watts")
print(F" An inverter of: {inverter_size} Watts")
print(F" A charge controler of: {charge_controler_size} Amps")
print(F" A battery of: {battery_capacity} Ah")

print(" You were helped by: Kalemire Haggai")