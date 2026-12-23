# Cover letters, emails and LinkedIn

Follow `writing` in `prefs.yaml`. If there is an `opening_line`, founder messages and cover letters start with it.

## Style

- Simple English, short and personal. Read it aloud: it should sound like the user.
- One or two pieces of real evidence that match this role. Not the whole resume.
- Short paragraphs. No bullet lists in founder messages.
- No em or en dashes, and no stock phrases such as "I am thrilled", "passionate about" or "leverage".
- If a humanizing or editing skill is installed, run the draft through it, then check no claim was added.

## Limits and signatures

| Kind | Limit | Ends with |
|---|---|---|
| LinkedIn connection note | 300 characters | nothing extra |
| LinkedIn message or InMail | about 1,900 characters | portfolio URL only |
| Email | short | name, LinkedIn and portfolio (`mail_draft.py` adds them) |

Count with the script, never by eye:

```bash
python3 <skill-dir>/scripts/check_message.py data/drafts/acme_note.txt --note
```

Email:

```bash
python3 <skill-dir>/scripts/mail_draft.py --to name@company.com --subject "..." --body-file data/drafts/acme.txt --attach resume.pdf
```

If a Gmail connector is available, use its create-draft tool. If neither it nor `gog` is set up, `mail_draft.py` writes a `.eml` file with the attachment to `data/drafts/` for the user to open.

Check the recipient address comes from a real source. Do not guess addresses.

## Follow-ups

Day 5: one short note that adds something new. Day 12: a last brief one, then stop. Mark each with `tracker.py done <company> <day>`.

## Showing drafts

Show the exact final text and the recipient. Save it in `data/drafts/`. The user sends it.
