# ==========================================
# كود التطبيق الأساسي (منطق المشروع بلغة Python)
# ==========================================

# Flight Database - Prince Naif Airport (Al-Qassim)
flights = {
    "SV123": {
        "airline": "Saudia",
        "from": "Al-Qassim",
        "to": "Riyadh",
        "from_code": "ELQ",
        "to_code": "RUH",
        "airport": "Prince Naif Airport - Al-Qassim",
        "terminal": "1",
        "gate": "6",
        "boarding": "7:30 PM",
        "departure": "8:05 PM",
        "seat": "14A",
        "status": "On Time",
        "duration": "1h 05m",
        "countdown_sec": 1899
    }
}


# Search Flight
def search_flight(number):
    number = number.strip().upper()
    if number in flights:
        return flights[number]
    else:
        return "Flight not found"


# Crowd Indicator
def check_crowd(percentage):
    if percentage < 40:
        return "Green - Low"
    elif percentage < 70:
        return "Yellow - Medium"
    else:
        return "Red - High"


# Alternative Route
def alternative_route(percentage):
    if percentage >= 70:
        return "Alternative route available"
    else:
        return "Keep current route"


# Checklist
checklist = {
    "Passport": False,
    "Boarding Pass": False,
    "ID": False,
    "Luggage": False
}


def update_checklist(item, state=True):
    if item in checklist:
        checklist[item] = state
    return checklist