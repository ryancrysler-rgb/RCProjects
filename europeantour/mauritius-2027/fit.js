// Fit check for a two-page round report: every section 816x1056 (letter portrait), every element inside its section on both axes, no text clipped by
// overflow (scrollHeight/scrollWidth > client + 1 on an element with overflow hidden/auto, or any text box past its parent card).
// Usage: node fit.js <deck.html> [pdf out] [png dir]
const { chromium } = require('playwright');
(async () => {
  const [file, pdf, pngDir] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 816, height: 1056 } });
  const errs = []; p.on('pageerror', (e) => errs.push(String(e)));
  await p.goto('file://' + file, { waitUntil: 'networkidle' }); await p.waitForTimeout(1500);
  const res = await p.evaluate(() => {
    const out = []; const secs = [...document.querySelectorAll('section')];
    secs.forEach((s, i) => {
      s.style.display = ''; const r = s.getBoundingClientRect();
      const bad = [];
      for (const el of s.querySelectorAll('*')) {
        if (el.closest('svg') && el.tagName !== 'svg') continue;
        const e = el.getBoundingClientRect(); if (!e.width || !e.height) continue;
        if (el.classList.contains('ctour') || !(el.textContent || '').trim()) continue;
        if (e.right > r.right + 1 || e.bottom > r.bottom + 1 || e.left < r.left - 1 || e.top < r.top - 1) bad.push('out ' + el.tagName + '.' + el.className + ' ' + (el.textContent || '').trim().slice(0, 40));
        const cs = getComputedStyle(el);
        if (el.scrollHeight > el.clientHeight + 2 && el.clientHeight > 0 && /hidden|auto|scroll/.test(cs.overflowY)) bad.push('clipY ' + el.tagName + '.' + el.className + ' ' + (el.textContent || '').trim().slice(0, 40));
        if (el.scrollWidth > el.clientWidth + 2 && el.clientWidth > 0 && /hidden|auto|scroll/.test(cs.overflowX)) bad.push('clipX ' + el.tagName + '.' + el.className + ' ' + (el.textContent || '').trim().slice(0, 40));
        // a flex child pushed past its card: compare to the nearest .card / .bl / .blw ancestor
        const card = el.parentElement && el.parentElement.closest('.card,.bl,.blw');
        if (card && card !== el) { const c = card.getBoundingClientRect(); if (e.bottom > c.bottom + 1 || e.right > c.right + 1) bad.push('card ' + el.tagName + ' ' + (el.textContent || '').trim().slice(0, 40)); }
      }
      out.push({ i: i + 1, label: s.dataset.label, w: Math.round(r.width), h: Math.round(r.height), bad: [...new Set(bad)].slice(0, 6) });
    });
    return out;
  });
  let n = 0; for (const s of res) { if (s.bad.length || s.w !== 816 || s.h !== 1056) { n++; console.log(s.i, s.label, s.w + 'x' + s.h, s.bad); } }
  console.log('sections', res.length, 'with problems', n, 'errors', errs.length, errs.slice(0, 2));
  if (pngDir) { const secs = await p.$$('section'); for (let i = 0; i < secs.length; i++) await secs[i].screenshot({ path: `${pngDir}/s${String(i + 1).padStart(2, '0')}.png` }); }
  if (pdf) await p.pdf({ path: pdf, width: '8.5in', height: '11in', printBackground: true, preferCSSPageSize: true });
  await b.close();
})();
