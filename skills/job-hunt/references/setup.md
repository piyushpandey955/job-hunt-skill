# Setup

## Needs

| What | Why | How |
|---|---|---|
| macOS | `chrome.py` drives Chrome with AppleScript | On other systems use a browser tool, and keep the same safety rules |
| Google Chrome | forms and PDF printing | Turn on View > Developer > Allow JavaScript from Apple Events |
| Python 3.9 or newer | all scripts | standard library only |
| poppler | resume checks | `brew install poppler` |
| curl | job search | comes with macOS |

The first time `chrome.py` runs, macOS asks to let the terminal control Chrome. The user has to allow it.

`chrome_profile` in `config.json` is the profile folder name, such as `Default` or `Profile 1`. It is shown at `chrome://version` under Profile Path.

## Email (optional)

Either:
- a Gmail connector or MCP server that can create drafts, or
- the `gog` command line tool, with `email.account` set in `config.json`, used through `scripts/mail_draft.py`.

Use the draft tool only. With neither, `mail_draft.py` saves a `.eml` draft file in `data/drafts/`.

## Check

Run `scripts/doctor.py` from the workspace. It lists what is missing and how to fix it.

## Files in the workspace

| File | Content |
|---|---|
| `config.json` | what the scripts read: name, links, search filters, resume checks |
| `facts.yaml` | everything true about the user, with `status` and `public` flags |
| `prefs.yaml` | roles, locations, pay, standard form answers, writing preferences |
| `resume/resume-base.html` | the master resume |
| `resume/by_company/<Company_Role_Place>/` | tailored PDFs |
| `data/jd/` | saved job descriptions |
| `data/drafts/` | messages waiting for the user |
| `data/applications.json` | the log, managed by `tracker.py` |

Save a job description when you pick the job. Posts disappear, and the user needs it for interviews.
