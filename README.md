# job-hunt-skill

A [Claude Code](https://claude.com/claude-code) skill that runs a job search with you:

- finds openings on public job boards
- checks each post for deal breakers before spending time on it
- builds a one-page resume tailored to the job, from facts you confirmed
- fills the application form in your own Chrome window
- drafts cover letters, emails and LinkedIn notes
- tracks what you applied to and when to follow up

**You press Submit and Send. Claude does not.** It also never types passwords, and it is told not to claim anything that is not in your facts file.

AI agents installing or running this: read [AGENTS.md](AGENTS.md).

## 1. Requirements

| Need | Check or install |
|---|---|
| macOS | the browser script uses AppleScript |
| Claude Code | `claude --version` |
| Google Chrome | then turn on **View > Developer > Allow JavaScript from Apple Events** |
| Python 3.9 or newer | `python3 --version` |
| poppler (resume checks) | `brew install poppler` |
| GitHub CLI (this repo is private) | `brew install gh` |

Optional, for email drafts: a Gmail connector in Claude, or the `gog` command line tool.

## 2. Get access

This repository is private. Ask the owner to add your GitHub username as a collaborator, accept the invite (GitHub emails it to you), then sign Git in:

```bash
gh auth login
gh auth setup-git
```

## 3. Install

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

## 4. First run

Make an empty folder for your job search. This is your private workspace.

```bash
mkdir ~/job-hunt && cd ~/job-hunt && claude
```

Then say:

> Set up my job hunt here. My resume is at ~/Downloads/resume.pdf

Claude will:

1. create the workspace files
2. build your facts file from your resume and ask you to confirm the numbers
3. ask once about roles, locations, pay and standard form answers
4. make your base resume and show it to you

The first time Claude controls Chrome, macOS asks for permission. Allow it.

## 5. Daily use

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

You can also start the skill by name: `/job-hunt:job-hunt` (or `/job-hunt` if you copied it by hand).

## Your workspace

```
config.json                 name, links, search filters, resume checks
facts.yaml                  true facts about you, each marked confirmed or not
prefs.yaml                  roles, locations, pay, form answers, writing style
resume/resume-base.html     your master resume
resume/by_company/          tailored PDFs
data/jd/                    saved job descriptions
data/drafts/                messages waiting for you
data/applications.json      your application log
```

Your resume, facts, drafts and log stay in this folder on your computer. The skill does not upload them anywhere. They go only into the forms and email drafts you ask for, and what Claude reads is processed under your own Claude account. The workspace has a `.gitignore` that ignores everything. Do not publish this folder.

## Troubleshooting

| Problem | Fix |
|---|---|
| `Repository not found` when installing | Accept the invite, run `gh auth setup-git`, and check `gh auth status` shows the invited account. Use the full `https://...git` address: the short `owner/repo` form may use an SSH key from another account. If your Mac still sends an old saved login, remove the `github.com` entry in Keychain Access. |
| `Executing JavaScript through AppleScript is turned off` | Turn on **View > Developer > Allow JavaScript from Apple Events** in Chrome. |
| `Not authorized to send Apple events` | System Settings > Privacy & Security > Automation: allow your terminal to control Google Chrome. |
| `No remembered window` | Ask Claude to open the job window again. |
| Wrong Chrome profile opens | Set `chrome_profile` in `config.json` to the folder name shown at `chrome://version`, such as `Default` or `Profile 1`. |
| `pdfinfo not found` | `brew install poppler` |
| `No config.json` | Open Claude Code inside your workspace, or set `JOBHUNT_DIR` to it. |
| Search finds nothing | Add company slugs under `search.sources` and loosen `titles` and `locations`. |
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

## Use it fairly

Many job sites limit automated access in their terms. This skill fills forms one at a time for you to review. Keep it that way, apply to jobs you actually want, and check each site's rules.

## For maintainers

Installed copies update only when `version` in `.claude-plugin/plugin.json` goes up. Raise it with every change you want friends to get. Never commit a workspace or any personal data. Check changes with `claude plugin validate .`

## License

MIT. No warranty. You are responsible for what you submit.
