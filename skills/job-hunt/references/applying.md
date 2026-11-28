# Filling applications

## One window

All applications go in one dedicated Chrome window, one tab each, never closed, so the user can review them together.

```bash
chrome.py open <first url>        # once. If the window is later gone, open one new one and say so.
chrome.py tab <url>               # each next job
chrome.py tabs                    # what is open now
chrome.py switch <text in title>  # numbers shift when tabs close, so prefer text
```

All other commands act on the active tab. Check `chrome.py where` after switching, because slow pages update their title late.

## Filling

```bash
chrome.py fields                  # run in the current tab before any fill
chrome.py fill 3 "value"
chrome.py type 7 "long text"      # rich text editors
chrome.py pick 5 "India"          # searchable dropdowns
chrome.py upload 9 resume/by_company/.../file.pdf
chrome.py fields                  # read back and compare
```

- Indexes are only valid until the page changes. Run `fields` again after any click that redraws.
- Upload the resume first if the site parses it, then correct what the parser filled in.
- Take standard answers from `prefs.yaml`. Convert pay at the current exchange rate when a form asks in another currency. Ask when a form's range excludes the user's numbers.
- Optional demographic questions without a saved answer: choose "prefer not to say" or leave blank, and say which.
- Consent boxes and legal declarations are for the user to tick.
- The click guard also blocks any button that submits a form, including "Next" on multi step forms. Tell the user what the button does and pass `--approved` once they agree.

## When automation fails

Try twice, then hand that one field to the user and name it. Common cases:

- Google Forms radio buttons and file uploads often ignore scripts.
- SuccessFactors, Workday and similar need an account. The user creates it and signs in.
- Some "Apply" buttons redirect to a careers home page. Ask the user to click through.
- Captchas are the user's.

## Essay questions

Research the company first. Name something specific and recent, and connect it to one or two real facts about the user. Save the answer in `data/drafts/` as well as typing it, so it is not lost if the page reloads.

## Handing over

For each job report: tab title, resume path, filled fields, blank fields with reasons, and risks. Wait for the user to confirm submission. Confirmation emails are good proof if you can read their mail.
