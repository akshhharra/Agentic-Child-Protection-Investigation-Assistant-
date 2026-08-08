import re

THREAT_KEYWORDS = {
    "don't tell": 3,
    "secret": 3,
    "meet": 2,
    "delete": 2,
    "alone": 2,
    "money": 2,
    "password": 1,
    "urgent": 1,
    "hide": 2
}


def extract_emails(text):
    pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    return re.findall(pattern, text)


def extract_phone_numbers(text):
    pattern = r'\b\d{10}\b'
    return re.findall(pattern, text)


def extract_people(text):
    people = set()

    for line in text.splitlines():
        if ":" in line:
            name = line.split(":")[0].strip()
            if name:
                people.add(name)

    return list(people)


def detect_threats(text):
    found = []

    text_lower = text.lower()

    for keyword in THREAT_KEYWORDS:
        if keyword in text_lower:
            found.append(keyword)

    return found
def calculate_risk(analysis):

    score = 0
    reasons = []

    # Threat keywords
    score += len(analysis["threats"]) * 2
    if analysis["threats"]:
        reasons.append(f"{len(analysis['threats'])} threat keyword(s) detected")

    # Phone number
    if analysis["phones"]:
        score += 2
        reasons.append("Phone number shared")

    # Email
    if analysis["emails"]:
        score += 1
        reasons.append("Email address shared")

    # Meeting
    if "meet" in analysis["threats"]:
        score += 2
        reasons.append("Meeting planned")

    # Secrecy
    if "don't tell" in analysis["threats"] or "secret" in analysis["threats"]:
        score += 3
        reasons.append("Secrecy language detected")

    if score >= 7:
        level = "🔴 HIGH"

    elif score >= 4:
        level = "🟡 MEDIUM"

    else:
        level = "🟢 LOW"

    return level, reasons
def generate_summary(analysis):

    summary = []

    # People
    if analysis["people"]:
        summary.append(
            f"- {len(analysis['people'])} individual(s) identified: {', '.join(analysis['people'])}."
        )

    # Contact information
    if analysis["phones"]:
        summary.append("- Phone number(s) were detected in the conversation.")

    if analysis["emails"]:
        summary.append("- Email address(es) were detected in the conversation.")

    # Threats
    if analysis["threats"]:
        summary.append(
            f"- Suspicious indicators detected: {', '.join(analysis['threats'])}."
        )
    else:
        summary.append("- No suspicious threat keywords were detected.")

    # Risk
    summary.append(
        f"- The overall investigation risk has been classified as {analysis['risk']}."
    )

    return "\n ".join(summary)

def generate_timeline(text):

    timeline = []

    # Find times like 6 PM, 10:30 AM
    times = re.findall(r"\b\d{1,2}(?::\d{2})?\s?(?:AM|PM|am|pm)\b", text)

    for t in times:
        timeline.append(f"🕒 {t} → Time mentioned")

    # Detect common words
    keywords = {
        "tomorrow": "Future meeting mentioned",
        "today": "Current day referenced",
        "yesterday": "Past event referenced",
        "meet": "Meeting planned"
    }

    lower = text.lower()

    for word, event in keywords.items():
        if word in lower:
            timeline.append(f"📅 {word.title()} → {event}")

    return timeline
def analyze_evidence(text):

    analysis = {
        "people": extract_people(text),
        "emails": extract_emails(text),
        "phones": extract_phone_numbers(text),
        "threats": detect_threats(text)
     }

    risk, reasons = calculate_risk(analysis)
    
    analysis["risk"] = risk
    analysis["risk_reasons"] = reasons
    analysis["summary"] = generate_summary(analysis)
    analysis["timeline"] = generate_timeline(text)
    return analysis