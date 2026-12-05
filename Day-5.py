# 1. Rectangle
length=10
width=5
rect_area=length*width
rect_perimeter=2*(length + width)
print("Rectangle Area:",rect_area)
print("Rectangle Perimeter:",rect_perimeter)

# 2. Square
side=4
sq_area=side*side
sq_perimeter=4*side
print("Square Area:",sq_area)
print("Square Perimeter:",sq_perimeter)

# 3. Triangle
base=6
height=4
s1=6
s2=5
s3=5
tri_area=0.5*base*height
tri_perimeter=s1+s2+s3
print("Triangle Area:",tri_area)
print("Triangle Perimeter:",tri_perimeter)

# 4. Circle
pi=3.14
radius=7
circle_area=pi*radius*radius
circle_circumference=2*pi*radius
print("Circle Area:",circle_area)
print("Circle Circumference:",circle_circumference)












#Shopping Bill Calculation
product_price=float(input("Enter product price: "))
quantity=int(input("Enter quantity: "))
total_bill=product_price*quantity
print("Total Bill Amount:",total_bill)
#ATM Withdrawal
account_balance=float(input("Enter account balance: "))
withdrawal_amount=float(input("Enter withdrawal amount: "))
remaining_balance=account_balance-withdrawal_amount
print("Remaining Bank Balance:",remaining_balance)
#Student Marks Average
sub1=float(input("Enter marks for subject 1: "))
sub2=float(input("Enter marks for subject 2: "))
sub3=float(input("Enter marks for subject 3: "))
sub4=float(input("Enter marks for subject 4: "))
sub5=float(input("Enter marks for subject 5: "))
average_marks = (sub1+sub2+sub3+sub4+sub5)/5
print("Average Marks:",average_marks)
#Salary Calculation
basic_salary=float(input("Enter basic salary: "))
bonus=float(input("Enter bonus: "))
final_salary=basic_salary+bonus
print("Final Salary:", final_salary)
#Fuel Cost Calculation
distance=float(input("Enter distance: "))
mileage=float(input("Enter mileage: "))
fuel_price=float(input("Enter fuel price: "))
total_fuel_cost=(distance / mileage)*fuel_price
print("Total Fuel Cost:",total_fuel_cost)
#Chocolate Distribution
total_chocolates=int(input("Enter total chocolates: "))
total_students=int(input("Enter total students: "))
chocolates_per_student=total_chocolates//total_students
remaining_chocolates=total_chocolates%total_students
print("Chocolates per student:",chocolates_per_student)
print("Remaining chocolates:",remaining_chocolates)
#Restaurant Bill Splitting
total_bill=float(input("Enter total bill: "))
number_of_friends=int(input("Enter number of friends: "))
share_per_friend=total_bill/number_of_friends
print("Amount each friend should pay:",share_per_friend)
#Electricity Bill
units_consumed=float(input("Enter units consumed: "))
price_per_unit=float(input("Enter price per unit: "))
electricity_bill=units_consumed*price_per_unit
print("Electricity Bill:",electricity_bill)
#Discount Calculation
original_price=float(input("Enter original price: "))
discount_percentage=float(input("Enter discount percentage: "))
discount_amount=(original_price*discount_percentage)/100
final_price=original_price-discount_amount
print("Final Product Price:", final_price)
#Time Conversion
total_seconds=int(input("Enter total seconds: "))
minutes=total_seconds//60
remaining_seconds=total_seconds % 60
print("Minutes:",minutes)
print("Remaining Seconds:",remaining_seconds)
#Monthly Savings
monthly_salary=float(input("Enter monthly salary: "))
monthly_expenses=float(input("Enter monthly expenses: "))
remaining_savings=monthly_salary-monthly_expenses
print("Remaining Savings:",remaining_savings)
#Simple Interest
principal_amount=float(input("Enter principal amount: "))
interest_rate=float(input("Enter interest rate: "))
time_period=float(input("Enter time period (in years): "))
simple_interest=(principal_amount*interest_rate*time_period)/100
print("Simple Interest:",simple_interest)
#Days to Weeks Conversion
total_days=int(input("Enter total days: "))
complete_weeks=total_days//7
remaining_days=total_days%7
print("Complete Weeks:",complete_weeks)
print("Remaining Days:",remaining_days)
#Movie Ticket Booking
ticket_price=float(input("Enter ticket price: "))
number_of_tickets=int(input("Enter number of tickets: "))
total_ticket_cost=ticket_price*number_of_tickets
print("Total Ticket Cost:",total_ticket_cost)
#GST Calculation
product_price=float(input("Enter product price: "))
gst_percentage=float(input("Enter GST percentage: "))
gst_amount=(product_price*gst_percentage)/100
final_price=product_price+gst_amount
print("Final Product Price (with GST):",final_price)
#Transaction ID
transaction_id=int(input("Enter transaction ID: "))
last_two_digits=transaction_id%100
print("Last two digits:",last_two_digits)
#Bus Arrangement
total_students=int(input("Enter total students: "))
bus_capacity=int(input("Enter bus capacity: "))
buses_required=(total_students+bus_capacity-1) // bus_capacity
print("Number of buses required:",buses_required)
#Delivery Partner Earnings
number_of_deliveries=int(input("Enter number of deliveries: "))
payment_per_delivery=float(input("Enter payment per delivery: "))
total_earnings=number_of_deliveries*payment_per_delivery
print("Total Earnings:",total_earnings)
#Mobile Storage
total_storage=float(input("Enter total storage: "))
file_size=float(input("Enter file size: "))
number_of_files=int(input("Enter number of files: "))
remaining_storage=total_storage-(file_size*number_of_files)
print("Remaining Storage Space:",remaining_storage)
#Water Bottle Distribution
total_bottles=int(input("Enter total bottles: "))
number_of_people=int(input("Enter total people: "))
bottles_per_person=total_bottles//number_of_people
remaining_bottles=total_bottles%number_of_people
print("Bottles per person:",bottles_per_person)
print("Remaining bottles:",remaining_bottles)
