// The guided tour: the best rooms one after another, each with a short text. The camera drifts slowly from one place to another in every stop.
// A stop is: level, title, text, where you stand and look at first, where you stand and look at last (x, y, look x, look y, metres on the plan), and how far up or down you look.
export const STOPS = [
  [0, 'Welcome', 'Three floors on a busy street: lounges up and down, a courtyard, and a terrace on the street and on the roof.', [-7, -18.5, 1, 0], [1, -13.5, 1, 0], .16],
  [0, 'Terrace', 'Breakfast outside, under the red canopy, four steps above the pavement.', [4.6, -3.65, -6, -2.2], [2.6, -3.65, -7.5, -2.0], -.07],
  [0, 'Lounge', 'Coffee in the morning, dinner at night, with the street on one side and the courtyard on the other.', [2.4, 1.2, -6, 5.2], [1.2, 1.1, -6.6, 4.9], -.05],
  [0, 'Order counter', 'Cakes under glass, fresh juice, and coffee made while you wait.', [3.2, 3.4, 6.8, 7.2], [4.4, 3.6, 7.0, 7.4], -.06],
  [0, 'Courtyard', 'A fountain, a tree with small lights, and a little stage for music.', [1.2, 9.3, -3, 11], [1.2, 9.4, -1.5, 15], .02],
  [0, 'Courtyard hall', 'One long table under white lanterns, for a whole family at once.', [-4.3, 9.3, -6.4, 15], [-4.3, 10.4, -6.6, 16], -.03],
  [0, 'Kitchen', 'Everything is cooked here and handed over the pass.', [3.7, 11.9, 7.6, 13.4], [4.2, 12.0, 7.8, 13.6], -.10],
  [1, 'Upper lounge', 'Small tables along the big front window, and sofas along the side wall.', [-7.2, 2.3, 4, -1.4], [-5.4, 2.4, 6, -1.0], -.07],
  [1, 'Private room', 'One oval table for eight, behind its own door.', [-4.4, 4.0, -6.6, 7.4], [-4.5, 5.0, -7.0, 7.2], -.10],
  [2, 'Roof terrace', 'Tables and woven sofas in the open air, over the street.', [-.5, 7.2, -4, -1], [1.5, 6.6, -4, -1.5], -.07],
  [0, 'That was the tour', 'Now look around by yourself. The doors open, and the stairs go up to the roof.', [4, -15, 1, 0], [9, -18.5, 0, 0], .16],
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
  function walk() { const last = n === STOPS.length - 1; if (still) return; end(); if (last) enter(0, 6, -8.5, 0); else { const p = near(S.x, S.y); if (p) [S.x, S.y] = p; } hint('Drag to look, and walk or tap the floor to move'); }
  const next = () => { if (n < STOPS.length - 1) stop(n + 1); }, back = () => { if (n) stop(n - 1); };
  $('tour-next').onclick = next; $('tour-back').onclick = back; $('tour-play').onclick = () => play(!playing); $('tour-walk').onclick = walk; $('tour-shut').onclick = () => { end(); leave(); };
  return { start, end, frame, walk, pause: () => play(false), stop, get n() { return n; }, get playing() { return playing; },
    key(k) { if (k === 'arrowright') next(); else if (k === 'arrowleft') back(); else if (k === ' ') play(!playing); else if (k === 'escape') $('tour-shut').onclick(); else if (/^[wasd]$/.test(k)) { walk(); return false; } else return false; return true; },
    tick(dt) { if (still || !playing) return false; t += dt / LONG; dots.children[n].style.setProperty('--k', Math.min(1, t)); if (t >= 1) { if (n < STOPS.length - 1) next(); else play(false); return false; } pose(calm ? .5 : ease(t)); return !calm; } };
}
