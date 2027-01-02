// The guided tour: the best rooms one after another, each with a short text. The camera drifts slowly from one place to another in every stop.
// A stop is: level, title, text, where you stand and look at first, where you stand and look at last (x, y, look x, look y, metres on the plan), and how far up or down you look.
export const STOPS = [
  [0, 'Welcome', 'Nine floors on a busy street, with granite at the door and a terrace on the roof.', [-1, -37, -.5, 0], [1.5, -27.5, 0, 0], .2],
  [0, 'Reception', 'Check in at the wooden desk, with the lifts a few steps away.', [1.9, -5.4, -4.5, .5], [-1.2, -4.9, -6.2, .5], -.03],
  [0, 'Lounge and bar', 'Coffee, juice and a quiet sofa, from early morning until late.', [-5.2, -1.2, -12, -3.2], [-6.4, -1.5, -12, -4.2], -.04],
  [0, 'Restaurant', 'Breakfast comes from the buffet, straight from the kitchen behind it.', [3.5, -5.6, 9.2, -.4], [4.9, -5.7, 12, -1.6], -.06],
  [0, 'Courtyard', 'Carved arches, hand cut tiles and a fountain, open to the sky.', [3.4, 11.6, -1.6, 18.5], [1.8, 11.3, -1.4, 19.5], .0],
  [1, 'Library', 'Floor to ceiling books and deep armchairs, above the street.', [1.9, -2.0, -.3, -8], [1.2, -2.4, 1.0, -8], -.05],
  [1, 'Event hall', 'Set for a wedding here. It also seats a conference or a dinner.', [3.6, -2.0, 11.5, -6.2], [4.1, -2.3, 12.5, -4.6], -.05],
  [1, 'Prayer room', 'A carpet with a place for each person, and somewhere to wash by the door.', [11.1, 2.2, 11.0, 8], [11.0, 3.1, 11.0, 8], -.06],
  [2, 'Bedroom', 'A king size bed, a desk and a bathroom of its own, in three colours.', [-8.3, -3.9, -12, -7.2], [-8.5, -4.6, -12.5, -6.2], -.07],
  [2, 'Apartment', 'A living room with a kitchen, and a bedroom behind its own door.', [3.3, -1.6, 7, -7.6], [3.4, -2.6, 6.2, -8], -.06],
  [2, 'Accessible bedroom', 'A wide path round the bed, and a shower without a step behind a sliding door.', [3.2, 5.7, 6.6, 6.5], [3.1, 7.1, 6.6, 5.0], -.09],
  [9, 'Hammam', 'Warm marble, painted tiles and steam, under a dome with coloured glass.', [-5.2, 1.5, -5.2, 5.6], [-5.2, 2.0, -5.4, 5.6], .06],
  [9, 'Playroom', 'Soft floors, a playhouse and a tunnel, while the grown ups use the spa next door.', [6.5, -5.75, 4.3, -2.4], [5.3, -5.85, 4.9, -2.4], -.13],
  [0, 'That was the tour', 'Now look around by yourself. Every door opens and the lift goes to every floor.', [4, -27, 0, 0], [9, -34, 0, 0], .2],
];
const LONG = 9, ease = t => t * t * (3 - 2 * t), $ = id => document.getElementById(id);

export function guide({ S, cam, size, calm, change, enter, leave, shut, near, sleep, redraw, hint, fail }) {
  let n = 0, t = 0, turn = 0, playing = !calm, still = true; const pane = $('tour'), dots = $('tour-dots'), tall = () => size()[0] < size()[1];
  for (let i = 0; i < STOPS.length; i++) dots.append(document.createElement('i'));
  const pose = k => { const [, , , a, b, p] = STOPS[n], w = tall() ? 1.25 : 1, at = a.map((v, i) => v + (b[i] - v) * k * w); S.x = at[0]; S.y = at[1]; S.yaw = Math.atan2(at[2] - at[0], at[3] - at[1]); S.pitch = p; };
  const play = on => { playing = on; $('tour-play').setAttribute('aria-label', on ? 'Pause' : 'Play'); $('tour-play').classList.toggle('paused', !on); };
  function words() {
    const [, title, text] = STOPS[n], end = n === STOPS.length - 1; $('tour-title').textContent = title; $('tour-text').textContent = text; $('tour-count').textContent = `${n + 1} of ${STOPS.length}`;
    $('tour-back').disabled = n === 0; $('tour-next').hidden = $('tour-play').hidden = end; $('tour-walk').firstChild.textContent = end ? 'Walk in ' : 'Walk here '; $('tour-walk').classList.toggle('main', end); [...dots.children].forEach((d, i) => { d.className = i < n ? 'done' : i === n ? 'now' : ''; d.style.setProperty('--k', 0); });
  }
  async function stop(i) {                                                  // go to a stop: the picture darkens, the room changes, and it gets light again
    const mine = ++turn; n = i; t = 0; still = true; words(); $('fade').classList.add('on');
    try { await sleep(360); if (mine !== turn) return; const level = STOPS[n][0]; await change(level); if (mine !== turn) return; shut(level); pose(0); enter(level, S.x, S.y, S.yaw); frame(); pose(calm ? .5 : 0); await sleep(60); } catch (e) { if (mine === turn) { end(); fail(e); } return; }
    if (mine !== turn) return; $('fade').classList.remove('on'); still = false; redraw(4);
  }
  function frame() { if (!S.tour) return; const [W, H] = size(); cam.fov = tall() ? 76 : 60; if (tall()) cam.setViewOffset(W, H, 0, H * .11, W, H); else cam.setViewOffset(W, H, 0, H * .05, W, H); cam.updateProjectionMatrix(); }
  function end() { turn++; S.tour = false; document.body.classList.remove('touring'); pane.hidden = true; $('fade').classList.remove('on'); cam.clearViewOffset(); cam.fov = tall() ? 72 : 60; cam.updateProjectionMatrix(); S.shown = ''; redraw(4); }
  function start() { S.tour = true; document.body.classList.add('touring'); pane.hidden = false; play(!calm); $('tour-play').focus({ preventScroll: true }); return stop(0); }
  function walk() { const last = n === STOPS.length - 1; if (still) return; end(); if (last) enter(0, 0, -20.4, 0); else { const p = near(S.x, S.y); if (p) [S.x, S.y] = p; } hint('Drag to look, and walk or tap the floor to move'); }
  const next = () => { if (n < STOPS.length - 1) stop(n + 1); }, back = () => { if (n) stop(n - 1); };
  $('tour-next').onclick = next; $('tour-back').onclick = back; $('tour-play').onclick = () => play(!playing); $('tour-walk').onclick = walk; $('tour-shut').onclick = () => { end(); leave(); };
  return { start, end, frame, walk, pause: () => play(false), stop, get n() { return n; }, get playing() { return playing; },
    key(k) { if (k === 'arrowright') next(); else if (k === 'arrowleft') back(); else if (k === ' ') play(!playing); else if (k === 'escape') $('tour-shut').onclick(); else if (/^[wasd]$/.test(k)) { walk(); return false; } else return false; return true; },
    tick(dt) { if (still || !playing) return false; t += dt / LONG; dots.children[n].style.setProperty('--k', Math.min(1, t)); if (t >= 1) { if (n < STOPS.length - 1) next(); else play(false); return false; } pose(calm ? .5 : ease(t)); return !calm; } };
}
