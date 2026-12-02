// The chariot, second build: the whole Reel, filmed frame by frame by tools/reel/chariot_reel.py.
// Sumant, Tue 1 Dec 2026 6:42 PM: "create a just one post animation of chariot, break it down like how you would make a 3D and put it
// together, and tell which one is self, which one is Atman, which one is mind, which one is intellect, and which one is observer,
// and which one is ego ... through famous Mahabharata, one picture". He chose Krishna, the driver, for the Atman, the observer who
// guides; his grip on the reins is the intellect; Arjuna is the I. 7:10 PM, after seeing two stills of the first build: "I don't need
// a [still] ... I need a whole video ... do a better job at animation ... very low quality". So: sculpted shapes, porcelain and gold,
// a room light for reflections, soft shadows, ambient occlusion, a glow for the light; horses that gallop; one continuous film.
import * as T from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { GTAOPass } from 'three/addons/postprocessing/GTAOPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';

const W = 1080, H = 1920, Q = new URLSearchParams(location.search);
const renderer = new T.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
renderer.setPixelRatio(1); renderer.setSize(W, H);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = T.PCFSoftShadowMap;
renderer.toneMapping = T.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.0;
document.getElementById('stage').prepend(renderer.domElement);

const scene = new T.Scene();
const camera = new T.PerspectiveCamera(30, W / H, 0.1, 200);
// the paper: Sutram's cream, a blush at the top left, a cool tint at the bottom right
{ const c = document.createElement('canvas'); c.width = 540; c.height = 960; const g = c.getContext('2d');
  g.fillStyle = '#F8F2E7'; g.fillRect(0, 0, 540, 960);
  let r = g.createRadialGradient(70, 60, 0, 70, 60, 520); r.addColorStop(0, 'rgba(246,206,184,.55)'); r.addColorStop(1, 'rgba(246,206,184,0)'); g.fillStyle = r; g.fillRect(0, 0, 540, 960);
  r = g.createRadialGradient(500, 930, 0, 500, 930, 520); r.addColorStop(0, 'rgba(200,220,238,.6)'); r.addColorStop(1, 'rgba(200,220,238,0)'); g.fillStyle = r; g.fillRect(0, 0, 540, 960);
  r = g.createRadialGradient(270, 380, 0, 270, 380, 600); r.addColorStop(0, 'rgba(255,253,248,.7)'); r.addColorStop(1, 'rgba(255,253,248,0)'); g.fillStyle = r; g.fillRect(0, 0, 540, 960);
  const tx = new T.CanvasTexture(c); tx.colorSpace = T.SRGBColorSpace; scene.background = tx; }
scene.fog = new T.Fog(0xF3ECDF, 22, 48);
const pmrem = new T.PMREMGenerator(renderer);
scene.environment = pmrem.fromScene(new RoomEnvironment(renderer), 0.04).texture;

// light: a warm sun from the front left, a cool fill, a rim from behind
const hemi = new T.HemisphereLight(0xFFF6E8, 0xCFC2AE, 0.55); scene.add(hemi);
const sun = new T.DirectionalLight(0xFFEBD2, 1.9); sun.position.set(-7, 12, 9); sun.castShadow = true;
sun.shadow.mapSize.set(2048, 2048); Object.assign(sun.shadow.camera, { left: -9, right: 9, top: 9, bottom: -9, near: 1, far: 50 });
sun.shadow.radius = 5; sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.02; scene.add(sun); scene.add(sun.target);
const rim = new T.DirectionalLight(0xE4EEFA, 1.1); rim.position.set(8, 6, -8); scene.add(rim);

// ---------------- materials ----------------
const porcelain = c => new T.MeshPhysicalMaterial({ color: c, roughness: 0.34, metalness: 0, clearcoat: 0.55, clearcoatRoughness: 0.28, envMapIntensity: 0.9 });
const satin = (c, r = 0.55) => new T.MeshPhysicalMaterial({ color: c, roughness: r, metalness: 0, sheen: 0.6, sheenRoughness: 0.5, sheenColor: new T.Color(0xFFF4DE), envMapIntensity: 0.6 });
const GOLD = new T.MeshStandardMaterial({ color: 0xD8A94E, metalness: 0.92, roughness: 0.28, envMapIntensity: 1.2 });
const MAT = {
  horse: porcelain(0xFBF8F1), mane: porcelain(0xEFE6D6), hoof: new T.MeshStandardMaterial({ color: 0x8A7A68, roughness: 0.5 }),
  eye: new T.MeshStandardMaterial({ color: 0x2A2520, roughness: 0.2 }), cloth: satin(0xC2603E), body: porcelain(0xF6E7D6),
  panel: porcelain(0xF3DCC4), lacquer: new T.MeshPhysicalMaterial({ color: 0xA9472C, roughness: 0.32, clearcoat: 0.8, clearcoatRoughness: 0.2 }),
  ivory: porcelain(0xF7F1E6), kskin: new T.MeshPhysicalMaterial({ color: 0x6C8FCB, roughness: 0.42, clearcoat: 0.35, clearcoatRoughness: 0.4, sheen: 0.3, sheenColor: new T.Color(0xBFD3F2) }),
  askin: new T.MeshPhysicalMaterial({ color: 0xE2B48D, roughness: 0.45, clearcoat: 0.3, clearcoatRoughness: 0.4 }),
  yellow: satin(0xE9BE4E, 0.45), white: satin(0xF8F3EA, 0.5), hair: new T.MeshStandardMaterial({ color: 0x26304A, roughness: 0.6 }),
  flag: new T.MeshStandardMaterial({ color: 0xE07B2E, roughness: 0.6, side: T.DoubleSide }), rein: new T.MeshStandardMaterial({ color: 0xB4643F, roughness: 0.45 }),
  road: new T.MeshStandardMaterial({ color: 0xD2DDC6, roughness: 0.95 }), ground: new T.MeshStandardMaterial({ color: 0xECE1CE, roughness: 1 }),
  wood: porcelain(0xF0E2CF), bow: new T.MeshStandardMaterial({ color: 0x6B4426, roughness: 0.45 }),
};
const mesh = (g, m, x = 0, y = 0, z = 0) => { const o = new T.Mesh(g, m); o.position.set(x, y, z); o.castShadow = true; o.receiveShadow = true; return o; };
const sm = (a, b, t) => { t = Math.min(1, Math.max(0, (t - a) / (b - a))); return t * t * (3 - 2 * t); };
const lin = (a, b, t) => Math.min(1, Math.max(0, (t - a) / (b - a)));
const lerp = (a, b, u) => a + (b - a) * u;

// a smooth tube along a curve whose cross-section is an ellipse that changes along the way (keys: [u, along-normal, sideways])
function taper(points, keys, segs = 64, ring = 26, capA = true, capB = true) {
  const curve = new T.CatmullRomCurve3(points.map(p => new T.Vector3(...p)), false, 'centripetal');
  const prof = u => { let k = 0; while (k < keys.length - 2 && u > keys[k + 1][0]) k++;
    const [u0, a0, b0] = keys[k], [u1, a1, b1] = keys[k + 1], v = Math.min(1, Math.max(0, (u - u0) / (u1 - u0))), e = v * v * (3 - 2 * v);
    let a = lerp(a0, a1, e), b = lerp(b0, b1, e);
    const cap = (capA ? Math.sqrt(Math.sin(Math.min(1, u / 0.07) * Math.PI / 2)) : 1) * (capB ? Math.sqrt(Math.sin(Math.min(1, (1 - u) / 0.07) * Math.PI / 2)) : 1);
    return [a * cap, b * cap]; };
  const pos = [], idx = [], Z = new T.Vector3(0, 0, 1);
  for (let i = 0; i <= segs; i++) {
    const u = i / segs, P = curve.getPointAt(u), Tg = curve.getTangentAt(u).normalize();
    let B = Z.clone(); if (Math.abs(Tg.dot(B)) > 0.92) B = new T.Vector3(1, 0, 0);
    const N = new T.Vector3().crossVectors(B, Tg).normalize(); B = new T.Vector3().crossVectors(Tg, N).normalize();
    const [a, b] = prof(u);
    for (let j = 0; j <= ring; j++) { const v = j / ring * Math.PI * 2, c = Math.cos(v), s = Math.sin(v);
      pos.push(P.x + N.x * a * c + B.x * b * s, P.y + N.y * a * c + B.y * b * s, P.z + N.z * a * c + B.z * b * s); }
  }
  for (let i = 0; i < segs; i++) for (let j = 0; j < ring; j++) { const a = i * (ring + 1) + j, b = a + ring + 1; idx.push(a, a + 1, b, b, a + 1, b + 1); }
  const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals(); return g;
}
const put = (parent, m, f) => { if (f) f(m); parent.add(m); return m; };
const lathe = (pts, seg = 48) => new T.LatheGeometry(pts.map(([r, y]) => new T.Vector2(r, y)), seg);

// ---------------- a horse: porcelain, gold bridle, a terracotta cloth ----------------
function makeHorse() {
  const h = new T.Group(), body = new T.Group(); h.add(body);
  body.add(mesh(taper([[-0.68, 1.17, 0], [-0.32, 1.22, 0], [0.12, 1.24, 0], [0.52, 1.25, 0], [0.72, 1.21, 0]],
    [[0, .19, .16], [.13, .27, .22], [.45, .285, .245], [.78, .28, .235], [1, .2, .16]]), MAT.horse));
  // the cloth over the back, with a gold hem
  const clothG = new T.CylinderGeometry(0.305, 0.305, 0.5, 40, 1, true, Math.PI / 2 - Math.PI * 0.55, Math.PI * 1.1); clothG.rotateZ(Math.PI / 2);
  put(body, mesh(clothG, MAT.cloth, 0.08, 1.235, 0), m => m.scale.set(1, 1, 0.88));
  for (const x of [-0.17, 0.33]) { const g = new T.TorusGeometry(0.307, 0.012, 8, 40, Math.PI * 1.1); g.rotateZ(Math.PI / 2 - Math.PI * 0.55); g.rotateY(Math.PI / 2);
    put(body, mesh(g, GOLD, x, 1.235, 0), m => m.scale.set(1, 1, 0.88)); }
  // neck, head, mane, ears, plume, bridle
  const neck = new T.Group(); neck.position.set(-0.47, 1.33, 0); body.add(neck);
  neck.add(mesh(taper([[0.03, -0.08, 0], [-0.13, 0.18, 0], [-0.3, 0.44, 0], [-0.43, 0.63, 0]], [[0, .21, .155], [.45, .155, .11], [1, .105, .08]], 48, 24, true, false), MAT.horse));
  neck.add(mesh(taper([[0.04, 0.12, 0], [-0.15, 0.36, 0], [-0.31, 0.57, 0], [-0.41, 0.72, 0]], [[0, .02, .012], [.2, .05, .02], [.8, .045, .018], [1, .02, .01]], 40, 12), MAT.mane));
  const head = new T.Group(); head.position.set(-0.43, 0.64, 0); neck.add(head);
  head.add(mesh(taper([[0.04, 0.03, 0], [-0.07, -0.06, 0], [-0.2, -0.2, 0], [-0.29, -0.34, 0]], [[0, .1, .082], [.3, .118, .08], [.75, .074, .064], [1, .072, .062]], 48, 24), MAT.horse));
  for (const z of [-0.05, 0.05]) { const e = mesh(new T.ConeGeometry(0.03, 0.12, 12), MAT.horse, 0.04, 0.13, z); e.rotation.z = 0.35; head.add(e);
    head.add(mesh(new T.SphereGeometry(0.016, 12, 8), MAT.eye, -0.065, -0.02, z * 1.65)); }
  const plume = mesh(new T.SphereGeometry(0.05, 16, 12), MAT.cloth, 0.03, 0.15, 0); plume.scale.set(0.8, 1.9, 0.8); plume.rotation.z = 0.5; head.add(plume);
  head.add(mesh(new T.SphereGeometry(0.02, 10, 8), GOLD, 0.0, 0.1, 0));
  for (const [x, y, r] of [[-0.2, -0.21, 0.08], [-0.03, -0.02, 0.105]]) { const g = new T.TorusGeometry(r, 0.011, 8, 28); g.rotateY(Math.PI / 2);
    put(head, mesh(g, GOLD, x, y, 0), m => { m.rotation.z = 0.84; m.scale.set(1, 1, 0.8); }); }
  { const g = new T.TorusGeometry(0.25, 0.016, 8, 32, Math.PI); g.rotateZ(Math.PI); g.rotateY(Math.PI / 2);
    put(body, mesh(g, GOLD, -0.6, 1.24, 0), m => { m.rotation.z = 0.3; m.scale.set(1, 1, 0.86); }); }
  // tail
  const tail = new T.Group(); tail.position.set(0.71, 1.25, 0); body.add(tail);
  tail.add(mesh(taper([[0, 0, 0], [0.13, -0.05, 0], [0.22, -0.26, 0], [0.2, -0.55, 0]], [[0, .055, .045], [.4, .05, .045], [1, .035, .03]], 40, 16), MAT.mane));
  // legs: hip or shoulder, then each segment hangs from the joint above it
  const legs = [];
  const SEGF = [[0.30, .085, .06], [0.34, .062, .044], [0.27, .04, .034], [0.09, .034, .04]], SEGH = [[0.32, .1, .07], [0.36, .064, .045], [0.30, .04, .034], [0.09, .034, .04]];
  for (const [x, y, z, fore, ph] of [[-0.43, 1.08, 0.13, 1, 0.45], [-0.41, 1.08, -0.13, 1, 0.57], [0.5, 1.13, 0.13, 0, 0.0], [0.52, 1.13, -0.13, 0, 0.12]]) {
    const root = new T.Group(); root.position.set(x, y, z); body.add(root);
    let parent = root; const joints = [];
    for (const [len, r0, r1] of (fore ? SEGF : SEGH)) {
      const j = new T.Group(); parent.add(j); joints.push(j);
      j.add(mesh(taper([[0, 0.02, 0], [0, -len / 2, 0], [0, -len - 0.01, 0]], [[0, r0, r0 * .85], [1, r1, r1 * .85]], 16, 14), MAT.horse));
      j.add(mesh(new T.SphereGeometry(r0 * 0.95, 14, 10), MAT.horse));
      const next = new T.Group(); next.position.y = -len; j.add(next); parent = next;
    }
    parent.add(mesh(new T.CylinderGeometry(0.045, 0.055, 0.07, 16), MAT.hoof, 0, -0.035, 0));
    legs.push({ joints, fore, ph });
  }
  h.userData = { body, neck, head, tail, legs };
  return h;
}
// a gallop: each leg swings and folds on its own phase; the body rises and pitches once a stride; run 0 is the standing pose
function poseHorse(h, t, run, ph0) {
  const { body, neck, tail, legs } = h.userData, F = 2.05;
  for (const L of legs) {
    const p = 2 * Math.PI * (L.ph + ph0 + t * F), s = Math.sin(p), f = Math.max(0, Math.sin(p - 0.5));
    const A = L.fore ? [0.33 + run * 0.55 * s, -0.33 - run * 0.35 * f, run * 1.45 * f, 0.18 - run * 0.25 * f]
                     : [-0.33 + run * 0.5 * s, 0.72 + run * 0.45 * f, -0.4 - run * 0.75 * f, 0.22 + run * 0.2 * f];
    L.joints.forEach((j, k) => j.rotation.z = A[k]);
  }
  const p = 2 * Math.PI * (ph0 + t * F);
  body.position.y = run * 0.055 * Math.cos(p); body.rotation.z = run * 0.045 * Math.sin(p + 0.6);
  neck.rotation.z = run * 0.1 * Math.sin(p + 1.1); tail.rotation.z = 0.2 + run * 0.18 * Math.sin(p + 2.0);
}

// ---------------- the chariot: ivory and gold, lacquered wheels, a canopy and a flag ----------------
const chariot = new T.Group(), wheels = [];
let flagMesh, flagBase;
{
  chariot.add(mesh(new RoundedBoxGeometry(1.8, 0.1, 1.34, 4, 0.04), MAT.body, 0.05, 1.0, 0));
  const prof = new T.Shape(); prof.moveTo(-0.84, 1.04); prof.quadraticCurveTo(-1.02, 1.3, -0.97, 1.6); prof.quadraticCurveTo(-0.9, 1.66, -0.8, 1.58);
  prof.quadraticCurveTo(-0.2, 1.46, 0.92, 1.52); prof.lineTo(0.92, 1.04); prof.lineTo(-0.84, 1.04);
  for (const z of [-0.67, 0.62]) chariot.add(mesh(new T.ExtrudeGeometry(prof, { depth: 0.05, bevelEnabled: true, bevelSize: 0.018, bevelThickness: 0.018, bevelSegments: 3, curveSegments: 32 }), MAT.panel, 0, 0, z));
  const fr = new T.Shape(); fr.moveTo(-0.66, 1.04); fr.lineTo(0.66, 1.04); fr.lineTo(0.66, 1.56); fr.quadraticCurveTo(0, 1.66, -0.66, 1.56); fr.lineTo(-0.66, 1.04);
  { const f = mesh(new T.ExtrudeGeometry(fr, { depth: 0.05, bevelEnabled: true, bevelSize: 0.015, bevelThickness: 0.015, bevelSegments: 2, curveSegments: 24 }), MAT.panel); f.rotation.y = Math.PI / 2; f.position.set(-0.86, 0, 0); chariot.add(f); }
  // gold rails and a medallion on each side
  const railC = z => new T.CatmullRomCurve3([[-0.98, 1.61, z], [-0.8, 1.59, z], [-0.2, 1.48, z], [0.92, 1.54, z]].map(p => new T.Vector3(...p)));
  for (const z of [-0.69, 0.69]) { chariot.add(mesh(new T.TubeGeometry(railC(z), 48, 0.024, 10), GOLD)); chariot.add(mesh(new T.TubeGeometry(new T.LineCurve3(new T.Vector3(-0.84, 1.05, z), new T.Vector3(0.92, 1.05, z)), 4, 0.02, 8), GOLD));
    const md = mesh(new T.TorusGeometry(0.13, 0.018, 10, 32), GOLD, 0.15, 1.3, z * 1.01); chariot.add(md);
    const md2 = mesh(new T.CircleGeometry(0.11, 32), MAT.lacquer, 0.15, 1.3, z * 1.012); if (z < 0) md2.rotation.y = Math.PI; chariot.add(md2); }
  chariot.add(mesh(new T.TubeGeometry(new T.CatmullRomCurve3([[-0.96, 1.62, -0.69], [-0.99, 1.7, 0], [-0.96, 1.62, 0.69]].map(p => new T.Vector3(...p))), 24, 0.024, 10), GOLD));
  // wheels
  for (const z of [-0.86, 0.86]) {
    const w = new T.Group(); w.position.set(0.22, 0.82, z);
    w.add(mesh(new T.TorusGeometry(0.8, 0.06, 16, 72), MAT.lacquer));
    w.add(mesh(new T.TorusGeometry(0.86, 0.022, 10, 72), GOLD));
    w.add(mesh(new T.TorusGeometry(0.7, 0.016, 8, 72), GOLD));
    for (let i = 0; i < 16; i++) { const a = i * Math.PI / 8; const s = mesh(new T.CylinderGeometry(0.018, 0.024, 0.62, 10), MAT.ivory); s.position.set(0.43 * Math.cos(a), 0.43 * Math.sin(a), 0); s.rotation.z = a - Math.PI / 2; w.add(s); }
    const hub = mesh(lathe([[0.0, -0.11], [0.13, -0.1], [0.15, -0.03], [0.15, 0.03], [0.13, 0.1], [0.0, 0.11]], 32), GOLD); hub.rotation.x = Math.PI / 2; w.add(hub);
    chariot.add(w); wheels.push(w);
  }
  chariot.add(mesh(new T.TubeGeometry(new T.LineCurve3(new T.Vector3(0.22, 0.82, -0.95), new T.Vector3(0.22, 0.82, 0.95)), 2, 0.035, 10), GOLD));
  chariot.add(mesh(new T.TubeGeometry(new T.CatmullRomCurve3([[-0.9, 1.02, 0], [-1.6, 1.08, 0], [-2.3, 1.2, 0]].map(p => new T.Vector3(...p))), 24, 0.05, 12), MAT.lacquer));
  chariot.add(mesh(new T.SphereGeometry(0.07, 16, 12), GOLD, -2.32, 1.21, 0));
  chariot.add(mesh(new T.TubeGeometry(new T.LineCurve3(new T.Vector3(-2.36, 1.2, -1.25), new T.Vector3(-2.36, 1.2, 1.25)), 2, 0.035, 10), GOLD));
  // the canopy: four slender gold pillars and a lotus dome
  for (const [x, z] of [[-0.7, -0.6], [-0.7, 0.6], [0.82, -0.6], [0.82, 0.6]]) chariot.add(mesh(new T.CylinderGeometry(0.022, 0.026, 1.95, 12), GOLD, x, 2.02, z));
  const dome = mesh(lathe([[0.02, 0.36], [0.12, 0.33], [0.4, 0.22], [0.72, 0.1], [0.86, 0.02], [0.9, -0.03], [0.86, -0.05], [0.0, -0.05]], 64), MAT.lacquer, 0.06, 3.0, 0); dome.scale.set(1.0, 1, 0.82); chariot.add(dome);
  const band = mesh(new T.TorusGeometry(0.885, 0.024, 10, 64), GOLD, 0.06, 2.97, 0); band.rotation.x = Math.PI / 2; band.scale.set(1, 0.82, 1); chariot.add(band);
  chariot.add(mesh(lathe([[0.0, 0.0], [0.06, 0.03], [0.04, 0.1], [0.07, 0.16], [0.0, 0.3]], 24), GOLD, 0.06, 3.33, 0));
  // the flag on its mast above the dome
  chariot.add(mesh(new T.CylinderGeometry(0.015, 0.018, 0.9, 10), GOLD, 0.06, 3.85, 0));
  const fsh2 = new T.Shape(); fsh2.moveTo(0, 0.2); fsh2.lineTo(-0.78, 0.2); fsh2.lineTo(-0.6, 0); fsh2.lineTo(-0.78, -0.2); fsh2.lineTo(0, -0.2); fsh2.lineTo(0, 0.2);
  const fg = new T.PlaneGeometry(0.78, 0.4, 26, 8); fg.translate(-0.39, 0, 0);
  { const q = fg.attributes.position; for (let i = 0; i < q.count; i++) { const edge = -0.6 - 0.18 * Math.abs(q.getY(i)) / 0.2; if (q.getX(i) < edge) q.setX(i, edge); } }   // a swallowtail
  flagMesh = mesh(fg, MAT.flag, 0.05, 4.1, 0); flagBase = fg.attributes.position.array.slice(); chariot.add(flagMesh);
}
function waveFlag(t, run) { const p = flagMesh.geometry.attributes.position, a = p.array;
  for (let i = 0; i < a.length; i += 3) { const x = flagBase[i], u = -x / 0.78; a[i + 2] = flagBase[i + 2] + u * (0.11 * run) * Math.sin(6 * u - t * 8); a[i + 1] = flagBase[i + 1] - u * u * 0.06 * (1 - run); }
  p.needsUpdate = true; flagMesh.geometry.computeVertexNormals(); }

// ---------------- Krishna, seated at the front: the Atman; his forearms and hands on the reins: the intellect ----------------
const krishna = new T.Group(), grip = new T.Group(), atman = new T.Group();
const HANDS = [new T.Vector3(-1.04, 1.64, 0.09), new T.Vector3(-1.04, 1.64, -0.09)];
{ const kx = -0.56;
  krishna.add(mesh(lathe([[0.0, 1.05], [0.3, 1.06], [0.31, 1.12], [0.27, 1.3], [0.2, 1.42], [0.17, 1.47], [0.0, 1.48]], 48), MAT.yellow, kx, 0, 0));
  put(krishna, mesh(new T.TorusGeometry(0.29, 0.013, 8, 48), GOLD, kx, 1.1, 0), m => m.rotation.x = Math.PI / 2);
  krishna.add(mesh(taper([[0, 1.45, 0], [0.0, 1.62, 0], [0.01, 1.8, 0], [0.0, 1.9, 0]], [[0, .15, .16], [.45, .14, .18], [.8, .1, .15], [1, .055, .055]], 32, 24, false, true), MAT.kskin).translateX(kx));
  put(krishna, mesh(new T.SphereGeometry(0.115, 32, 24), MAT.kskin, kx - 0.01, 2.01, 0), m => m.scale.set(0.95, 1.12, 0.95));
  put(krishna, mesh(new T.SphereGeometry(0.12, 32, 24, 0, Math.PI * 2, 0, Math.PI * 0.55), MAT.hair, kx + 0.02, 2.025, 0), m => m.rotation.z = -0.55);
  krishna.add(mesh(lathe([[0.0, 0.0], [0.105, 0.0], [0.11, 0.05], [0.095, 0.09], [0.1, 0.14], [0.07, 0.2], [0.045, 0.26], [0.0, 0.3]], 32), GOLD, kx, 2.1, 0));
  put(krishna, mesh(new T.TorusGeometry(0.09, 0.014, 8, 32), GOLD, kx, 1.86, 0), m => m.rotation.x = Math.PI / 2 - 0.1);
  // the peacock feather: a painted leaf with an eye
  const fc = document.createElement('canvas'); fc.width = 64; fc.height = 192; const g = fc.getContext('2d');
  let gr = g.createLinearGradient(0, 0, 0, 192); gr.addColorStop(0, '#2F8F7A'); gr.addColorStop(0.6, '#3C7FA8'); gr.addColorStop(1, '#2F8F7A'); g.fillStyle = gr; g.fillRect(0, 0, 64, 192);
  g.fillStyle = '#C9A23E'; g.beginPath(); g.ellipse(32, 46, 22, 30, 0, 0, Math.PI * 2); g.fill(); g.fillStyle = '#1F5A8C'; g.beginPath(); g.ellipse(32, 46, 14, 20, 0, 0, Math.PI * 2); g.fill();
  g.fillStyle = '#16264A'; g.beginPath(); g.ellipse(32, 44, 7, 10, 0, 0, Math.PI * 2); g.fill();
  const ftx = new T.CanvasTexture(fc); ftx.colorSpace = T.SRGBColorSpace;
  const fsh = new T.Shape(); fsh.moveTo(0, 0); fsh.quadraticCurveTo(0.07, 0.12, 0.0, 0.34); fsh.quadraticCurveTo(-0.07, 0.12, 0, 0);
  const fgeo = new T.ShapeGeometry(fsh, 24); { const uv = fgeo.attributes.uv, p = fgeo.attributes.position; for (let i = 0; i < uv.count; i++) uv.setXY(i, (p.getX(i) + 0.07) / 0.14, 1 - p.getY(i) / 0.34); }
  const feather = mesh(fgeo, new T.MeshStandardMaterial({ map: ftx, side: T.DoubleSide, roughness: 0.5 }), kx + 0.04, 2.22, 0.02); feather.rotation.z = -0.55; feather.rotation.y = 0.25; krishna.add(feather);
  // shoulders and upper arms; the forearms and hands are the grip
  for (const z of [0.16, -0.16]) { krishna.add(mesh(new T.SphereGeometry(0.068, 20, 14), MAT.kskin, kx - 0.01, 1.82, z));
    krishna.add(mesh(taper([[kx - 0.01, 1.82, z], [kx - 0.12, 1.72, z * 1.02], [kx - 0.25, 1.66, z * 0.95]], [[0, .06, .06], [1, .05, .05]], 16, 14, false, false), MAT.kskin));
    put(krishna, mesh(new T.TorusGeometry(0.056, 0.01, 8, 24), GOLD, kx - 0.13, 1.71, z), m => m.rotation.y = Math.PI / 2); }
  for (let k = 0; k < 2; k++) { const z = [0.16, -0.16][k], hd = HANDS[k];
    grip.add(mesh(new T.SphereGeometry(0.05, 16, 12), MAT.kskin, kx - 0.25, 1.66, z * 0.95));
    grip.add(mesh(taper([[kx - 0.25, 1.66, z * 0.95], [hd.x + 0.12, hd.y, hd.z * 1.2], [hd.x + 0.03, hd.y, hd.z]], [[0, .048, .048], [1, .04, .04]], 16, 14, false, false), MAT.kskin));
    grip.add(mesh(new T.SphereGeometry(0.052, 16, 12), MAT.kskin, hd.x, hd.y, hd.z)); }
  // the light at his heart: the seer
  const core = new T.Mesh(new T.SphereGeometry(0.05, 24, 16), new T.MeshStandardMaterial({ color: 0xFFE2A0, emissive: 0xFFD27A, emissiveIntensity: 3.2, roughness: 0.3 }));
  core.position.set(kx - 0.14, 1.72, 0); atman.add(core); atman.userData.core = core;
  const pl = new T.PointLight(0xFFD48A, 1.4, 2.4, 2); pl.position.copy(core.position); atman.add(pl); atman.userData.light = pl;
}

{ const KY = 0.22;   // he sits on a raised seat at the front, so he shows above the front panel
  krishna.children.forEach(c => c.position.y += KY); grip.children.forEach(c => c.position.y += KY); atman.children.forEach(c => c.position.y += KY); HANDS.forEach(h => h.y += KY);
  krishna.add(mesh(new RoundedBoxGeometry(0.62, 0.26, 0.66, 3, 0.04), MAT.lacquer, -0.5, 1.18, 0)); }

// ---------------- Arjuna, standing behind: the I ----------------
const arjuna = new T.Group();
{ const ax = 0.34;
  arjuna.add(mesh(lathe([[0.0, 1.05], [0.29, 1.06], [0.3, 1.12], [0.24, 1.4], [0.2, 1.6], [0.0, 1.61]], 48), MAT.white, ax, 0, 0));
  put(arjuna, mesh(new T.TorusGeometry(0.285, 0.014, 8, 48), GOLD, ax, 1.12, 0), m => m.rotation.x = Math.PI / 2);
  arjuna.add(mesh(taper([[0, 1.58, 0], [0, 1.78, 0], [0, 1.98, 0], [0, 2.08, 0]], [[0, .16, .17], [.5, .15, .19], [.85, .11, .16], [1, .06, .06]], 32, 24, false, true), MAT.askin).translateX(ax));
  const plate = mesh(new T.SphereGeometry(0.2, 32, 16, -Math.PI / 2, Math.PI, Math.PI * 0.28, Math.PI * 0.32), GOLD, ax - 0.02, 1.86, 0); plate.scale.set(0.82, 1.1, 0.95); arjuna.add(plate);
  put(arjuna, mesh(new T.SphereGeometry(0.12, 32, 24), MAT.askin, ax, 2.2, 0), m => m.scale.set(0.95, 1.12, 0.95));
  put(arjuna, mesh(new T.SphereGeometry(0.125, 32, 24, 0, Math.PI * 2, 0, Math.PI * 0.55), MAT.hair, ax + 0.02, 2.215, 0), m => m.rotation.z = -0.55);
  arjuna.add(mesh(lathe([[0.0, 0.0], [0.11, 0.0], [0.12, 0.06], [0.1, 0.11], [0.11, 0.17], [0.075, 0.25], [0.04, 0.33], [0.0, 0.38]], 32), GOLD, ax, 2.29, 0));
  for (const z of [0.18, -0.18]) arjuna.add(mesh(new T.SphereGeometry(0.07, 20, 14), MAT.askin, ax, 2.0, z));
  arjuna.add(mesh(taper([[ax, 2.0, 0.18], [ax - 0.02, 1.82, 0.24], [ax - 0.08, 1.66, 0.25]], [[0, .058, .058], [1, .045, .045]], 16, 14, false, true), MAT.askin));
  arjuna.add(mesh(taper([[ax, 2.0, -0.18], [ax - 0.12, 1.88, -0.27], [ax - 0.24, 1.8, -0.3]], [[0, .058, .058], [1, .045, .045]], 16, 14, false, true), MAT.askin));
  // the bow, Gandiva, held upright at his side, and a quiver on his back
  const bowC = new T.CatmullRomCurve3([[0, -0.78, 0], [-0.12, -0.4, 0], [-0.17, 0, 0], [-0.12, 0.4, 0], [0, 0.78, 0]].map(p => new T.Vector3(...p)));
  const bow = new T.Group(); bow.position.set(ax - 0.3, 1.82, -0.32); bow.rotation.y = 0.25;
  bow.add(mesh(new T.TubeGeometry(bowC, 48, 0.022, 10), MAT.bow)); bow.add(mesh(new T.CylinderGeometry(0.004, 0.004, 1.56, 6), MAT.ivory));
  bow.add(mesh(new T.SphereGeometry(0.03, 12, 8), GOLD, 0, 0.79, 0)); bow.add(mesh(new T.SphereGeometry(0.03, 12, 8), GOLD, 0, -0.79, 0)); arjuna.add(bow);
  const quiver = mesh(new T.CylinderGeometry(0.06, 0.05, 0.55, 16), MAT.lacquer, ax + 0.18, 2.02, 0.1); quiver.rotation.z = -0.35; arjuna.add(quiver);
  for (let i = 0; i < 4; i++) { const a = mesh(new T.ConeGeometry(0.018, 0.06, 8), GOLD, ax + 0.08 + i * 0.012, 2.3 + i * 0.01, 0.06 + i * 0.03); a.rotation.z = -0.35; arjuna.add(a); }
}

// ---------------- horses ----------------
const horses = [], HZ = [-1.0, -0.5, 0, 0.5, 1.0], HX = [-3.08, -3.18, -3.3, -3.18, -3.08], HPH = [0.0, 0.31, 0.62, 0.17, 0.47];
const herd = new T.Group();
for (let i = 0; i < 5; i++) { const h = makeHorse(); h.position.set(HX[i], 0, HZ[i]); h.rotation.y = [0.04, 0.02, 0, -0.02, -0.04][i]; herd.add(h); horses.push(h); }

// ---------------- reins: from his hands to each horse's bit ----------------
const reins = new T.Group(); const reinMeshes = [];
for (let i = 0; i < 5; i++) { const m = mesh(new T.BufferGeometry(), MAT.rein); m.castShadow = false; reins.add(m); reinMeshes.push(m); }
const _v = new T.Vector3();
function updateReins(t, run) {
  scene.updateMatrixWorld(true);
  horses.forEach((h, i) => {
    const bit = herd.worldToLocal(h.userData.head.localToWorld(_v.set(-0.24, -0.27, 0)).clone()).sub(h.userData.shift || new T.Vector3());
    const hand = HANDS[i < 2 ? 1 : 0].clone();
    const mid = hand.clone().lerp(bit, 0.5); mid.y -= 0.16 + 0.04 * Math.sin(t * 6 + i) * run;
    reinMeshes[i].geometry.dispose(); reinMeshes[i].geometry = new T.TubeGeometry(new T.QuadraticBezierCurve3(hand, mid, bit), 40, 0.012, 6);
  });
}

// ---------------- the ground and the road ----------------
const ground = new T.Group();
{ const g = mesh(new T.PlaneGeometry(120, 120), MAT.ground); g.rotation.x = -Math.PI / 2; g.castShadow = false; ground.add(g); }
const road = new T.Group(); const dashes = [];
{ const r = mesh(new T.PlaneGeometry(80, 3.6), MAT.road, -10, 0.004, 0); r.rotation.x = -Math.PI / 2; r.castShadow = false; road.add(r);
  for (const z of [-1.8, 1.8]) { const e = mesh(new T.PlaneGeometry(80, 0.05), new T.MeshStandardMaterial({ color: 0xB7C8AE, roughness: 1 }), -10, 0.006, z); e.rotation.x = -Math.PI / 2; e.castShadow = false; road.add(e); }
  for (let k = 0; k < 40; k++) { const d = mesh(new T.PlaneGeometry(0.7, 0.07), new T.MeshStandardMaterial({ color: 0xBCCBB2, roughness: 1 }), 0, 0.007, 0); d.rotation.x = -Math.PI / 2; d.castShadow = false; road.add(d); dashes.push(d); } }

// the parts and where each waits in the exploded view (offset, turn)
const PARTS = { road, chariot, herd, reins, arjuna, krishna, grip };
const APART = { road: [[0, 0, 0], 0], chariot: [[0.55, -0.1, 0.75], -0.3], herd: [[-0.45, -0.05, -0.55], 0.22], reins: [[-0.5, 1.75, -0.35], 0.15],
  arjuna: [[0.9, 2.5, 1.25], -0.45], krishna: [[-0.2, 2.9, -0.9], 0.4], grip: [[-1.2, 2.2, -1.6], 0.5] };
const world = new T.Group(); scene.add(world); scene.add(ground);
for (const k in PARTS) world.add(PARTS[k]);
krishna.add(atman);
poseAll(0, 0);

function poseAll(t, run) { horses.forEach((h, i) => poseHorse(h, t, run, HPH[i])); }

// ---------------- post: ambient occlusion and a glow for the light ----------------
const rt = new T.WebGLRenderTarget(W, H, { samples: 4, type: T.HalfFloatType });
const composer = new EffectComposer(renderer, rt);
composer.addPass(new RenderPass(scene, camera));
let gtao = null;
if (Q.get('ao') !== '0') { gtao = new GTAOPass(scene, camera, W, H); gtao.output = GTAOPass.OUTPUT.Default; gtao.blendIntensity = 0.85;
  gtao.updateGtaoMaterial({ radius: 0.32, distanceExponent: 1.4, thickness: 1.2, scale: 1.0, samples: 12 }); gtao.updatePdMaterial({ lumaPhi: 10, depthPhi: 2, normalPhi: 3, radius: 6, rings: 2, samples: 12 }); composer.addPass(gtao); }
const bloom = new UnrealBloomPass(new T.Vector2(W / 2, H / 2), 0.6, 0.55, 6.0); composer.addPass(bloom);   // only the light is bright enough to glow
composer.addPass(new OutputPass());

// ---------------- the film: state at time t ----------------
const ANCH = { road: [() => road, [0.95, 0.02, 1.7]], chariot: [() => chariot, [0.15, 1.3, 0.72]], herd: [() => horses[4], [-0.55, 1.35, 0.25]],
  reins: [() => reins, [-1.7, 1.45, 0.25]], arjuna: [() => arjuna, [0.34, 2.22, 0.14]], krishna: [() => krishna, [-0.57, 2.25, 0.12]],
  grip: [() => grip, [-1.04, 1.86, 0.1]], atman: [() => krishna, [-0.7, 1.94, 0.05]] };
window.__anchor = function (k) { const [g, p] = ANCH[k]; const o = g(); o.updateMatrixWorld(true); const v = o.localToWorld(new T.Vector3(...p)).project(camera); return [(v.x + 1) / 2 * W, (1 - v.y) / 2 * H, v.z < 1]; };

let lastT = 0, dist0 = 0;
window.__state = function (S) {
  const t = S.t;
  // parts: u 0 home, 1 apart; a path that rises a little on the way
  for (const k in PARTS) { const u = S.parts[k] ?? 0, [off, turn] = APART[k], o = PARTS[k];
    o.position.set(off[0] * u, off[1] * u + Math.sin(Math.PI * Math.min(1, u)) * 0.25 * (k === 'road' ? 0 : 1), off[2] * u); o.rotation.y = turn * u; }
  const ru = S.parts.road ?? 0; road.traverse(o => { if (o.material) { o.material.transparent = ru > 0.001; o.material.opacity = 1 - ru; o.visible = ru < 0.999; } });
  horses.forEach((h, i) => { const u = (S.horse || [])[i] ?? 0; const dx = -0.35 * u * (i % 2 ? 1 : 1.2), dz = HZ[i] * 0.25 * u;
    h.position.set(HX[i] + dx, 0, HZ[i] + dz); h.userData.shift = new T.Vector3(dx, 0, dz); });
  // running: the road moves under it, the wheels turn, the horses gallop, the flag flies
  const run = S.run || 0, d = S.dist || 0;
  poseAll(t, run);
  dashes.forEach((m, k) => { m.position.x = ((k * 2 - 40 + d) % 80 + 80) % 80 - 40 - 10; });
  wheels.forEach(w => w.rotation.z = d / 0.86);
  waveFlag(t, run);
  // the light
  const L = S.light ?? 1; atman.visible = L > 0.002; atman.userData.core.material.emissiveIntensity = 0.6 + 30 * L; atman.userData.core.scale.setScalar(0.4 + 0.6 * Math.min(1, L * 1.4)); atman.userData.light.intensity = 2.2 * L;
  bloom.strength = 0.42 + 0.5 * (S.glow || 0);
  updateReins(t, run);
  // camera
  const az = S.az * Math.PI / 180, el = S.el * Math.PI / 180, r = S.camd, tg = S.target;
  camera.position.set(tg[0] - r * Math.cos(el) * Math.sin(az), tg[1] + r * Math.sin(el), tg[2] + r * Math.cos(el) * Math.cos(az));
  camera.lookAt(new T.Vector3(...tg)); camera.updateMatrixWorld(true);
  sun.target.position.set(tg[0], 0, tg[2]); sun.position.set(tg[0] - 7, 12, tg[2] + 9);
  composer.render();
};
window.__ready = true;
