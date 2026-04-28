print(" Transportation Time Calculator ")

# Available transport speeds (km/h)
transport = {
    "car": 60,
    "bus": 40,
    "train": 100,
    "bicycle": 15,
    "walking": 5
}

# Show options
print("\nAvailable transport modes:")
for mode in transport:
    print("-", mode)

# User input
choice = input("\nChoose your transport: ").lower()
distance = float(input("Enter distance in km: "))

# Check if choice is valid
if choice in transport:
    speed = transport[choice]
    time = distance / speed

    print(f"\nUsing {choice}, it will take approximately {round(time, 2)} hours.")
else:
    print("\nInvalid transport choice. Please try again.")