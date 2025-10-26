import requests
import random  

def get_activity_by_type():
    """
    Let user choose an activity type and get a suggestion
    
    API: https://bored-api.appbrewery.com/filter?type={type}
    """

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

    try:
        url = f"https://bored-api.appbrewery.com/filter?type={user_type}"
        response = requests.get(url)

        if response.status_code != 200:
            print("Error: Unable to fetch activities. Please try again later.")
            return

        data = response.json()

        if not data:
            print("No activities found for that type.")
            return

        activity = random.choice(data)
        activity_name = activity["activity"]
        participants = activity["participants"]

        print(f"\nHere's a {user_type} activity you can try:")
        print(f"Activity: {activity_name}")
        print(f"Participants: {participants}\n")

    except requests.exceptions.RequestException as e:
        print("Network error:", e)


# test it
get_activity_by_type()