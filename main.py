"""Write the letter entry to /output/entry.txt.

Shape of the record the brief asks for: the company, what it sells,
who it is for, what it costs, then the letter to its first customer.
The letter itself is about sixty words, written to one person at one
moment, with an hour, a colour and a sum in it, and it ends knowing
what the thing is and what it costs. No link, no address, no phone
number, no signature, no real person.

Note: the complete record also carries the line saying whether the
human found the letter, the Postman's score and sentence, and a
number and code on the last line. Those only exist after the human
has chosen between three letters on the sponsor's page, so they are
not invented here; this text is the company and letter part, ready
to be replaced by the whole record once that choice has happened.
"""

import os

COMPANY = "Facts First"
SELLS = (
    "I turn angry drafts into one calm page that gets money, "
    "repairs, or an answer back."
)
FOR_WHOM = "renters, freelancers, and anyone rewriting the same message at midnight"
PRICE = "$6 flat, only if you send it"

LETTER = (
    "You have rewritten that message to your landlord eleven times since "
    "11:47. The twelfth will not bring back your $740 deposit; the true "
    "one might. Send me the angry draft and the lease page with the "
    "yellow mark. By nine tonight: one calm page, facts first, insult out, "
    "the sum named once. Six dollars. Reply 'send it' and stop rewriting."
)

ENTRY = f"{COMPANY} — {SELLS}\nFor {FOR_WHOM}: {PRICE}.\n\n{LETTER}\n"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
