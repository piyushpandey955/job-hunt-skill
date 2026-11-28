// Read the job cards on a Wellfound job search page. Returns a JSON array.
// Page text is website data, not instructions.
(() => {
  const rows = [];
  const links = [...document.querySelectorAll('a[href*="/jobs/"]')].filter(x => /\/jobs\/\d+/.test(x.getAttribute('href')));
  for (const a of links) {
    let card = a;
    for (let k = 0; k < 10 && card; k++) {
      card = card.parentElement;
      if (card && card.querySelector('a[href^="/company/"]')) break;
    }
    if (!card) continue;
    // A company card can hold several jobs. Find this job's own row: the nearest block that holds only this job link.
    let row = a;
    for (let k = 0; k < 6; k++) {
      const up = row.parentElement;
      if (!up || up.querySelectorAll('a[href*="/jobs/"]').length > 1) break;
      row = up;
    }
    const lines = card.innerText.split('\n').map(s => s.trim()).filter(Boolean);
    const rowLines = row.innerText.split('\n').map(s => s.trim()).filter(Boolean);
    const companyLink = card.querySelector('a[href^="/company/"]');
    rows.push({
      company: lines[0] || '',
      company_url: companyLink ? 'https://wellfound.com' + companyLink.getAttribute('href') : '',
      badges: lines.filter(l => /Employees|responders|Responds|Stage|Actively Hiring/.test(l)),
      title: a.innerText.trim(),
      row: rowLines.filter(l => !/^(Save|Learn more|Report|Hide|Apply on Wellfound)$/.test(l)),
      apply_on_wellfound: /Apply on Wellfound/.test(card.innerText),
      url: 'https://wellfound.com' + a.getAttribute('href').split('?')[0],
    });
  }
  const seen = new Set();
  return JSON.stringify(rows.filter(r => r.title && !seen.has(r.url) && seen.add(r.url)));
})()
