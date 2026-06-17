# Assignment 3: World Cup 2026 Simulation

print("=== World Cup 2026 Prediction Simulator ===")

countries = ["Brazil", "Argentina", "France", "Spain", "England"]

while True:
    print("\nAvailable countries:")
    for country in countries:
        print("-", country)

    choice = input("\nEnter a country to predict as winner (or type 'exit' to quit): ")

    # break example
    if choice.lower() == "exit":
        print("Exiting the simulator...")
        break

    # continue example
    if choice.strip() == "":
        print("Country name cannot be empty!")
        continue

    # pass example
    if choice.lower() == "uganda":
        pass  # Placeholder for future logic

    if choice in countries:
        print(f"\n🏆 Congratulations! {choice} is predicted to win the 2026 World Cup!")
    else:
        print(f"\n{choice} is not in the list of available countries.")

print("Program ended.")