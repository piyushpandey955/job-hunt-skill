# job-hunt-skill

A [Claude Code](https://claude.com/claude-code) skill that runs a job search with you:

- finds openings on public job boards
- checks each post for deal breakers before spending time on it
- builds a one-page resume tailored to the job, from facts you confirmed
- fills the application form in your own Chrome window
- drafts cover letters, emails and LinkedIn notes
- tracks what you applied to and when to follow up

**You press Submit and Send. Claude does not.** It also never types passwords, and it is told not to claim anything that is not in your facts file.

## Install

This repository is private. You need to be added as a collaborator, and your Git must be signed in to GitHub (`gh auth login`, then `gh auth setup-git`).

In Claude Code:

```
/plugin marketplace add piyushpandey955/job-hunt-skill
/plugin install job-hunt@job-hunt-skill
```

Or copy the skill by hand:

```bash
git clone https://github.com/piyushpandey955/job-hunt-skill
cp -r job-hunt-skill/skills/job-hunt ~/.claude/skills/
```

## Requirements

- macOS (the browser script uses AppleScript)
- Google Chrome, with **View > Developer > Allow JavaScript from Apple Events** turned on
- Python 3.9 or newer
- poppler: `brew install poppler`
- Optional: a Gmail connector, or the `gog` CLI, for email drafts

## Start

Make an empty folder, open Claude Code in it, and say:

> Set up my job hunt here. My resume is at ~/Downloads/resume.pdf

Claude creates your workspace, asks about your facts and preferences once, and builds your base resume. After that:

> Find 10 roles that fit me and show me the best ones.

> Tailor my resume for this job and fill the form: <link>

> What follow-ups are due?

## Your data stays with you

Your resume, facts, drafts and application log live in your workspace folder, not in this repository. The workspace gets a `.gitignore` that ignores everything. Do not publish that folder. What you type into Claude Code is processed under your own Claude account's terms.

Note that "Allow JavaScript from Apple Events" lets local scripts act in your Chrome. Turn it off when you are not using it.

## About the guards

`chrome.py` refuses to click buttons that look final unless Claude passes `--approved`, and the skill tells Claude to do that only after you say yes. This is a safety net, not a sandbox: other tools can still click things, and the word list cannot know every site. Review what Claude is about to run, and keep permission prompts on.

Optional extra guard for email drafts made with `gog`. Add to `.claude/settings.json` in your workspace, with the real path to the skill:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {"type": "command", "command": "python3 -I \"$HOME/.claude/skills/job-hunt/scripts/hook_block_raw_gog.py\"", "timeout": 10}
        ]
      }
    ]
  }
}
```

## Use it fairly

Many job sites limit automated access in their terms. This skill fills forms one at a time for you to review. Keep it that way, apply to jobs you actually want, and check each site's rules.

## License

MIT. No warranty. You are responsible for what you submit.
