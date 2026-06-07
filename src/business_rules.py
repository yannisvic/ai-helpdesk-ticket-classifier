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


CATEGORY_TO_RESPONSE = {
    "Hardware": "Thank you for contacting IT Support. Your hardware issue has been assigned to the Desktop Support team for further investigation.",
    "Software": "Thank you for contacting IT Support. Your software issue has been assigned to the Application Support team.",
    "Network": "Thank you for contacting IT Support. Your connectivity issue has been assigned to the Network Team.",
    "Security": "Thank you for reporting this issue. Your ticket has been escalated to the Security Team for immediate review.",
    "Access / Accounts": "Thank you for contacting IT Support. Your access or account-related request has been assigned to the Service Desk.",
    "Email / Microsoft 365": "Thank you for contacting IT Support. Your Microsoft 365 or email-related issue has been assigned to the Microsoft 365 Team.",
    "Printer": "Thank you for contacting IT Support. Your printer-related issue has been assigned to Desktop Support.",
    "Other": "Thank you for contacting IT Support. Your request has been assigned to the Service Desk for review.",
}


CATEGORY_TO_EXPLANATION = {
    "Hardware": "The ticket contains language commonly related to physical devices, peripherals, or workstation hardware.",
    "Software": "The ticket appears to describe an issue with an application, software update, or system behavior.",
    "Network": "The ticket contains terms commonly associated with connectivity, VPN, WiFi, Ethernet, or access to network resources.",
    "Security": "The ticket contains security-related indicators such as suspicious activity, phishing, malware, threats, or unusual login behavior.",
    "Access / Accounts": "The ticket appears to involve login access, account permissions, password reset, or user authorization.",
    "Email / Microsoft 365": "The ticket contains terms related to Outlook, Microsoft 365, Teams, OneDrive, mailbox access, or email delivery.",
    "Printer": "The ticket appears to involve printing, scanning, printer availability, paper jam, or printer output issues.",
    "Other": "The ticket does not strongly match one of the main predefined IT support categories.",
}


def suggest_priority(ticket_text, predicted_category):
    text = ticket_text.lower()

    critical_keywords = [
        "malware",
        "phishing",
        "threat",
        "suspicious",
        "unusual login",
        "data breach",
        "ransomware",
        "account compromised",
    ]

    high_keywords = [
        "cannot access",
        "cannot login",
        "cannot log in",
        "vpn",
        "network down",
        "not working",
        "offline",
        "locked",
        "urgent",
    ]

    low_keywords = [
        "question",
        "guidance",
        "how to",
        "request information",
        "general",
    ]

    if any(keyword in text for keyword in critical_keywords):
        return "Critical"

    if predicted_category == "Security":
        return "High"

    if any(keyword in text for keyword in high_keywords):
        return "High"

    if any(keyword in text for keyword in low_keywords):
        return "Low"

    return "Medium"


def get_department(predicted_category):
    return CATEGORY_TO_DEPARTMENT.get(predicted_category, "Service Desk")


def get_suggested_response(predicted_category):
    return CATEGORY_TO_RESPONSE.get(
        predicted_category,
        CATEGORY_TO_RESPONSE["Other"],
    )


def get_explanation(predicted_category):
    return CATEGORY_TO_EXPLANATION.get(
        predicted_category,
        CATEGORY_TO_EXPLANATION["Other"],
    )