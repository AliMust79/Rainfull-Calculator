# Part 1
# Ask for number of years
years= int(input("Enter the number of years: "))
total_rainfall= 0.0
total_amount= 0
total_month= 0

#outer loop for each year
for year in range(1,years+1):
    print(f"\nyear {years}")

    #Inner loop for each month
    for month in range(1,13):
        rainfall= float(input(f"Enter rainfall for month {month} (in inches): "))
        total_rainfall+= rainfall
        total_month += 1

#calculate average
average_rainfall= total_rainfall/total_month

#display results
print("\n----- rainfall Report-----")
print("Total months:", "total_months)")
print("Total rainfall:", total_rainfall, "inches")
print ("Average rainfall per month:", round(average_rainfall,2))

#Part2
# Ask for the number of books purchased
books=int(input("Enter the number of books purchased this month: "))

#Determine points earned
if books==0:
    points=0
elif books==2:
    points=5
elif books==4:
    points=15
elif books==6:
    points=30
elif books==8:
    points=60
else:
    points=0
#Display result
print("points earned:", points)

