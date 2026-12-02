// The chariot as a 3D model (Sutram Reel; tools/reel/chariot.py builds the page and films it).
// Sumant, Tue 1 Dec 2026 6:42 PM: "create a just one post animation of chariot, break it down like how you would make a 3D and put it
// together, and tell which one is self, which one is Atman, which one is mind, which one is intellect, and which one is observer,
// and which one is ego ... through famous Mahabharata, one picture". He chose Krishna, the driver, for the Atman; his grip on the
// reins is the intellect; Arjuna is the I. Body = chariot, senses = horses, mind = reins, objects = road (Katha Upanishad 1.3.3-4).
// Everything is built from simple shapes, so it reads as a model. window.__fab(t) sets the picture for time t (seconds) and draws.
(function () {
const T = THREE, W = 1080, H = 1920;
const renderer = new T.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(window.__DPR || 1); renderer.setSize(W, H);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = T.PCFSoftShadowMap;
renderer.outputColorSpace = T.SRGBColorSpace; renderer.toneMapping = T.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.05;
document.getElementById('stage').appendChild(renderer.domElement);
const scene = new T.Scene();
const camera = new T.PerspectiveCamera(32, W / H, 0.1, 200);

// light: a soft sky, a warm sun from the front left, a little fill from behind
scene.add(new T.HemisphereLight(0xFFF8EC, 0xD9CDB8, 1.15));
const sun = new T.DirectionalLight(0xFFF0DA, 2.1); sun.position.set(-6, 11, 7); sun.castShadow = true;
sun.shadow.mapSize.set(2048, 2048); Object.assign(sun.shadow.camera, { left: -8, right: 8, top: 8, bottom: -8, near: 1, far: 40 });
sun.shadow.radius = 6; sun.shadow.bias = -0.0005; scene.add(sun);
const back = new T.DirectionalLight(0xE6EEF6, 0.55); back.position.set(6, 5, -6); scene.add(back);

const M = (c, o = {}) => new T.MeshStandardMaterial(Object.assign({ color: c, roughness: 0.72, metalness: 0.0 }, o));
const COL = { horse: 0xFBF7EE, mane: 0xD9CFBE, hoof: 0x6B6259, eye: 0x2B2622, body: 0xF2CDAE, trim: 0xB4643F, gold: 0xD9A441,
  wheel: 0xA85A38, flag: 0xD9772E, kskin: 0x6F8FC4, kdhoti: 0xE8C35A, askin: 0xE2B48C, acloth: 0xF6F0E4, bow: 0x5B3A22,
  rein: 0xB4643F, road: 0xDCE5D3, roadline: 0xB9C9B0, feather: 0x2F8F7A };
const mesh = (g, m, x = 0, y = 0, z = 0) => { const o = new T.Mesh(g, m); o.position.set(x, y, z); o.castShadow = true; o.receiveShadow = true; return o; };
const rod = (a, b, r0, r1, m) => {   // a cylinder from point a to point b
  const A = new T.Vector3(...a), B = new T.Vector3(...b), d = B.clone().sub(A), L = d.length();
  const o = mesh(new T.CylinderGeometry(r1, r0, L, 16), m); o.position.copy(A.clone().add(B).multiplyScalar(0.5));
  o.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), d.normalize()); return o; };

// ---------- the road: the world of objects ----------
const road = new T.Group();
{ const g = new T.PlaneGeometry(40, 3.4); g.rotateX(-Math.PI / 2); const r = mesh(g, M(COL.road, { roughness: 0.95 }), -2, 0.002, 0); r.castShadow = false; road.add(r);
  for (let x = -18; x < 18; x += 1.5) { const d = new T.PlaneGeometry(0.7, 0.07); d.rotateX(-Math.PI / 2); const m = mesh(d, M(COL.roadline, { roughness: 1 }), x, 0.004, 0); m.castShadow = false; road.add(m); } }
const ground = new T.Mesh(new T.PlaneGeometry(80, 80).rotateX(-Math.PI / 2), new T.ShadowMaterial({ opacity: 0.16 })); ground.receiveShadow = true; scene.add(ground);

// ---------- the chariot: the body ----------
const chariot = new T.Group();
{ const body = M(COL.body), trim = M(COL.trim), gold = M(COL.gold, { roughness: 0.45, metalness: 0.25 });
  chariot.add(mesh(new T.BoxGeometry(1.75, 0.09, 1.32), body, 0.05, 1.0, 0));                  // floor
  const prof = new T.Shape(); prof.moveTo(-0.82, 1.04); prof.quadraticCurveTo(-1.0, 1.36, -0.94, 1.72); prof.lineTo(-0.78, 1.66);
  prof.quadraticCurveTo(-0.2, 1.46, 0.9, 1.5); prof.lineTo(0.9, 1.04); prof.lineTo(-0.82, 1.04);
  for (const z of [-0.66, 0.61]) { const g = new T.ExtrudeGeometry(prof, { depth: 0.05, bevelEnabled: true, bevelSize: 0.015, bevelThickness: 0.015, bevelSegments: 2, curveSegments: 24 }); chariot.add(mesh(g, body, 0, 0, z)); }
  const front = new T.Shape(); front.moveTo(-0.66, 1.04); front.lineTo(0.66, 1.04); front.lineTo(0.66, 1.66); front.quadraticCurveTo(0, 1.82, -0.66, 1.66); front.lineTo(-0.66, 1.04);
  { const g = new T.ExtrudeGeometry(front, { depth: 0.05, bevelEnabled: false, curveSegments: 24 }); const f = mesh(g, body); f.rotation.y = Math.PI / 2; f.position.set(-0.86, 0, 0); f.rotation.z = 0; chariot.add(f); }
  for (const z of [-0.66, 0.66]) chariot.add(rod([-0.95, 1.72, z], [0.9, 1.52, z], 0.03, 0.03, trim));      // rails
  chariot.add(rod([-0.95, 1.72, -0.66], [-0.95, 1.72, 0.66], 0.03, 0.03, trim));
  for (const z of [-0.69, 0.69]) for (let x = -0.6; x < 0.9; x += 0.3) chariot.add(mesh(new T.SphereGeometry(0.035, 12, 8), gold, x, 1.3, z));   // studs
  // wheels: twelve spokes, a gold hub
  for (const z of [-0.84, 0.84]) {
    const w = new T.Group(); w.position.set(0.2, 0.8, z); w.userData.wheel = true;
    w.add(mesh(new T.TorusGeometry(0.78, 0.055, 14, 64), M(COL.wheel)));
    w.add(mesh(new T.TorusGeometry(0.68, 0.018, 8, 64), gold));
    for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; w.add(rod([0.1 * Math.cos(a), 0.1 * Math.sin(a), 0], [0.74 * Math.cos(a), 0.74 * Math.sin(a), 0], 0.022, 0.018, M(COL.wheel))); }
    const hub = mesh(new T.CylinderGeometry(0.12, 0.12, 0.16, 24), gold); hub.rotation.x = Math.PI / 2; w.add(hub);
    chariot.add(w); }
  chariot.add(rod([0.2, 0.8, -0.9], [0.2, 0.8, 0.9], 0.04, 0.04, trim));                              // axle
  chariot.add(rod([-0.9, 1.0, 0], [-2.3, 1.18, 0], 0.06, 0.045, trim));                                // pole
  chariot.add(rod([-2.34, 1.18, -1.2], [-2.34, 1.18, 1.2], 0.04, 0.04, trim));                           // the bar the horses pull
  // the flag
  chariot.add(rod([0.78, 1.0, -0.5], [0.78, 3.15, -0.5], 0.025, 0.02, gold));
  const fl = new T.Shape(); fl.moveTo(0, 0); fl.lineTo(-0.85, -0.2); fl.lineTo(0, -0.45); fl.lineTo(0, 0);
  const flag = mesh(new T.ShapeGeometry(fl), M(COL.flag, { side: T.DoubleSide })); flag.position.set(0.78, 3.12, -0.5); chariot.add(flag);
}

// ---------- the horses: the five senses ----------
const horses = new T.Group(), mouths = [];
function horse(phase, headUp) {
  const h = new T.Group(), skin = M(COL.horse, { roughness: 0.6 }), mane = M(COL.mane), hoofM = M(COL.hoof);
  const bodyG = new T.CapsuleGeometry(0.25, 0.8, 10, 20); const b = mesh(bodyG, skin, 0, 1.14, 0); b.rotation.z = Math.PI / 2; b.scale.set(1, 1, 0.92); h.add(b);
  h.add(mesh(new T.SphereGeometry(0.27, 20, 16), skin, -0.42, 1.2, 0));                              // chest
  h.add(mesh(new T.SphereGeometry(0.27, 20, 16), skin, 0.42, 1.18, 0));                              // haunch
  const neckTop = [-0.86, 1.78 + headUp, 0];
  h.add(rod([-0.5, 1.28, 0], neckTop, 0.17, 0.11, skin));                                             // neck
  const head = mesh(new T.CapsuleGeometry(0.095, 0.32, 8, 16), skin); head.position.set(-1.0, 1.7 + headUp, 0); head.rotation.z = 2.15; h.add(head);
  const muzzle = mesh(new T.SphereGeometry(0.1, 16, 12), skin, -1.14, 1.58 + headUp, 0); muzzle.scale.set(1, 0.85, 0.9); h.add(muzzle);
  for (const z of [-0.06, 0.06]) { const e = mesh(new T.ConeGeometry(0.035, 0.13, 10), skin, -0.86, 1.92 + headUp, z); e.rotation.z = 0.3; h.add(e);
    h.add(mesh(new T.SphereGeometry(0.016, 10, 8), M(COL.eye), -0.95, 1.8 + headUp, z * 1.55)); }
  const gold = M(COL.gold, { roughness: 0.4, metalness: 0.3 });
  h.add(mesh(new T.SphereGeometry(0.055, 14, 10), M(COL.trim, { roughness: 0.8 }), -0.8, 1.97 + headUp, 0));   // a tuft between the ears
  const band = mesh(new T.TorusGeometry(0.1, 0.014, 6, 20), gold, -0.99, 1.7 + headUp, 0); band.rotation.y = Math.PI / 2; band.rotation.x = 0.6; h.add(band);
  const cap = mesh(new T.CylinderGeometry(0.31, 0.31, 0.46, 24, 1, true, -Math.PI * 0.5, Math.PI), M(COL.trim, { side: T.DoubleSide, roughness: 0.8 }), 0.02, 1.16, 0);
  cap.rotation.z = Math.PI / 2; cap.rotation.y = Math.PI / 2; h.add(cap);
  for (const x of [-0.21, 0.25]) { const b = mesh(new T.TorusGeometry(0.31, 0.015, 6, 24, Math.PI), gold, x, 1.16, 0); b.rotation.y = Math.PI / 2; h.add(b); }
  const mn = rod([-0.46, 1.42, 0], [-0.84, 1.88 + headUp, 0], 0.05, 0.035, mane); mn.position.y += 0.04; mn.scale.z = 0.5; h.add(mn);
  const tail = new T.TubeGeometry(new T.CatmullRomCurve3([new T.Vector3(0.62, 1.28, 0), new T.Vector3(0.82, 1.2, 0), new T.Vector3(0.9, 0.95, 0), new T.Vector3(0.86, 0.72, 0)]), 20, 0.045, 8);
  h.add(mesh(tail, mane));
  // legs: a hip, a knee, a hoof; a gallop with each leg at its own phase
  const legs = [];
  for (const [x, z, front, ph] of [[-0.42, 0.13, 1, 0], [-0.36, -0.13, 1, 0.5], [0.4, 0.13, 0, 0.25], [0.46, -0.13, 0, 0.75]]) {
    const hip = new T.Group(); hip.position.set(x, 1.0, z);
    const up = rod([0, 0, 0], [0, -0.46, 0], 0.065, 0.05, skin); hip.add(up);
    const knee = new T.Group(); knee.position.set(0, -0.46, 0); hip.add(knee);
    knee.add(rod([0, 0, 0], [0, -0.44, 0], 0.045, 0.035, skin)); knee.add(mesh(new T.CylinderGeometry(0.05, 0.055, 0.07, 12), hoofM, 0, -0.47, 0));
    h.add(hip); legs.push({ hip, knee, front, ph: ph + phase });
  }
  h.userData.legs = legs;
  h.userData.mouth = new T.Vector3(-1.16, 1.6 + headUp, 0);
  return h;
}
function pose(h, t, run) {   // a gallop: run 0 = standing still in the picture's pose, 1 = running
  for (const L of h.userData.legs) {
    const a = 2 * Math.PI * (L.ph + t * 1.6 * run);
    const base = L.front ? [0.55, -1.1] : [-0.35, 0.4];                 // the still pose: forelegs lifted, hind legs pushing
    const swing = L.front ? [0.5 * Math.sin(a), -0.7 * Math.max(0, Math.sin(a + 0.6))] : [0.45 * Math.sin(a), 0.6 * Math.max(0, Math.sin(a - 0.4))];
    L.hip.rotation.z = (1 - run) * base[0] * (L.ph % 1 < 0.3 ? 1 : 0.45) + run * swing[0];
    L.knee.rotation.z = (1 - run) * base[1] * (L.ph % 1 < 0.3 ? 1 : 0.4) + run * swing[1];
  }
}
const HZ = [-1.0, -0.5, 0, 0.5, 1.0], HX = [-3.05, -3.2, -3.35, -3.2, -3.05];
for (let i = 0; i < 5; i++) { const h = horse(i * 0.17, [0.06, -0.02, 0.08, 0, 0.04][i]); h.position.set(HX[i], 0, HZ[i]); h.rotation.y = [0.05, 0.02, 0, -0.02, -0.05][i]; horses.add(h); }

// ---------- Krishna: the Atman, the one who sees and guides; his grip on the reins: the intellect ----------
const krishna = new T.Group(), grip = new T.Group();
const HANDS = [new T.Vector3(-1.02, 1.62, 0.1), new T.Vector3(-1.02, 1.62, -0.1)];
{ const skin = M(COL.kskin, { roughness: 0.55 }), dhoti = M(COL.kdhoti, { roughness: 0.65 }), gold = M(COL.gold, { roughness: 0.4, metalness: 0.3 });
  krishna.add(mesh(new T.CylinderGeometry(0.2, 0.3, 0.5, 24), dhoti, -0.56, 1.3, 0));
  const torso = mesh(new T.CapsuleGeometry(0.16, 0.28, 8, 20), skin, -0.58, 1.74, 0); torso.scale.set(0.9, 1, 1.1); krishna.add(torso);
  krishna.add(mesh(new T.SphereGeometry(0.14, 24, 18), skin, -0.6, 2.1, 0));
  krishna.add(mesh(new T.CylinderGeometry(0.1, 0.13, 0.13, 20), gold, -0.6, 2.25, 0));
  krishna.add(mesh(new T.ConeGeometry(0.07, 0.14, 16), gold, -0.6, 2.38, 0));
  const fe = mesh(new T.SphereGeometry(0.1, 16, 12), M(COL.feather), -0.52, 2.42, 0); fe.scale.set(0.35, 1.6, 0.9); fe.rotation.z = -0.5; krishna.add(fe);
  krishna.add(mesh(new T.SphereGeometry(0.03, 10, 8), M(0x2A4E8C), -0.49, 2.5, 0.07));
  krishna.add(rod([-0.58, 1.86, 0.18], [-0.82, 1.66, 0.16], 0.055, 0.05, skin));             // upper arms
  krishna.add(rod([-0.58, 1.86, -0.18], [-0.82, 1.66, -0.16], 0.055, 0.05, skin));
  grip.add(rod([-0.82, 1.66, 0.16], HANDS[0].toArray(), 0.05, 0.045, skin));                 // forearms and hands: the grip
  grip.add(rod([-0.82, 1.66, -0.16], HANDS[1].toArray(), 0.05, 0.045, skin));
  for (const p of HANDS) grip.add(mesh(new T.SphereGeometry(0.055, 14, 10), skin, p.x, p.y, p.z));
}
// a light at his heart: the seer
const glowTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d');
  const r = g.createRadialGradient(64, 64, 0, 64, 64, 64); r.addColorStop(0, 'rgba(255,246,220,1)'); r.addColorStop(0.35, 'rgba(246,227,176,.55)'); r.addColorStop(1, 'rgba(246,227,176,0)');
  g.fillStyle = r; g.fillRect(0, 0, 128, 128); return new T.CanvasTexture(c); })();
const atman = new T.Group();
{ const core = new T.Mesh(new T.SphereGeometry(0.06, 20, 14), new T.MeshBasicMaterial({ color: 0xFFE7A8 })); core.position.set(-0.74, 1.8, 0); atman.add(core);
  const s = new T.Sprite(new T.SpriteMaterial({ map: glowTex, transparent: true, depthWrite: false, opacity: 0.95 })); s.scale.set(0.9, 0.9, 1); s.position.copy(core.position); atman.add(s); atman.userData.sprite = s; }
const gripGlow = new T.Group();
{ for (const p of HANDS) { const s = new T.Sprite(new T.SpriteMaterial({ map: glowTex, transparent: true, depthWrite: false, opacity: 0.0 })); s.scale.set(0.45, 0.45, 1); s.position.copy(p); gripGlow.add(s); } }
grip.add(gripGlow);
krishna.add(atman);

// ---------- Arjuna: the I ----------
const arjuna = new T.Group();
{ const skin = M(COL.askin, { roughness: 0.55 }), cloth = M(COL.acloth), gold = M(COL.gold, { roughness: 0.4, metalness: 0.3 });
  arjuna.add(mesh(new T.CylinderGeometry(0.2, 0.3, 0.8, 24), cloth, 0.32, 1.45, 0));
  const torso = mesh(new T.CapsuleGeometry(0.17, 0.32, 8, 20), skin, 0.32, 2.05, 0); torso.scale.set(0.9, 1, 1.1); arjuna.add(torso);
  arjuna.add(mesh(new T.SphereGeometry(0.15, 24, 18), skin, 0.31, 2.44, 0));
  arjuna.add(mesh(new T.CylinderGeometry(0.11, 0.14, 0.14, 20), gold, 0.31, 2.6, 0));
  arjuna.add(mesh(new T.ConeGeometry(0.075, 0.15, 16), gold, 0.31, 2.74, 0));
  arjuna.add(rod([0.32, 2.2, 0.2], [0.24, 1.78, 0.26], 0.055, 0.05, skin));
  arjuna.add(rod([0.32, 2.2, -0.2], [0.2, 1.8, -0.3], 0.055, 0.05, skin));
  const bow = mesh(new T.TorusGeometry(0.62, 0.022, 8, 40, 2.3), M(COL.bow)); bow.position.set(0.12, 1.7, -0.34); bow.rotation.z = Math.PI / 2 + 0.2 - 1.15; arjuna.add(bow);   // lowered
}

// ---------- the reins: the mind ----------
const reins = new T.Group();
function buildReins() {
  while (reins.children.length) reins.remove(reins.children[0]);
  horses.updateMatrixWorld(true);
  horses.children.forEach((h, i) => {
    const m = h.userData.mouth.clone().applyMatrix4(h.matrix);   // in the picture's frame (the horses' group sits at its place)
    const a = HANDS[i % 2].clone(), mid = a.clone().lerp(m, 0.5); mid.y -= 0.22;
    reins.add(mesh(new T.TubeGeometry(new T.QuadraticBezierCurve3(a, mid, m), 40, 0.014, 6), M(COL.rein, { roughness: 0.5 })));
  });
}

// ---------- the parts, and where each one waits in the exploded view ----------
const PARTS = { road, chariot, horses, reins, arjuna, krishna, grip };
const APART = { road: [0, -1.9, 0], chariot: [0.9, 0, 0.6], horses: [-0.8, -0.1, -0.4], reins: [-0.4, 1.3, -0.2], arjuna: [0.6, 2.45, 0.7], krishna: [-0.3, 2.75, -0.6], grip: [-0.8, 1.95, -1.0] };
for (const k in PARTS) scene.add(PARTS[k]);
pose_all(0, 0); buildReins();
function pose_all(t, run) { horses.children.forEach(h => pose(h, t, run)); }

const fade = (g, a) => g.traverse(o => { if (o.material) { const ms = Array.isArray(o.material) ? o.material : [o.material]; ms.forEach(m => { m.transparent = a < 0.999 || m.map === glowTex; m.opacity = m.map === glowTex ? m.opacity : a; }); } });
// per part: u (0 home, 1 apart) and a (opacity); camera: orbit angle and distance; extras
window.__state = function (S) {
  for (const k in PARTS) { const [u, a] = S.parts[k] || [0, 1]; const d = APART[k]; PARTS[k].position.set(d[0] * u, d[1] * u, d[2] * u); PARTS[k].visible = a > 0.003; fade(PARTS[k], a); }
  ground.visible = (S.parts.road || [0, 1])[1] > 0.5 && (S.parts.road || [0, 1])[0] < 0.2;
  pose_all(S.t || 0, S.run || 0);
  chariot.children.forEach(c => { if (c.userData.wheel) c.rotation.z = (S.roll || 0); });
  road.children.forEach((c, i) => { if (i > 0) c.position.x = ((-18 + (i - 1) * 1.5 + (S.roadshift || 0)) % 36 + 36) % 36 - 18; });
  atman.userData.sprite.material.opacity = S.light == null ? 0.95 : S.light;
  gripGlow.children.forEach(s => s.material.opacity = S.gripglow || 0);
  const az = (S.az == null ? 70 : S.az) * Math.PI / 180, el = (S.el == null ? 13 : S.el) * Math.PI / 180, r = S.dist || 15, tg = S.target || [-2.1, 1.4, 0];
  camera.position.set(tg[0] - r * Math.cos(el) * Math.sin(az), tg[1] + r * Math.sin(el), tg[2] + r * Math.cos(el) * Math.cos(az));
  camera.lookAt(new T.Vector3(...tg)); camera.updateMatrixWorld(true);
  renderer.render(scene, camera);
};
// where a part's label points: a 3D anchor in the part's own frame, projected to the screen
const ANCH = { road: [-5.2, 0.02, 1.2], chariot: [0.75, 1.22, 0.66], horses: [-3.55, 1.25, 1.12], reins: [-1.55, 1.56, 0.32], arjuna: [0.31, 2.5, 0.15], krishna: [-0.6, 2.12, 0.15], grip: [-1.02, 1.62, 0.12], atman: [-0.74, 1.8, 0.05] };
window.__anchor = function (k) { const g = PARTS[k === 'atman' ? 'krishna' : k]; const p = new T.Vector3(...ANCH[k]).add(g.position).project(camera); return [(p.x + 1) / 2 * W, (1 - p.y) / 2 * H]; };
// labels: [{k, a, x, y, side, t1, t2}] (x, y where the words sit; side 'l' or 'r' says which way they read from the line)
const ov = document.getElementById('ov');
window.__labels = function (L) {
  let svg = '', html = '';
  for (const l of L) { if (!(l.a > 0.003)) continue; const [ax, ay] = window.__anchor(l.k);
    // the line runs from the part to the end of a short rule beside the words (px, py)
    svg += `<path d="M${ax.toFixed(1)},${ay.toFixed(1)} L${l.px.toFixed(1)},${l.py.toFixed(1)}" stroke="#A9813A" stroke-width="2" fill="none" opacity="${(0.85 * l.a).toFixed(3)}"/>`
         + `<circle cx="${ax.toFixed(1)}" cy="${ay.toFixed(1)}" r="7" fill="#FFFDF8" stroke="#A9813A" stroke-width="2.6" opacity="${l.a.toFixed(3)}"/>`
         + `<circle cx="${l.px.toFixed(1)}" cy="${l.py.toFixed(1)}" r="3.5" fill="#A9813A" opacity="${l.a.toFixed(3)}"/>`;
    html += `<div class="lb" style="${l.side === 'l' ? 'left' : 'right'}:${(l.side === 'l' ? l.x : W - l.x).toFixed(1)}px;top:${l.y.toFixed(1)}px;text-align:${l.side === 'l' ? 'left' : 'right'};opacity:${l.a.toFixed(3)}">`
          + `<div class="k">${l.t1}</div><div class="v">${l.t2}</div></div>`; }
  ov.innerHTML = `<svg width="${W}" height="${H}" style="position:absolute;left:0;top:0">${svg}</svg>` + html;
};
window.__ready = true;
})();
