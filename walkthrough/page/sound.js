// The sounds of the hotel: a fountain, quiet music and the bell of the lift. Nothing is loaded or played before somebody asks for it.
// `where` gives the level, the kind of room and the place you stand at, or null while you look at the hotel from outside.
const EDGE = .25, LONG = { fountain: 9, 'lobby-music': 16 * 4 * 60 / 69 }, FOUNTAIN = [.1, 16.9];
const MUSIC = { lobby: 1, reception: 1, restaurant: .62, stairs_way: .3, roof_lounge: .7, lounge: .7, library: .55, spa: .6, massage: .55, corridor: .16 };
export function sounds(where) {
  let ctx = null, on = false, parts = {}, last = -9, asked = null;
  async function load() {
    ctx = new (window.AudioContext || window.webkitAudioContext)(); const all = ctx.createGain(); all.connect(ctx.destination); parts.all = all;
    const get = async k => { const r = await fetch(`sounds/${k}.mp3`); if (!r.ok) throw new Error(`The sound ${k} did not load`); return ctx.decodeAudioData(await r.arrayBuffer()); };
    const loop = async k => { const b = await get(k), s = ctx.createBufferSource(), f = ctx.createBiquadFilter(), g = ctx.createGain(); s.buffer = b; s.loop = true; s.loopStart = EDGE; s.loopEnd = EDGE + LONG[k]; f.type = 'lowpass'; f.frequency.value = 18000; g.gain.value = 0; s.connect(f).connect(g).connect(all); s.start(0, EDGE); parts[k] = { f, g, want: 0 }; };
    await Promise.all([loop('fountain'), loop('lobby-music'), get('lift-bell').then(b => { parts.bell = b; })]);
  }
  function set(k, loud, tone) { const p = parts[k]; if (!p) return; const id = loud.toFixed(3) + tone; if (p.want === id) return; p.want = id; const t = ctx.currentTime; p.g.gain.setTargetAtTime(loud, t, .45); p.f.frequency.setTargetAtTime(tone, t, .3); }
  const me = {
    get on() { return on; }, get parts() { return parts; }, get ctx() { return ctx; },
    async turn(to) { on = to; if (to) { try { asked ||= load(); await Promise.all([asked, ctx.resume()]); } catch (e) { asked = null; ctx?.close(); ctx = null; parts = {}; on = false; throw e; } } else if (ctx) { me.tick(); setTimeout(() => { if (!on) ctx?.suspend(); }, 900); } },
    bell() { if (!on || !parts.bell || ctx.currentTime - last < 2.5) return; last = ctx.currentTime; const s = ctx.createBufferSource(), g = ctx.createGain(); s.buffer = parts.bell; g.gain.value = .30; s.connect(g).connect(parts.all); s.start(); },
    tick() {
      if (!ctx) return; const w = on && !document.hidden ? where() : null; let music = 0, tone = 18000, water = 0, wet = 18000;
      if (w) {
        const far = Math.hypot(w.x - FOUNTAIN[0], w.y - FOUNTAIN[1]), lift = /^lift_/.test(w.cell); music = lift ? .8 : MUSIC[w.cell] ?? 0; if (/^(stairs_way|corridor)$/.test(w.cell)) tone = 1400;
        if (w.level === 0) { if (w.cell === 'courtyard') water = Math.min(1, 1.25 / (1 + (far / 4) ** 2)); else if (/^(courtyard_way|stairs_way|stairs)$/.test(w.cell)) { water = .22; wet = 1300; } else if (w.cell === 'outside' && w.y > -12 && Math.abs(w.x) < 4) { music = .22; tone = 900; } }
      }
      set('lobby-music', music * .20, tone); set('fountain', water * .34, wet);
    } };
  document.addEventListener('visibilitychange', () => me.tick());
  return me;
}
