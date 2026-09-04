# Name: Juan Lizarraga
# Period: AM
# Dinseyland Trip Budget Calculator

print("Welcome to the Disneyland Trip Calulator! ")

print("I'm going to ask you questions about your Disneyland trip. ")
print("Then I'll calculate how much your trip will cost! ")

# Gathering info
name = input("What is your name? ")
number_of_people = int(input("How many people are going on the trip? "))
number_of_days = int(input("How many days will you be at Disneyland for? "))
number_of_nights = int(input("How many nights will you spending at a hotel? "))

#Calculating Section

# Park Hopper Ticket Cost
park_hopper_price = float(input("What is the price of your Park Hopper ticket per person? "))
total_ticket_cost = number_of_people * park_hopper_price

# Food Cost
food_cost_per_person = float(input("How much will ONE person spend on food each day? "))
total_food_cost = number_of_people * food_cost_per_person * number_of_days

# Souvenir Cost
souvenir_cost_per_person = float(input("How much will ONE person spend on souvenirs? "))
total_souvenir_cost = number_of_people * souvenir_cost_per_person

# Hotel Cost
hotel_room_price_per_night = float(input("How much is your hotel room per night? "))
hotel_cost = hotel_room_price_per_night * number_of_nights
total_hotel_cost = hotel_cost * number_of_people

# Driving to Disneyland 
miles_away = float(input("How many miles away is Disneyland from your home? "))
one_way_distance = miles_away * 2
vehicle_mpg = float(input("How many miles per gallon does your car get? "))

# Round-Trip distance
round_trip_distance = one_way_distance * 2

# Todays gas price
gas_price = float(input("What is today's price of gas per gallon? "))

# Gallons of gas needed
gallons_needed = round_trip_distance / vehicle_mpg

# Total gas cost
total_gas_cost = gallons_needed * gas_price

# Disneyland Parking
parking_per_day = float(input("How much is the parking at Disneyland per day? "))
total_parking_cost = parking_per_day * number_of_days

# Final Trip Cost
final_trip_cost = total_ticket_cost + total_food_cost + total_souvenir_cost + total_hotel_cost + total_gas_cost + total_parking_cost
# Final Trip cost per person
cost_per_person = final_trip_cost / number_of_people
cost_per_day = final_trip_cost / number_of_days

# Trip Budget
trip_budget = float(input("How much money does your group have available for the Disneyland trip? "))
budget_difference = trip_budget - final_trip_cost

# Prints of the results
print("--------- Disneyland Trip Report! --------- ")

print("Traveler: ", name) 

print("People Going: ", number_of_people)
print("Days at Park: ", number_of_days)
print("Nights Hotel: ", number_of_nights)

print("--------- Park Hopper Tickets ---------" )

print("Park Hopper Ticket Price: $", park_hopper_price)
print("Total Ticket Cost: $", total_ticket_cost)

print("--------- Food and Souvenirs --------- ")

print("Total Food Cost: $", total_food_cost)
print("Total Souvenir Cost: $", total_souvenir_cost)

print("--------- Hotel --------- ")

print("Total Hotel Cost: $", total_hotel_cost)

print("--------- Driving --------- ")

print("One Way Distance: ", one_way_distance, "miles")
print("Round Trip Distance: ", round_trip_distance, "miles")

print("Vehicle MPG: ", vehicle_mpg)
print("Gallons Needed: ", gallons_needed, "gallons")
print("Total Gas Cost: $", total_gas_cost)

print("--------- Trip Total --------- ")

print("Final Trip Cost: $", final_trip_cost)

print("Cost Per Person: $", cost_per_person)
print("Cost Per Day: $", cost_per_day)

print("--------- Budget --------- ")

print("Trip Budget: $", trip_budget)
print("Budget Difference: $", budget_difference)

print("Have a magical trip in the happiest place on earth! ")