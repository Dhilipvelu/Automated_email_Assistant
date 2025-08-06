import re

CATEGORIES = {
    "Work": ["project", "meeting", "client", "deadline"],
    "Billing": ["invoice", "payment", "receipt", "order", "subscription"],
    "Spam": ["win", "lottery", "free", "offer", "urgent"],
    "Personal": ["party", "family", "birthday", "friend"]
}

def categorize_email(subject: str, body: str) -> str:
    combined = f"{subject} {body}".lower()

    for category, keywords in CATEGORIES.items():
        for keyword in keywords:
            if re.search(rf"\b{keyword}\b", combined):
                return category

    return "Uncategorized"
