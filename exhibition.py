import time

print(" ADVANCED TRANSPORTATION SYSTEM ")
print("Welcome! This program helps you plan your travel.\n")

# Transport data (speed in km/h, cost per km)
transport_data = {
    "car": {"speed": 60, "cost": 0.5},
    "bus": {"speed": 40, "cost": 0.2},
    "train": {"speed": 100, "cost": 0.3},
    "bicycle": {"speed": 15, "cost": 0.0},
    "walking": {"speed": 5, "cost": 0.0},
    "plane": {"speed": 800, "cost": 1.0}
}


def show_menu():
    print("\n📋 MENU")
    print("1. View transport options")
    print("2. Calculate travel time")
    print("3. Calculate travel cost")
    print("4. Compare all transport methods")
    print("5. Exit")


def show_transport():
    print("\n Available Transport Methods:")
    for t in transport_data:
        print(f"- {t.capitalize()} (Speed: {transport_data[t]['speed']} km/h, Cost/km: ${transport_data[t]['cost']})")


def calculate_time():
    choice = input("\nEnter transport type: ").lower()
    if choice not in transport_data:
        print("❌ Invalid choice!")
        return

    distance = float(input("Enter distance (km): "))
    speed = transport_data[choice]["speed"]
    time_needed = distance / speed

    print(f"\n Travel time by {choice}: {round(time_needed, 2)} hours")


def calculate_cost():
    choice = input("\nEnter transport type: ").lower()
    if choice not in transport_data:
        print("❌ Invalid choice!")
        return

    distance = float(input("Enter distance (km): "))
    cost = transport_data[choice]["cost"]
    total_cost = distance * cost

    print(f"\n Travel cost by {choice}: ${round(total_cost, 2)}")


def compare_transport():
    distance = float(input("\nEnter distance (km) to compare: "))
    print("\n Comparison:\n")

    for t in transport_data:
        speed = transport_data[t]["speed"]
        cost = transport_data[t]["cost"]

        time_needed = distance / speed
        total_cost = distance * cost

        print(f"{t.capitalize()}:")
        print(f"  Time: {round(time_needed, 2)} hours")
        print(f"  Cost: ${round(total_cost, 2)}\n")


def loading():
    print("\nProcessing", end="")
    for _ in range(3):
        print(".", end="")
        time.sleep(0.5)
    print("\n")


# Main program loop
while True:
    show_menu()
    choice = input("\nEnter your choice (1-5): ")

    if choice == "1":
        loading()
        show_transport()

    elif choice == "2":
        loading()
        calculate_time()

    elif choice == "3":
        loading()
        calculate_cost()

    elif choice == "4":
        loading()
        compare_transport()

    elif choice == "5":
        print("\n Thank you for using the Transportation System. Goodbye!")
        break

    else:
        print("❌ Invalid menu choice! Please try again.")