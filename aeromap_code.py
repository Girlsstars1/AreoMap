# A dictionary stores the demo flight information.
flights = {
    "SV123": {
        "airline": "Saudia",
        "from": "Al-Qassim",
        "to": "Shanghai",
        "from_code": "ELQ",
        "to_code": "PVG",
        "terminal": "5",
        "gate": "26",
        "boarding": "7:30 PM",
        "departure": "8:05 PM",
        "seat": "14A",
        "status": "On Time",
        "duration": "8h 30m",
        "countdown_sec": 1899
    }
}


# Function 1: Search for a flight using its number.
def search_flight(number):
    number = number.strip().upper()
    if number in flights:
        return flights[number]
    else:
        return "Flight not found"


# Function 2: Classify the crowd level.
def check_crowd(percentage):
    if percentage < 40:
        return "Green - Low"
    elif percentage < 70:
        return "Yellow - Medium"
    else:
        return "Red - High"


# Function 3: Suggest whether an alternative route is needed.
def alternative_route(percentage):
    if percentage >= 70:
        return "Alternative route available"
    else:
        return "Keep current route"


# A dictionary stores the passenger checklist.
checklist = {
    "Passport": False,
    "Boarding Pass": False,
    "ID": False,
    "Luggage": False
}


# Function 4: Update an item in the checklist.
def update_checklist(item, state=True):
    if item in checklist:
        checklist[item] = state
    return checklist


# Function 5: Display all available demo flights.
# The for loop repeats once for every flight in the dictionary.
def display_flights():
    available = []
    print("Available demo flights:")
    for flight_number, details in flights.items():
        line = f"{flight_number}: {details['from']} to {details['to']}"
        print(line)
        available.append(line)
    return available


def run_console_demo():
    print("=== AeroMap - Python Demo ===")
    display_flights()

    flight_number = input("\nEnter your flight number (example: SV123): ")
    flight = search_flight(flight_number)

    if isinstance(flight, dict):
        print("\nFlight found!")
        print("Airline:", flight["airline"])
        print("From:", flight["from"], f"({flight['from_code']})")
        print("To:", flight["to"], f"({flight['to_code']})")
        print("Terminal:", flight["terminal"])
        print("Gate:", flight["gate"])
        print("Departure:", flight["departure"])
    else:
        print(flight)

    crowd_input = input("\nEnter a sample crowd percentage (0-100): ")
    try:
        percentage = int(crowd_input)
        if 0 <= percentage <= 100:
            print("Crowd status:", check_crowd(percentage))
            print("Route advice:", alternative_route(percentage))
        else:
            print("Please enter a number from 0 to 100.")
    except ValueError:
        print("Please enter a valid whole number.")


if __name__ == "__main__":
    run_console_demo()