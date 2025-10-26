import requests

def get_random_activity():
    """
    Get a completely random activity suggestion
    API: https://bored-api.appbrewery.com/random
    """
    try:
        response = requests.get("https://bored-api.appbrewery.com/random")

        # Check for HTTP errors
        if response.status_code != 200:
            print("Error: Unable to fetch activity. Please try again later.")
            return

        data = response.json()

        activity = data.get("activity", "No activity found.")
        activity_type = data.get("type", "Unknown type")

        print("\nHere's something you can do:")
        print(f"Activity: {activity}")
        print(f"Type: {activity_type}\n")

    except requests.exceptions.RequestException as e:
        print("Network error:", e)

get_random_activity()