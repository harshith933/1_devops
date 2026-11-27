
vehicle = input("Enter vehicle type (Two-wheeler/Four-wheeler/Heavy): ")
hours = int(input("Enter parking hours: "))

if vehicle == "Two-wheeler":
    rate = 20
elif vehicle == "Four-wheeler":
    rate = 50
elif vehicle == "Heavy":
    rate = 100
else:
    rate = 0

fee = rate * hours

print("\n--- Parking Details ---")
print("Vehicle Type:", vehicle)
print("Parking Duration:", hours, "hours")
print("Total Parking Fee: Rs.", fee)
