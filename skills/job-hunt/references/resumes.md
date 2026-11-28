# Resumes

## Reuse or tailor

Compare the existing resumes with the job post first. Reuse one when its top half already answers the post's main requirements. Tailor a new one when it does not. A renamed copy is not a tailored resume.

## Tailoring

1. Save the job description to `data/jd/<Company>_<Role>.md`.
2. Copy `resume/resume-base.html` to `resume/resume-<company>.html`.
3. Change the one-line summary, the order and wording of bullets, which facts are shown, and the order of skills, so the most relevant evidence comes first.
4. Keep the base structure, the same links, and every project listed in `writing.always_include`.
5. Render and check:

```bash
python3 <skill-dir>/scripts/render_resume.py resume/resume-acme.html \
  "resume/by_company/Acme_Engineer_Remote/Firstname_Lastname_Acme.pdf" --base resume/resume-base.html
```

6. Open the PDF and look at it. The script cannot see cramped layout or a half empty page.

## What never changes

- No skill, tool, number or title that is not in `facts.yaml`, even when the post asks for it. Matching keywords by inventing them fails in the interview.
- Dates and job titles stay exact. If a job has ended or is ending, ask what the dates should say.
- Numbers keep their conditions. "In a controlled test" stays attached to the number it qualifies.
- Plain words. A recruiter should understand each bullet in one read.

## Briefing a subagent

If the user wants a subagent to tailor, give it: the paths to the job description, `facts.yaml`, the base HTML and the output PDF; the rules above; the render command; and ask for a reply of four lines at most with the gaps it found. Check its PDF yourself before showing it.

Tell the user the full path of the finished PDF and which requirements it does not cover.
