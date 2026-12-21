
print("CAR FAULT DIAGNOSIS EXPERT SYSTEM")

print("\nSelect your car problem:")
print("1. Car is not starting")
print("2. Battery is weak")
print("3. Engine is overheating")
print("4. Low fuel")

choice = int(input("Enter your choice (1-4): "))

if choice == 1:
    print("Fault: Possible ignition or battery problem")
    print("Solution: Check battery and ignition system")

elif choice == 2:
    print("Fault: Weak battery")
    print("Solution: Charge or replace the battery")

elif choice == 3:
    print("Fault: Engine overheating")
    print("Solution: Check coolant level")

elif choice == 4:
    print("Fault: Low fuel")
    print("Solution: Refill the fuel tank")

else:
    print("Invalid choice")

print("Diagnosis Completed")
