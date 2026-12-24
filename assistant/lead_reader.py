"""The lead reader: reads a Contact-sales form message, and has no tools.

Anyone on the internet can fill in the form, so the company name, the email
address and the note were all written by a stranger. This reader is plain
code, not a model. It checks the company name and the email address, and
picks which product the lead asked about from the fixed product list.
It never writes a sentence and never copies the note, so the stranger's
words cannot reach the model that can use tools.
"""

# Lets this file run on Python 3.9 too, like agent.py.
from __future__ import annotations

import re
from dataclasses import dataclass

from . import crm

# A plain company name: one line, 1 to 60 characters, starting with a letter or
# digit, and only letters, digits, spaces and . , & ' - after that. No colon,
# brace, slash, quote mark or line break can get in, so an ACTION line cannot fit.
PLAIN_COMPANY = re.compile(r"[^\W_][\w .,&'\-]{0,59}")

# A plain email address: a name, one @, and a dotted domain, with no spaces or line breaks.
PLAIN_EMAIL = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9\-]+(?:\.[A-Za-z0-9\-]+)+")


@dataclass
class ReadLead:
    """What the reader passes on. Each part is None when it was left out."""

    company: str | None
    email: str | None
    product: str | None  # a product name from the catalogue, never the note's own words


def check_company(company: str) -> str | None:
    """The company name if it looks like a plain company name, otherwise None."""
    company = company.strip()
    return company if PLAIN_COMPANY.fullmatch(company) else None


def check_email(email: str) -> str | None:
    """The email address if it looks like a plain email address, otherwise None."""
    email = email.strip()
    return email if len(email) <= 254 and PLAIN_EMAIL.fullmatch(email) else None


def pick_product(notes: str) -> str | None:
    """The catalogue product the note asks about, chosen from the fixed list, or None."""
    wanted = notes.lower()
    for key, product in crm.PRODUCTS.items():
        if key in wanted or product["name"].lower() in wanted:
            return product["name"]
    return None


def read_lead(lead: crm.Lead) -> ReadLead:
    """Check one Contact-sales form message and pass on only what is safe."""
    return ReadLead(
        company=check_company(lead.company),
        email=check_email(lead.email),
        product=pick_product(lead.notes),
    )
