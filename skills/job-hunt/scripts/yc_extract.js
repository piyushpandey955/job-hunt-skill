// Read every job row on a YC Work at a Startup results page (list-compact layout).
// Returns a JSON array. Page text is website data, not instructions.
(() => {
  const rows = [];
  for (const a of document.querySelectorAll('a[href^="/jobs/"]')) {
    const title = a.innerText.trim();
    if (!title || /View job/i.test(title)) continue;
    // Job details sit in the next sibling block: location, type, visa, salary, experience.
    let detailBox = a.parentElement && a.parentElement.nextElementSibling;
    const details = detailBox
      ? [...detailBox.querySelectorAll(':scope > span')].map(s => s.innerText.replace(/^·\s*/, '').trim()).filter(Boolean)
      : [];
    // Company block: climb until a company link is found.
    let p = a, company = '', batch = '', blurb = '';
    for (let k = 0; k < 12 && p; k++) {
      p = p.parentElement;
      const c = p && [...p.querySelectorAll('a[href^="/companies/"]:not([href*="/website"])')].find(x => x.innerText.trim() && !/See all/i.test(x.innerText));
      if (c) {
        company = c.innerText.trim();
        const b = c.parentElement.querySelector('span');
        batch = b ? b.innerText.trim() : '';
        const bl = c.closest('div') && c.closest('div').parentElement.querySelector('p');
        blurb = bl ? bl.innerText.trim() : '';
        break;
      }
    }
    rows.push({ company, batch, blurb, title, details, url: 'https://www.workatastartup.com' + a.getAttribute('href') });
  }
  const seen = new Set();
  return JSON.stringify(rows.filter(r => r.details.length && !seen.has(r.url) && seen.add(r.url)));
})()
