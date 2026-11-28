# Finding jobs

## The search script

`scripts/search_jobs.py` reads the `search` block of `config.json`.

- `greenhouse`, `lever`, `ashby`, `workable`: company slugs. The slug is in the careers URL, for example `jobs.ashbyhq.com/<slug>` or `boards.greenhouse.io/<slug>`. When you meet a company the user likes, add its slug.
- `yc`: paths under ycombinator.com/jobs, for example `role/software-engineer/remote` or `role/software-engineer/<city>`.
- `platsbanken`: search words for Sweden's public job bank.
- `titles`, `exclude_titles`, `locations`: whole word filters.

Ask the user which companies and countries matter to them. An empty source list finds nothing.

## Signed-in sites

Some sites show jobs only to signed-in users. Open them in the dedicated window and let the user sign in.

- Naukri (India): set `naukri.searches` and `naukri.filters` (the URL query string copied from a filtered search), then `scripts/nk_search.py data/nk_jobs.json`.
- YC Work at a Startup and Wellfound: load the results page, then `chrome.py js "$(cat <skill-dir>/scripts/yc_extract.js)"` or `wf_extract.js` to get the cards as JSON. Work at a Startup limits applications per week, so spend them on the best fits.

Page layouts change. If a script returns nothing, look at the page before concluding there are no jobs.

## Choosing

Read the post, not just the title. For each shortlisted role keep company, title, place, pay if shown, link, why it fits, and any knockout. Verify on the company's own careers page that it is open. Aggregators keep dead posts.

Give the user a short ranked list and let them cut it.
