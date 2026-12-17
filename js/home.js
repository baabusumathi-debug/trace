// The study shelf: Trace's home screen (T-223). Each subject is a study space on the same engine.
// Critical Care is the whole app as it was before this screen (its palace stays at #/, so every link inside it is unchanged).
// Phone: one column, subjects low on the screen where the thumb reaches. Tab (wide): shelf and a side panel next to each other.
// Every state is said in words and a symbol, never by colour alone.
import { CHANNEL, IS_HT } from './config.js';

const esc = s => String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

const ART = {
  ccm: '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 26h8l4-10 6 20 5-14 3 4h14"/><circle cx="24" cy="24" r="21" stroke-opacity=".35"/></svg>',
  dk: '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M8 9h13a4 4 0 0 1 4 4v27a3 3 0 0 0-3-3H8z"/><path d="M40 9H27a4 4 0 0 0-2 .6"/><path d="M40 9v28H27a3 3 0 0 0-2 1"/><circle cx="33" cy="20" r="4.5" stroke-opacity=".6"/><path d="M28.5 20h9M33 15.5c1.6 1.3 1.6 7.7 0 9" stroke-opacity=".6"/></svg>',
  add: '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M24 14v20M14 24h20"/></svg>',
  grid: '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"><rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/></svg>',
  go: '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 5l7 7-7 7"/></svg>'
};

// The shelf. state: 'open' (tap to enter) or 'next' (being built; shown so the shelf has its shape).
// shared: true only for Critical Care, the one section HT's profile uses (T-226, Naven 17 Dec). Every other section,
// now and later, is Naven's alone: leave `shared` off and it never shows on HT's profile. A section with its own routes
// must also check canOpen(id) before it draws, so a typed link does not open it on HT's profile.
export const SUBJECTS = [
  { id: 'ccm', name: 'Critical Care', kick: 'NEET-SS · DM CCM', blurb: 'Your cards, Flow, the Loft, the Plan, GTs and viva, exactly as before.', href: '#/', state: 'open', shared: true },
  { id: 'dk', name: 'Encyclopedia of Everything', kick: 'DK Eyewitness · 16 sections', blurb: 'The next study space: the same engine, a new subject.', state: 'next' }
];
// What this profile may see: everything on Naven's profile, only the shared sections on HT's.
export const canOpen = id => { const s = SUBJECTS.find(x => x.id === id); return !!s && (!IS_HT || s.shared === true); };
const shelf = () => SUBJECTS.filter(s => canOpen(s.id));
const STATE = {
  open: { sym: '●', label: 'Open' },
  next: { sym: '◇', label: 'Coming next' }
};

// The way back to this screen, for the top bar of every Critical Care page.
export function homeButton() {
  return `<a class="home-btn" href="#/home" aria-label="All studies">${ART.grid}<span>Studies</span></a>`;
}

const greet = () => { const h = Number(new Intl.DateTimeFormat('en-GB', { timeZone: 'Asia/Kolkata', hour: 'numeric', hour12: false }).format(new Date())); return h < 5 ? 'Still up' : h < 12 ? 'Good morning' : h < 17 ? 'Good afternoon' : 'Good evening'; };
const dayLine = () => new Intl.DateTimeFormat('en-GB', { timeZone: 'Asia/Kolkata', weekday: 'long', day: 'numeric', month: 'long' }).format(new Date());

// facts: { ccm: { decks, lastDay } } from the app (kept out of here so this screen needs nothing else to draw)
export function renderHome(app, { facts = {}, toast = () => {} } = {}) {
  const ccm = facts.ccm || {};
  const card = s => {
    const st = STATE[s.state], open = s.state === 'open';
    const meta = s.id === 'ccm' ? [ccm.decks ? ccm.decks + ' decks on this device' : '', ccm.lastDay ? 'last studied ' + ccm.lastDay : ''].filter(Boolean).join(' · ') : '';
    return `<${open ? 'a' : 'button'} class="subj subj-${s.id} st-${s.state}" ${open ? `href="${s.href}"` : 'type="button" aria-disabled="true"'} data-subj="${s.id}">
      <span class="subj-art" aria-hidden="true">${ART[s.id] || ART.add}</span>
      <span class="subj-t"><span class="kick">${esc(s.kick)}</span><strong>${esc(s.name)}</strong><small>${esc(meta || s.blurb)}</small></span>
      <span class="subj-st"><span class="chip"><span aria-hidden="true">${st.sym}</span> ${st.label}</span>${open ? `<span class="subj-go" aria-hidden="true">${ART.go}</span>` : ''}</span>
    </${open ? 'a' : 'button'}>`;
  };
  app.innerHTML = `<div class="screen home">
    <header class="top home-top">
      <span class="brand">${'<span class="mark"><span>✦</span></span>'}<span class="brand-t"><span class="b1">TRACE${CHANNEL === 'test' ? ' <i class="testpill">TEST</i>' : ''}${IS_HT ? ' <i class="testpill htpill">HT</i>' : ''}</span><span class="b2">YOUR STUDIES</span></span></span>
    </header>
    <div class="scroll home-body">
      <section class="home-hello">
        <span class="kick">${esc(dayLine().toUpperCase())}</span>
        <h1>${greet()}${IS_HT ? '' : ', Naven'}.</h1>
        <p class="muted">Pick a study to open. Each one keeps its own cards and progress.</p>
      </section>
      <section class="home-shelf" aria-labelledby="shelf-h">
        <div class="rule-h"><span class="mono kick" id="shelf-h">STUDIES</span><span class="line"></span></div>
        <div class="subj-list">${shelf().map(card).join('')}</div>
      </section>
      <aside class="home-side" aria-label="About the shelf">
        <div class="side-card">
          <span class="kick">ON THE SHELF</span>
          <ul class="side-list">${shelf().map(s => `<li><span class="chip"><span aria-hidden="true">${STATE[s.state].sym}</span> ${STATE[s.state].label}</span><b>${esc(s.name)}</b><small class="muted">${esc(s.blurb)}</small></li>`).join('')}</ul>
          <p class="muted small">${IS_HT ? 'Critical Care keeps all its data and sync as they are.' : 'New subjects join this shelf as they are built, on your profile only. Critical Care keeps all its data and sync as they are.'}</p>
        </div>
      </aside>
    </div>
  </div>`;
  app.querySelectorAll('.subj.st-next').forEach(b => b.onclick = () => toast(`${b.querySelector('strong').textContent} is the next study space to be built. It is not open yet.`));
}
