"""Site-wide facts the owner can replace in one place.

Leave the placeholders until the real values are confirmed.
Do not invent an email, a national address, or a commercial-registration number.
"""

# Public origin, no trailing slash. Leave empty until the hostname is confirmed.
# Relative links work both on GitHub Pages and at a domain root.
# Example, once confirmed: "https://biosand.sa"
SITE_ORIGIN = ""

# Shown wherever the site needs a mailbox. Replace both languages together.
EMAIL = {
    "ar": "[البريد الإلكتروني]",
    "en": "[Email]",
}

# National address placeholder. Replace both languages when it is confirmed.
NATIONAL_ADDRESS = {
    "ar": "[العنوان الوطني]",
    "en": "[National address]",
}

# Commercial registration number. The registration date is published in the
# page copy (25 August 2026). The number itself is not in the source documents.
CR_NUMBER = {
    "ar": "[رقم السجل التجاري]",
    "en": "[Commercial registration number]",
}


def live_email():
    """Return a real mailbox if one has been entered, otherwise empty."""
    for value in (EMAIL["en"], EMAIL["ar"]):
        candidate = value.strip()
        if "@" in candidate and " " not in candidate and not candidate.startswith("["):
            return candidate
    return ""
