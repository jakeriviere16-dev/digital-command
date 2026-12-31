from datetime import datetime

print("=== DIGITAL COMMAND JOURNAL ===")

entry = input("What did you accomplish today? ")

with open("mission_log.txt", "a") as file:
    file.write(f"\n{datetime.now()}: {entry}")

print("\nMission recorded successfully.")

print("\nYOUR PREVIOUS MISSIONS:")

with open("mission_log.txt", "r") as file:
    print(file.read())
0

