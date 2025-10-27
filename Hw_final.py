import requests
import random

# -------------------------------
#  Function 1: Random Activity
# -------------------------------
def get_random_activity():
    """
    Get a completely random activity suggestion
    API: https://bored-api.appbrewery.com/random
    """
    try:
        response = requests.get("https://bored-api.appbrewery.com/random")

        if response.status_code != 200:
            print("Error: Unable to fetch activity. Please try again later.")
            return

        data = response.json()

        activity = data.get("activity", "No activity found.")
        activity_type = data.get("type", "Unknown type")
        participants = data.get("participants", "Unknown")

        print("\nRandom Activity Suggestion:")
        print(f"Activity: {activity}")
        print(f"Type: {activity_type}")
        print(f"Participants: {participants}\n")

    except requests.exceptions.RequestException as e:
        print("Network error:", e)


# -------------------------------
#  Function 2: Activity by Type
# -------------------------------
def get_activity_by_type():
    """
    Let user choose an activity type and get a suggestion
    API: https://bored-api.appbrewery.com/filter?type={type}
    """
    try:
        activity_types = [
            "education", "recreational", "social", "diy",
            "charity", "cooking", "relaxation", "music", "busywork"
        ]

        print("\nAvailable activity types:")
        for t in activity_types:
            print(f"- {t}")

        user_type = input("\nEnter an activity type: ").lower().strip()

        if user_type not in activity_types:
            print("Invalid type. Please choose from the list above.")
            return

        url = f"https://bored-api.appbrewery.com/filter?type={user_type}"
        response = requests.get(url)

        if response.status_code != 200:
            print("Error: Unable to fetch activities. Please try again later.")
            return

        data = response.json()

        if not data:
            print(f"No activities found for type '{user_type}'.")
            return

        activity = random.choice(data)
        activity_name = activity["activity"]
        participants = activity["participants"]

        print(f"\nHere's a {user_type} activity you can try:")
        print(f"Activity: {activity_name}")
        print(f"Participants: {participants}\n")

    except requests.exceptions.RequestException as e:
        print("Network error:", e)


# -------------------------------
#  Function 3: Activity by Participants
# -------------------------------
def get_activity_by_participants():
    """
    Get activity suggestions based on number of participants
    API: https://bored-api.appbrewery.com/filter?participants={number}
    """
    try:
        num = input("How many participants? ").strip()

        if not num.isdigit() or int(num) <= 0:
            print("Please enter a valid positive number.")
            return

        num = int(num)
        url = f"https://bored-api.appbrewery.com/filter?participants={num}"
        response = requests.get(url)

        if response.status_code != 200:
            print("Error: Unable to fetch activities. Please try again later.")
            return

        data = response.json()

        if not data:
            print(f"No activities found for {num} participants.")
            return

        activity = random.choice(data)
        activity_name = activity["activity"]
        activity_type = activity["type"]

        print(f"\nHere's something you can do with {num} participant(s):")
        print(f"Activity: {activity_name}")
        print(f"Type: {activity_type}\n")

    except requests.exceptions.RequestException as e:
        print("Network error:", e)
    except ValueError:
        print("Invalid input. Please enter a number.")


# -------------------------------
#  CLI Menu
# -------------------------------
def show_menu():
    """Display the main menu"""
    print("\nBored Activity Finder")
    print("=" * 21)
    print("1. Get a random activity")
    print("2. Get activity by type")
    print("3. Get activity by participants")
    print("4. Exit")


def main():
    """Main function with menu loop"""
    print("Welcome to the Bored Activity Finder!")

    while True:
        show_menu()

        try:
            choice = input("\nChoose an option (1-4): ").strip()

            if choice == '1':
                get_random_activity()
            elif choice == '2':
                get_activity_by_type()
            elif choice == '3':
                get_activity_by_participants()
            elif choice == '4':
                print("Thanks for using Bored Activity Finder! Goodbye!")
                break
            else:
                print("Invalid choice! Please choose 1–4.")

        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break


if __name__ == "__main__":
    main()