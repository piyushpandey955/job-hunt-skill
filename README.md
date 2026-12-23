# job-hunt-skill

![The skill finds jobs, tailors a resume, fills the form and stops before Submit](assets/hero.png)

**Give Claude your resume and the role you want. It finds the jobs, tailors your resume, fills the forms and drafts the emails. You press Submit.**

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
![Platform: macOS](https://img.shields.io/badge/platform-macOS-lightgrey.svg)
![Claude Code skill](https://img.shields.io/badge/Claude%20Code-skill-8A63D2.svg)

A [Claude Code](https://claude.com/claude-code) skill that:

- finds openings on 50 company job boards and Y Combinator from the first run, and you can add any company on Greenhouse, Lever, Ashby or Workable
- checks each post for deal breakers before you spend time on it
- builds a one-page resume tailored to the job, only from facts you confirmed
- fills the application form in your own Chrome window
- drafts cover letters, emails and LinkedIn notes
- keeps a one-page dashboard of every application, every email, and when to follow up

```mermaid
flowchart LR
  A[Find jobs] --> B[Check deal breakers]
  B --> C[Tailor resume]
  C --> D[Fill the form]
  D --> E{You review}
  E --> F[You press Submit]
  F --> G[Follow up on day 5 and 12]
```

## Your ledger

![Dashboard listing each application with role, experience asked, company, status, date and email](assets/dashboard.png)

`dashboard.html` is one local file that rebuilds after every change. It shows how many jobs you applied to, the newest and oldest, the experience each one asked for, and whether an email went out or why not. The picture uses made-up companies.

## Works with

| Where | How to add it | What works |
|---|---|---|
| Claude Code | the plugin commands below | everything |
| ChatGPT desktop app, Codex CLI and IDE extension | copy `skills/job-hunt` to `~/.agents/skills/` | built for a Mac terminal, not tested there yet |
| Claude on the web, desktop or phone | upload [job-hunt-skill.zip](https://github.com/piyushpandey955/job-hunt-skill/raw/main/dist/job-hunt-skill.zip) in the skills settings | resume, answers, emails. No form filling. Upload not tested yet |
| ChatGPT on the web | upload the same zip, if your plan allows skills | resume, answers, emails. No form filling. Upload not tested yet |

Form filling needs an agent that runs on your Mac, because it works in your own signed-in Chrome.

## What it will not do

- It does not submit applications or send messages. You do.
- It does not type passwords or create accounts.
- It is told not to claim anything that is not in your facts file.

## Quick start

```bash
claude plugin marketplace add https://github.com/piyushpandey955/job-hunt-skill.git
claude plugin install job-hunt@job-hunt-skill
mkdir ~/job-hunt && cd ~/job-hunt && claude
```

Then say something like:

> I want a Java job. My resume is at ~/Downloads/resume.pdf. I work in Bangalore or remote, I earn 12 LPA, I want 18 LPA, notice period 30 days.

Claude builds your workspace, rewrites your resume onto one page, asks you to confirm the facts, searches company job boards, and then works through the jobs you pick: tailored resume, filled form, email draft. You review and send.

AI agents installing or running this: read [AGENTS.md](AGENTS.md).

## 1. Requirements

| Need | Check or install |
|---|---|
| macOS | the browser script uses AppleScript |
| Claude Code | `claude --version` |
| Google Chrome | then turn on **View > Developer > Allow JavaScript from Apple Events** |
| Python 3.9 or newer | `python3 --version` |
| poppler (resume checks) | `brew install poppler` |

Optional, for email drafts: a Gmail connector in Claude, or the `gog` command line tool.

## 2. Install

In a terminal:

```bash
claude plugin marketplace add https://github.com/piyushpandey955/job-hunt-skill.git
claude plugin install job-hunt@job-hunt-skill
```

Inside Claude Code you can run the same two steps as `/plugin marketplace add ...` and `/plugin install ...`.

Restart Claude Code. `claude plugin list` should show `job-hunt@job-hunt-skill` as enabled.

Without the plugin system:

```bash
git clone https://github.com/piyushpandey955/job-hunt-skill.git
mkdir -p ~/.claude/skills
cp -r job-hunt-skill/skills/job-hunt ~/.claude/skills/
```

Use one of the two ways, not both.

## 3. First run

Make an empty folder, open Claude Code in it and give it:

| You give | Example |
|---|---|
| Resume | `~/Downloads/resume.pdf` |
| Target role | Java, backend, frontend, AI, data, DevOps, or any title |
| Where | remote, a country, a city |
| Pay | current and expected |
| Notice period and experience | 30 days, 2 years |

Then Claude:

1. creates the workspace and reads your resume
2. builds your facts file and base resume, and asks you to confirm them
3. checks your Mac and Chrome setup (`doctor.py`) and tells you what to fix
4. searches public company boards and shows you a shortlist

The first time Claude controls Chrome, macOS asks for permission. Allow it.

Email drafts go to Gmail if you have a Gmail connector or `gog`. Without either, they are saved as `.eml` files with the resume attached.

## 4. Daily use

Open Claude Code in your workspace folder and ask in plain words:

| Say | What happens |
|---|---|
| Find 10 roles that fit me | searches job boards and ranks them |
| Add these companies to my search: ... | updates `config.json` |
| Tailor my resume for this job: `<link>` | checks the post, builds a one-page PDF |
| Fill the application: `<link>` | fills the form in a new tab and stops before Submit |
| Draft a note to the hiring manager | shows the text for you to send |
| I submitted Acme | logs it and sets follow-ups for day 5 and day 12 |
| What follow-ups are due? | lists them |
| Show my dashboard | opens the ledger in your browser |

You can also start the skill by name: `/job-hunt:job-hunt` (or `/job-hunt` if you copied it by hand).

## Your workspace

```
config.json                 name, links, search filters, job boards, resume checks
facts.yaml                  true facts about you, each marked confirmed or not
prefs.yaml                  roles, locations, pay, form answers, writing style
resume/resume-base.html     your master resume
resume/by_company/          tailored PDFs
data/jd/                    saved job descriptions
data/drafts/                messages waiting for you
data/applications.json      your application log
dashboard.html              the same log as a page you can read
```

Your resume, facts, drafts and log stay in this folder on your computer. The skill does not upload them anywhere. They go only into the forms and email drafts you ask for, and what Claude reads is processed under your own Claude account. The workspace has a `.gitignore` that ignores everything. Do not publish this folder.

## Troubleshooting

| Problem | Fix |
|---|---|
| `Executing JavaScript through AppleScript is turned off` | Turn on **View > Developer > Allow JavaScript from Apple Events** in Chrome. |
| `Not authorized to send Apple events` | System Settings > Privacy & Security > Automation: allow your terminal to control Google Chrome. |
| `No remembered window` | Ask Claude to open the job window again. |
| Wrong Chrome profile opens | Set `chrome_profile` in `config.json` to the folder name shown at `chrome://version`, such as `Default` or `Profile 1`. |
| `pdfinfo not found` | `brew install poppler` |
| `No config.json` | Open Claude Code inside your workspace, or set `JOBHUNT_DIR` to it. |
| Search finds nothing | Add company slugs under `search.sources` and loosen `titles` and `locations`. |
| Not sure what is missing | Run `doctor.py`, or say "check my setup". |
| A form field will not fill | Some sites block scripts. Fill that field yourself. |

## Update and remove

```bash
claude plugin marketplace update job-hunt-skill
claude plugin update job-hunt@job-hunt-skill
```

Restart Claude Code after updating. To remove:

```bash
claude plugin uninstall job-hunt@job-hunt-skill
claude plugin marketplace remove job-hunt-skill
```

Removing the skill leaves your workspace untouched.

## About the guards

`chrome.py` refuses to click buttons that look final unless Claude passes `--approved`, and the skill tells Claude to do that only after you say yes. This is a safety net, not a sandbox: other tools can still click things, and the word list cannot know every site. Review what Claude is about to run, and keep permission prompts on.

"Allow JavaScript from Apple Events" lets local scripts act in your Chrome. Turn it off when you are not using it.

Optional extra guard if you use `gog` for email. Copy `hook_block_raw_gog.py` from the skill's `scripts` folder into your workspace, then add this to `.claude/settings.json` there:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {"type": "command", "command": "python3 -I \"$CLAUDE_PROJECT_DIR/hook_block_raw_gog.py\"", "timeout": 10}
        ]
      }
    ]
  }
}
```

## Contributing

If this helps your search, a star helps other job seekers find it. The easiest first contribution is a company board: add its slug to `skills/job-hunt/templates/boards.json`.

Issues and pull requests are welcome. Read [AGENTS.md](AGENTS.md) first: standard library Python only, no personal data in the repository, and nothing that submits or sends on its own.

## Use it fairly

Many job sites limit automated access in their terms. This skill fills forms one at a time for you to review. Keep it that way, apply to jobs you actually want, and check each site's rules.

## For maintainers

Installed copies update only when `version` in `.claude-plugin/plugin.json` goes up. Raise it with every change you want users to get. Never commit a workspace or any personal data. Check changes with `claude plugin validate .` After changing the skill, rebuild the zip: `rm dist/job-hunt-skill.zip && (cd skills && zip -qr ../dist/job-hunt-skill.zip job-hunt -x '*__pycache__*')`.

## License

MIT. No warranty. You are responsible for what you submit.
