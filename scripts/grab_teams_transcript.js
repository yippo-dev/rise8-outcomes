/*
Save the whole transcript of a Teams or Stream recording as a text file.

The Transcript panel only keeps the rows near the visible area in the page,
so copying it misses most of the call. This scrolls the panel from the top,
collects each row as it appears, joins a speaker's back-to-back lines into
one paragraph, and writes each as "[mm:ss] SPEAKER: text".

    1. Open the recording with the Transcript panel showing.
    2. Press F12, open Console, paste this file and press Enter. If the
       browser blocks the paste, type "allow pasting" first.
    3. If it says the list is not found, pick the transcript's frame in the
       console's context dropdown (it says "top") and run it again.

It downloads transcript-<recording date>.txt and copies the text to the
clipboard. The console should report every entry captured, such as
"367 of 367". If it reports fewer, raise WAIT_MS and run it again.

Save it in interviews/, named for the unit and date, such as
4ews-transcript-2026-10-30.txt. That folder is gitignored, because
transcripts name real people and may hold operational detail.
*/
(async () => {
  const WAIT_MS = 300;
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const list = document.querySelector('.ms-List');
  if (!list) return console.error('Transcript list not found. Open the Transcript panel, or pick its frame in the console context dropdown.');

  let scroller = list.parentElement;
  while (scroller && !(scroller.scrollHeight > scroller.clientHeight + 10 &&
         /auto|scroll/.test(getComputedStyle(scroller).overflowY))) scroller = scroller.parentElement;
  if (!scroller) return console.error('Scrolling container not found.');

  const total = +(list.querySelector('[aria-setsize]')?.getAttribute('aria-setsize') || 0);
  const rows = new Map();
  const grab = () => list.querySelectorAll('.ms-List-cell[data-list-index]').forEach(cell => {
    const i = +cell.dataset.listIndex;
    if (rows.has(i)) return;
    // Stream renamed the text's id from text-N to sub-entry-N in October 2026.
    const box = cell.querySelector('[id^="sub-entry-"], [id^="text-"]');
    if (!box) return;
    // An event row, such as "started transcription", holds its speaker's name in the same box.
    const event = box.querySelector('[class*="eventSpeakerName"]')?.innerText.trim()
      || cell.querySelector('[class*="eventSpeakerName"]')?.innerText.trim();
    let text = box.innerText.trim();
    if (event && text.startsWith(event)) text = text.slice(event.length).trim();
    if (!text) return;
    rows.set(i, {
      label: cell.querySelector('[role="group"][aria-label]')?.getAttribute('aria-label')?.trim() || '',
      event,
      text,
    });
  });

  // Stop once every entry is in, or the bottom brings nothing new five times running.
  scroller.scrollTop = 0;
  await sleep(500);
  for (let stalls = 0; stalls < 5;) {
    const before = rows.size;
    grab();
    if (total && rows.size >= total) break;
    const atBottom = scroller.scrollTop + scroller.clientHeight >= scroller.scrollHeight - 2;
    stalls = (rows.size === before && atBottom) ? stalls + 1 : 0;
    scroller.scrollTop += scroller.clientHeight * 0.7;
    await sleep(WAIT_MS);
  }

  if (!rows.size) return console.error(`Captured 0 of ${total || '?'} entries. Check the panel shows text, or pick its frame in the console context dropdown.`);

  // Each row's aria-label is "<speaker> <h hours> <m minutes> <s seconds>",
  // and any part that is zero may be left out, as in "<speaker> 5 minutes".
  const paras = [];
  for (const [, r] of [...rows].sort((a, b) => a[0] - b[0])) {
    if (r.event) { paras.push(`(${r.event} ${r.text})`); continue; }
    const m = r.label.match(/^(.*?)\s+(?:(\d+) hours?\s*)?(?:(\d+) minutes?\s*)?(?:(\d+) seconds?)?$/);
    const timed = m && (m[2] || m[3] || m[4]);
    const speaker = timed ? m[1] : r.label;
    const pad = n => String(n || 0).padStart(2, '0');
    const time = timed ? `${m[2] ? m[2] + ':' : ''}${pad(m[3])}:${pad(m[4])}` : '';
    const last = paras[paras.length - 1];
    if (last && typeof last === 'object' && last.speaker === speaker) last.text += ' ' + r.text;
    else paras.push({ speaker, time, text: r.text });
  }
  const out = paras.map(p => typeof p === 'string' ? p : `[${p.time}] ${p.speaker}: ${p.text}`).join('\n\n');

  const date = window.g_fileInfo?.CreatedDateTime?.slice(0, 10) || new Date().toISOString().slice(0, 10);
  console.log(`Captured ${rows.size} of ${total || '?'} entries.`);
  try { copy(out); console.log('Copied to clipboard.'); } catch {}
  const a = document.createElement('a');
  a.href = URL.createObjectURL(new Blob([out], { type: 'text/plain' }));
  a.download = `transcript-${date}.txt`;
  a.click();
})();
