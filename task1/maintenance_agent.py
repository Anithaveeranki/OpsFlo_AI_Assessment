
import re


def classify_category(complaint):
    """Classify the maintenance complaint into a category."""

    text = complaint.lower()

    keywords = {
        "Electrical": [
            "power failure", "short circuit", "wiring",
            "voltage", "electrical", "spark", "fuse",
            "circuit", "motor not starting"
        ],
        "Mechanical": [
            "bearing", "gear", "motor", "vibration",
            "overheating", "noise", "leak", "belt",
            "shaft", "pump", "friction"
        ],
        "Sensor": [
            "sensor", "temperature reading", "pressure reading",
            "incorrect reading", "signal", "calibration",
            "measurement", "transmitter"
        ]
    }

    matches = []

    for category, terms in keywords.items():
        count = sum(
            1 for term in terms
            if re.search(r"\b" + re.escape(term) + r"\b", text)
        )

        if count > 0:
            matches.append((category, count))

    if not matches:
        return "Unknown"

    # Select the category with the highest keyword match count.
    matches.sort(key=lambda item: item[1], reverse=True)

    if len(matches) > 1 and matches[0][1] == matches[1][1]:
        return "Unknown"

    return matches[0][0]


def assign_priority(complaint):
    """Assign priority based on complaint severity indicators."""

    text = complaint.lower()

    high_priority = [
        "fire", "smoke", "electric shock", "sparking",
        "burning smell", "emergency", "critical",
        "complete failure", "machine stopped"
    ]

    medium_priority = [
        "overheating", "unusual noise", "vibration",
        "leak", "malfunction", "not working",
        "incorrect reading", "power failure"
    ]

    if any(term in text for term in high_priority):
        return "High"

    if any(term in text for term in medium_priority):
        return "Medium"

    return "Low"


def generate_recommendation(category, priority):
    """Generate a basic maintenance recommendation."""

    if priority == "High":
        return (
            "Treat as urgent. Follow site safety procedures, "
            "keep personnel clear if unsafe, and contact qualified "
            "maintenance personnel immediately."
        )

    recommendations = {
        "Electrical": "Inspect the electrical connections and components.",
        "Mechanical": "Inspect the mechanical components for wear or damage.",
        "Sensor": "Check sensor connections, calibration and readings.",
        "Unknown": "Arrange a general inspection to identify the issue."
    }

    return recommendations[category]


def process_complaint(complaint):
    """Process a complaint and return structured results."""

    if not complaint or not complaint.strip():
        raise ValueError("Complaint cannot be empty.")

    category = classify_category(complaint)
    priority = assign_priority(complaint)
    recommendation = generate_recommendation(category, priority)

    return {
        "complaint": complaint.strip(),
        "category": category,
        "priority": priority,
        "recommendation": recommendation
    }
