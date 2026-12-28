from operation import *

while True:

    print("\nSMART AGRICULTURE IoT SYSTEM")
    print("1. Insert Sensor Reading")
    print("2. Display All Readings")
    print("3. Update Moisture Level")
    print("4. Delete Sensor Reading")
    print("5. Display Low Moisture Readings")
    print("6. Exit")

    choice = int(input("Enter Your Choice : "))

    if choice == 1:
        insert_data()

    elif choice == 2:
        display_data()

    elif choice == 3:
        update_data()

    elif choice == 4:
        delete_data()

    elif choice == 5:
        low_moisture()

    elif choice == 6:
        print("Program Exited")
        break

    else:
        print("Invalid Choice")