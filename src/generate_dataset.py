import random
from datetime import datetime, timedelta
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_PATH = PROJECT_ROOT / "data" / "raw" / "helpdesk_tickets.csv"


TICKET_TEMPLATES = {
    "Hardware": [
        "My laptop screen is flickering",
        "The desktop computer does not power on",
        "The docking station is not charging my laptop",
        "My keyboard stops responding randomly",
        "The monitor is not detected after connecting the HDMI cable",
        "The laptop fan is very loud",
        "The workstation shuts down without warning",
        "The external mouse is not working",
        "The second monitor shows no signal",
        "The laptop battery drains very quickly",
    ],
    "Software": [
        "The CRM application freezes when I open customer records",
        "The accounting software closes unexpectedly",
        "I cannot install the latest software update",
        "The application shows an unknown error on startup",
        "A business application is running very slowly",
        "The ERP system does not load correctly",
        "The software license activation fails",
        "The reporting tool crashes when exporting files",
        "The application is not responding after login",
        "The latest update caused the program to stop working",
    ],
    "Network": [
        "I cannot connect to the office WiFi",
        "The VPN disconnects every few minutes",
        "I cannot access internal network drives",
        "Internet connection is very slow in the meeting room",
        "The Ethernet connection is not working on my desk",
        "The corporate wireless network is unavailable",
        "The VPN connection fails after login",
        "Network drives are not reachable",
        "The internet connection drops during video calls",
        "Several users cannot access the internal portal",
    ],
    "Security": [
        "I received a suspicious email asking for my password",
        "Possible malware warning appeared on my workstation",
        "A user clicked on a phishing link",
        "My antivirus detected a threat on the computer",
        "There is an unusual login alert on my account",
        "A file may have been infected with malware",
        "I received a suspicious attachment from an unknown sender",
        "There may be unauthorized access to my account",
        "The browser opened a suspicious website automatically",
        "The system reported a possible security incident",
    ],
    "Access / Accounts": [
        "I need a password reset for my account",
        "My account is locked after multiple login attempts",
        "I cannot log in to the company portal",
        "I need access to a shared folder",
        "My user permissions are missing after role change",
        "I cannot authenticate with my company credentials",
        "My MFA code is not accepted",
        "I need access to a business application",
        "My account permissions are incorrect",
        "I cannot access the HR system",
    ],
    "Email / Microsoft 365": [
        "Outlook crashes when opening emails",
        "I cannot send emails outside the company",
        "The shared mailbox is not visible in Outlook",
        "Microsoft Teams does not sync my calendar",
        "OneDrive files are not syncing correctly",
        "Email messages are stuck in the outbox",
        "Teams meetings do not appear in my calendar",
        "I cannot access SharePoint documents",
        "Outlook search does not return results",
        "OneDrive shows sync errors",
    ],
    "Printer": [
        "The printer shows a paper jam error",
        "I cannot print PDF documents",
        "The network printer is offline",
        "The printer prints blank pages",
        "The scanner function is not working",
        "The printer queue is stuck",
        "The office printer does not respond",
        "Scanned documents are not being sent by email",
        "The printer driver is missing",
        "Print jobs remain pending",
    ],
    "Other": [
        "I need help with a general IT request",
        "The issue does not fit any standard category",
        "I have a technical question about my workstation",
        "I need guidance on using an internal system",
        "There is an unspecified problem with my setup",
        "I need general support from the IT department",
        "I am not sure which system is causing the issue",
        "I need advice about a technical problem",
        "I have a question about company IT tools",
        "I need assistance with an unclear technical issue",
    ],
}


CONTEXT_PHRASES = [
    "",
    " since this morning",
    " after the latest update",
    " when working remotely",
    " for several users",
    " on my laptop",
    " at the office",
    " during working hours",
    " after restarting the device",
    " while connected to the company network",
    " and it affects my daily work",
    " and I need assistance as soon as possible",
]


CATEGORY_TO_DEPARTMENT = {
    "Hardware": "Desktop Support",
    "Software": "Application Support",
    "Network": "Network Team",
    "Security": "Security Team",
    "Access / Accounts": "Service Desk",
    "Email / Microsoft 365": "Microsoft 365 Team",
    "Printer": "Desktop Support",
    "Other": "Service Desk",
}


STATUSES = ["Open", "In Progress", "Closed"]


def generate_random_date():
    start_date = datetime(2025, 1, 1)
    random_days = random.randint(0, 365)
    return start_date + timedelta(days=random_days)


def assign_priority(ticket_text, category):
    text = ticket_text.lower()

    critical_keywords = [
        "malware",
        "phishing",
        "threat",
        "suspicious",
        "unauthorized access",
        "security incident",
        "infected",
    ]

    high_keywords = [
        "cannot access",
        "cannot log",
        "vpn",
        "network drives",
        "offline",
        "not working",
        "several users",
        "as soon as possible",
    ]

    low_keywords = [
        "question",
        "guidance",
        "advice",
        "general",
        "not sure",
    ]

    if any(keyword in text for keyword in critical_keywords):
        return "Critical"

    if category == "Security":
        return "High"

    if any(keyword in text for keyword in high_keywords):
        return "High"

    if any(keyword in text for keyword in low_keywords):
        return "Low"

    return "Medium"


def create_ticket_text(category):
    base_text = random.choice(TICKET_TEMPLATES[category])
    context = random.choice(CONTEXT_PHRASES)

    ticket_text = f"{base_text}{context}."

    return ticket_text


def generate_dataset(number_of_tickets=1200):
    tickets = []

    for ticket_id in range(1, number_of_tickets + 1):
        category = random.choice(list(TICKET_TEMPLATES.keys()))
        ticket_text = create_ticket_text(category)
        priority = assign_priority(ticket_text, category)
        department = CATEGORY_TO_DEPARTMENT[category]
        created_at = generate_random_date().strftime("%Y-%m-%d")
        status = random.choice(STATUSES)

        ticket = {
            "ticket_id": ticket_id,
            "ticket_text": ticket_text,
            "category": category,
            "priority": priority,
            "department": department,
            "created_at": created_at,
            "status": status,
        }

        tickets.append(ticket)

    return pd.DataFrame(tickets)


if __name__ == "__main__":
    dataset = generate_dataset(1200)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    dataset.to_csv(OUTPUT_PATH, index=False)

    print(f"Dataset created successfully: {OUTPUT_PATH}")
    print(f"Number of tickets: {len(dataset)}")
    print("\nSample rows:")
    print(dataset.head())