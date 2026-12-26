/* KIT 3D — mundo tridimensional con la misma tinta y colores planos de las ilustraciones de PIPE */
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
export { THREE };
export const V3 = (x, y, z) => new THREE.Vector3(x, y, z), COL = h => new THREE.Color(h);
const { ss, lerp, clamp } = Rig;
export const io = x => { x = clamp(x, 0, 1); return x < .5 ? 4 * x * x * x : 1 - (-2 * x + 2) ** 3 / 2; }, eo = x => 1 - (1 - clamp(x, 0, 1)) ** 3, ei = x => clamp(x, 0, 1) ** 3, sm = x => { x = clamp(x, 0, 1); return x * x * x * (x * (6 * x - 15) + 10); }, bk = x => { x = clamp(x, 0, 1); return 1 + 2.4 * (x - 1) ** 3 + 1.4 * (x - 1) ** 2; }, inv = (a, b, t) => clamp((t - a) / (b - a), 0, 1);
export { ss, lerp, clamp };
export const rnd = i => { const s = Math.sin(i * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
/* rampa de sombreado: 4 tonos, como un coloreado de animacion */
const ramp = (() => { const d = new Uint8Array([96, 96, 150, 150, 205, 205, 255, 255]), t = new THREE.DataTexture(d, 8, 1, THREE.RedFormat); t.minFilter = t.magFilter = THREE.LinearFilter; t.needsUpdate = true; return t; })();
const MC = new Map();
export const toon = (c, o = {}) => { const k = c + JSON.stringify(o, (a, b) => b && b.isTexture ? b.uuid : b); if (!o.unico && MC.has(k)) return MC.get(k); const { unico, ...q } = o, m = new THREE.MeshToonMaterial({ color: c, gradientMap: ramp, ...q }); MC.set(k, m); return m; };
export const luz = (c, k = 1, o = {}) => { const m = new THREE.MeshBasicMaterial({ color: c, toneMapped: false, ...o }); m.color.multiplyScalar(k); m.userData.base = m.color.clone(); return m; };
/* contorno de tinta: casco invertido con grosor casi constante en pantalla */
const INKM = new Map();
export const inkMat = (w, at = 0) => { const kk = w + '_' + at; if (INKM.has(kk)) return INKM.get(kk); const m = new THREE.ShaderMaterial({ side: THREE.BackSide, uniforms: { w: { value: w }, at: { value: at }, c: { value: COL('#0b0708') } }, vertexShader: `attribute vec3 suave; uniform float w, at; void main(){ vec4 p=modelViewMatrix*vec4(position,1.); vec3 n=normalize(normalMatrix*suave); float d=clamp(-p.z,.6,7.); p.xyz+=n*w*(.35+.36*d); p.z-=at*w*(.35+.36*d); gl_Position=projectionMatrix*p; }`, fragmentShader: `uniform vec3 c; void main(){ gl_FragColor=vec4(c,1.); }` }); INKM.set(kk, m); return m; };
export function suave(g) { if (g.attributes.suave) return g; const p = g.attributes.position, n = g.attributes.normal, H = new Map(), key = i => [p.getX(i), p.getY(i), p.getZ(i)].map(v => Math.round(v * 5e3)).join(); for (let i = 0; i < p.count; i++) { const k = key(i), v = H.get(k) || [0, 0, 0]; v[0] += n.getX(i); v[1] += n.getY(i); v[2] += n.getZ(i); H.set(k, v); } const a = new Float32Array(p.count * 3); for (let i = 0; i < p.count; i++) { const v = H.get(key(i)), l = Math.hypot(...v) || 1; a.set([v[0] / l, v[1] / l, v[2] / l], i * 3); } g.setAttribute('suave', new THREE.BufferAttribute(a, 3)); return g; }
export function M(g, mat, o = {}) { const m = new THREE.Mesh(g, typeof mat === 'string' ? toon(mat) : mat); if (o.p) m.position.set(...o.p); if (o.r) m.rotation.set(...o.r); if (o.s) Array.isArray(o.s) ? m.scale.set(...o.s) : m.scale.setScalar(o.s); m.castShadow = o.cast ?? true; m.receiveShadow = o.recv ?? true; if (o.ink !== 0) { const k = new THREE.Mesh(suave(g), inkMat(o.ink ?? .0105)); k.castShadow = k.receiveShadow = false; m.add(k); } if (o.to) o.to.add(m); return m; }
export const G = (o = {}) => { const g = new THREE.Group(); if (o.p) g.position.set(...o.p); if (o.r) g.rotation.set(...o.r); if (o.s) g.scale.setScalar(o.s); if (o.to) o.to.add(g); return g; };
export const caja = (w, h, d, r = .03, s = 3) => new RoundedBoxGeometry(w, h, d, s, Math.min(r, w / 2.01, h / 2.01, d / 2.01)), bola = (r, a = 22, b = 16) => new THREE.SphereGeometry(r, a, b), cil = (a, b, h, n = 24) => new THREE.CylinderGeometry(a, b, h, n), torno = (pts, n = 28) => { let a = 0; for (let i = 0; i < pts.length; i++) { const p = pts[i], q = pts[(i + 1) % pts.length]; a += p[0] * q[1] - q[0] * p[1]; } return new THREE.LatheGeometry((a < 0 ? [...pts].reverse() : pts).map(p => new THREE.Vector2(...p)), n); };
/* perfil suave a partir de pocos puntos */
export const curva = (P, n = 36) => new THREE.CatmullRomCurve3(P.map(p => V3(p[0], p[1], 0)), false, 'centripetal').getPoints(n).map(p => [Math.max(0, p.x), p.y]);
export const tubo = (pts, r = .012, n = 40) => new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(p => V3(...p))), n, r, 6);
export const lamina = (w, h) => new THREE.PlaneGeometry(w, h);
/* quita puntos repetidos: evita grietas al dar volumen */
export function limpia(s, seg = 10) { const q = s.extractPoints(seg), f = P => { const o = []; for (const p of P) if (!o.length || p.distanceTo(o.at(-1)) > 6e-4) o.push(p); while (o.length > 3 && o[0].distanceTo(o.at(-1)) <= 6e-4) o.pop(); return o; }, r = new THREE.Shape(f(q.shape)); r.holes = q.holes.map(h => new THREE.Path(f(h))); return r; }
export function forma(fn, prof = .1, bis = .02, seg = 10) { let s = new THREE.Shape(); fn(s); s = limpia(s, seg); const g = new THREE.ExtrudeGeometry(s, { depth: prof, bevelEnabled: bis > 0, bevelSize: bis, bevelThickness: bis, bevelSegments: 3, curveSegments: seg }); g.translate(0, 0, -prof / 2); g.computeVertexNormals(); return g; }
/* lienzo 2D como textura viva */
export function lienzo(w, h, mip = true) { const c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d', { willReadFrequently: true }), t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; if (!mip) { t.generateMipmaps = false; t.minFilter = THREE.LinearFilter; } return { c, x, t, w, h, ok() { t.needsUpdate = true; } }; }
export async function foto(u, srgb = true) { const i = await Rig.load(u), t = new THREE.Texture(i); if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; t.needsUpdate = true; return t; }

/* PIPE dentro del mundo: la ilustracion animada recibe luz del escenario (luz lateral, contraluz y sombra propia) */
export class PipeSprite {
  constructor(size = 1120) {
    this.L = lienzo(size, Math.round(size * 1.16)); const w = 1.0, h = w * this.L.h / this.L.w; this.k0 = size / 1720;
    this.u = { map: { value: this.L.t }, amb: { value: COL('#ffffff') }, luz: { value: COL('#000000') }, dir: { value: new THREE.Vector2(-.6, .7) }, borde: { value: COL('#000000') }, bdir: { value: new THREE.Vector2(.8, .3) }, som: { value: .0 }, alfa: { value: 1 }, px: { value: new THREE.Vector2(1 / this.L.w, 1 / this.L.h) } };
    this.mat = new THREE.ShaderMaterial({ uniforms: this.u, transparent: true, depthWrite: true, vertexShader: `varying vec2 v; void main(){ v=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
      fragmentShader: `varying vec2 v; uniform sampler2D map; uniform vec3 amb,luz,borde; uniform vec2 dir,bdir,px; uniform float som,alfa;
      float A(vec2 o,float l){ return textureLod(map,v+o,l).a; }
      void main(){ vec4 c=texture2D(map,v); if(c.a<.04) discard; vec3 k=c.rgb/max(c.a,.001);
        vec2 g=vec2(A(vec2(-34.,0.)*px,5.)-A(vec2(34.,0.)*px,5.),A(vec2(0.,-34.)*px,5.)-A(vec2(0.,34.)*px,5.)); vec2 g2=vec2(A(vec2(-9.,0.)*px,3.)-A(vec2(9.,0.)*px,3.),A(vec2(0.,-9.)*px,3.)-A(vec2(0.,9.)*px,3.));
        float ld=dot(g,normalize(dir)); float lit=smoothstep(.10,.55,ld); float sh=smoothstep(.06,.60,-ld)*som; float rim=smoothstep(.32,.80,dot(g2,normalize(bdir)));
        vec3 o=k*(amb*(1.-sh)+luz*lit); o+=borde*rim*(.25+.75*dot(k,vec3(.33))); gl_FragColor=vec4(o*1.0,c.a*alfa); }` });
    this.mat.blending = THREE.NormalBlending; this.m = new THREE.Mesh(lamina(w, h), this.mat); this.m.geometry.translate(0, h / 2, 0); this.g = new THREE.Group(); this.g.add(this.m); this.h = h;
    this.sm = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { a: { value: .5 } }, vertexShader: 'varying vec2 v; void main(){ v=uv*2.-1.; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }', fragmentShader: 'varying vec2 v; uniform float a; void main(){ float d=length(v); gl_FragColor=vec4(.05,.01,.03,a*smoothstep(1.,.15,d)); }' })); this.sm.rotation.x = -Math.PI / 2; this.g.add(this.sm);
  }
  /* alto=altura en metros de la pose sentada; pos=[x,y,z]; mira=camara */
  dibuja(t, P, st, { pos, alto = 1, cam, alfa = 1, som = .5, dy = 0, rot = 0, flip = false, sesgo = 0, extra, yaw } ) {
    const p = Rig.P[P.pose], L = this.L, x = L.x; x.setTransform(1, 0, 0, 1, 0, 0); x.clearRect(0, 0, L.w, L.h); const k = this.k0 * (P.sc || 1); if (extra?.antes) extra.antes(x, k);
    st.sx = (st.sx || 1) * P.sx; st.sy = (st.sy || 1) * P.sy; Rig.draw(x, P.pose, st, L.w / 2, L.h - 14 * k, k, t, { rot, flip }); if (extra?.desp) extra.desp(x, k); L.ok();
    const W = alto * L.w / (1600 * this.k0); this.g.position.set(pos[0], pos[1], pos[2]); this.m.scale.setScalar(W); this.m.position.y = dy + P.y * -.0007 * alto - .010 * alto; if (yaw !== undefined) this.m.rotation.y = yaw; else if (cam) this.m.rotation.y = Math.atan2(cam.position.x - pos[0], cam.position.z - pos[2]) + sesgo; this.u.alfa.value = alfa; const sw = p.w * k / L.w * W * 1.12; this.sm.scale.set(sw, sw * .5, 1); this.sm.position.y = .006; this.sm.rotation.z = -this.m.rotation.y; this.sm.material.uniforms.a.value = som * alfa * clamp(1 - dy * 1.4, 0, 1); this.g.visible = alfa > .01; return this;
  }
  luces({ amb = '#ffffff', luz = '#000000', dir = [-.6, .7], borde = '#000000', bk: b = 1, bdir = [.8, .3], som = 0, k = 1, lk = 1 }) { this.u.amb.value.set(amb).multiplyScalar(k); this.u.luz.value.set(luz).multiplyScalar(lk); this.u.dir.value.set(...dir); this.u.borde.value.set(borde).multiplyScalar(b); this.u.bdir.value.set(...bdir); this.u.som.value = som; return this; }
}

/* imagen final: profundidad de campo, resplandor, luz volumetrica, vineta y color */
export class Post {
  constructor(ren, w, h) {
    this.ren = ren; const F = THREE.HalfFloatType; this.a = new THREE.WebGLRenderTarget(w, h, { type: F, samples: 4 }); this.a.depthTexture = new THREE.DepthTexture(w, h); this.b = [4, 4, 8, 8].map(d => new THREE.WebGLRenderTarget(w / d | 0, h / d | 0, { type: F })); this.d = new THREE.WebGLRenderTarget(w / 2 | 0, h / 2 | 0, { type: F });
    this.cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1); this.q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)); this.sc = new THREE.Scene(); this.sc.add(this.q); const vs = 'varying vec2 v; void main(){ v=uv; gl_Position=vec4(position.xy,0.,1.); }', mk = (f, u) => new THREE.ShaderMaterial({ vertexShader: vs, fragmentShader: f, uniforms: u, depthTest: false, depthWrite: false });
    const Z = `uniform sampler2D z; uniform float n,f,fo,ap; float lin(vec2 u){ float d=texture2D(z,u).r; return n*f/(f-d*(f-n)); } float coc(vec2 u){ float d=lin(u); return clamp(ap*(d-fo)/max(d,.05),-1.,1.); }`;
    this.br = mk(`varying vec2 v; uniform sampler2D t; uniform vec2 p; void main(){ vec3 s=vec3(0.); for(int i=0;i<4;i++){ vec2 o=vec2(i<2?-1.:1.,(i==0||i==2)?-1.:1.)*p; vec3 c=min(texture2D(t,v+o).rgb,vec3(6.)); s+=c*smoothstep(.95,1.7,max(c.r,max(c.g,c.b))); } gl_FragColor=vec4(s*.25,1.); }`, { t: { value: null }, p: { value: new THREE.Vector2(1.2 / w, 1.2 / h) } });
    this.bl = mk(`varying vec2 v; uniform sampler2D t; uniform vec2 p; void main(){ vec3 s=vec3(0.); float w=0.; for(int i=-8;i<=8;i++){ float g=exp(-float(i*i)/26.); s+=texture2D(t,v+p*float(i)).rgb*g; w+=g; } gl_FragColor=vec4(s/w,1.); }`, { t: { value: null }, p: { value: new THREE.Vector2() } });
    const Zu = () => ({ z: { value: null }, n: { value: .1 }, f: { value: 60 }, fo: { value: 3 }, ap: { value: 0 } });
    this.df = mk(`varying vec2 v; uniform sampler2D t; uniform vec2 p; uniform float R; ${Z} void main(){ float c0=coc(v); float r0=abs(c0); vec3 s=texture2D(t,v).rgb; float w=1.; float m=r0; for(int i=0;i<30;i++){ float a=float(i)*2.39996+.7, r=sqrt((float(i)+.5)/30.); vec2 u=v+vec2(cos(a),sin(a))*r*R*p; float c=coc(u); float ac=abs(c); float k=(c>c0+.02?min(ac,r0*1.3):ac); k=smoothstep(r-.18,r+.06,k*1.0); s+=min(texture2D(t,u).rgb,vec3(4.))*k; w+=k; m=max(m,(c<0.?ac:0.)*k); } gl_FragColor=vec4(s/w,m); }`, { t: { value: null }, p: { value: new THREE.Vector2(1 / w, 1 / h) }, R: { value: 26 }, ...Zu() });
    this.fi = mk(`varying vec2 v; uniform sampler2D t,b1,b2,d; uniform float bl,vi,ex,fade,ab; uniform vec3 som,luz,fc; ${Z}
      void main(){ vec2 q=v-.5; vec3 c=texture2D(t,v).rgb; vec4 e=texture2D(d,v); float k=ap>0.?smoothstep(.10,.42,e.a):0.; c=mix(c,e.rgb,k); c+=bl*(texture2D(b1,v).rgb*.75+texture2D(b2,v).rgb*.9); c*=ex; float l=dot(c,vec3(.3,.59,.11)); c=mix(c*som,c*luz,smoothstep(.02,.75,l)); c=mix(c,vec3(1.)-exp(-c*1.25),smoothstep(.75,1.9,max(c.r,max(c.g,c.b)))); float d2=dot(q*vec2(1.,.72),q*vec2(1.,.72)); c*=1.-vi*smoothstep(.08,.42,d2); c=mix(c,fc,fade); gl_FragColor=linearToOutputTexel(vec4(clamp(c,0.,1.),1.)); }`, { t: { value: null }, b1: { value: null }, b2: { value: null }, d: { value: null }, bl: { value: .8 }, vi: { value: .5 }, ex: { value: 1 }, fade: { value: 0 }, ab: { value: 0 }, som: { value: V3(1, 1, 1) }, luz: { value: V3(1, 1, 1) }, fc: { value: COL('#12060d') }, ...Zu() });
  }
  paso(m, dst) { this.q.material = m; this.ren.setRenderTarget(dst); this.ren.render(this.sc, this.cam); }
  render(sc, cam, o = {}) {
    const { ren, a, b, d } = this; ren.setRenderTarget(a); ren.clear(); ren.render(sc, cam); const Zs = m => { m.uniforms.z.value = a.depthTexture; m.uniforms.n.value = cam.near; m.uniforms.f.value = cam.far; m.uniforms.fo.value = o.foco ?? 3; m.uniforms.ap.value = o.ap ?? 0; };
    this.br.uniforms.t.value = a.texture; this.paso(this.br, b[0]); const bl = (s, m, w, h, r) => { this.bl.uniforms.t.value = s.texture; this.bl.uniforms.p.value.set(r / w, 0); this.paso(this.bl, m); this.bl.uniforms.t.value = m.texture; this.bl.uniforms.p.value.set(0, r / h); this.paso(this.bl, s); }; bl(b[0], b[1], b[0].width, b[0].height, 1.1); this.bl.uniforms.t.value = b[0].texture; this.bl.uniforms.p.value.set(1.6 / b[2].width, 0); this.paso(this.bl, b[3]); this.bl.uniforms.t.value = b[3].texture; this.bl.uniforms.p.value.set(0, 2.4 / b[2].height); this.paso(this.bl, b[2]);
    if (o.ap > 0) { Zs(this.df); this.df.uniforms.t.value = a.texture; this.df.uniforms.R.value = o.R ?? 26; this.paso(this.df, d); } const u = this.fi.uniforms; Zs(this.fi); u.t.value = a.texture; u.b1.value = b[0].texture; u.b2.value = b[2].texture; u.d.value = d.texture; u.bl.value = o.bloom ?? .8; u.vi.value = o.vi ?? .5; u.ex.value = o.ex ?? 1; u.fade.value = o.fade ?? 0; u.som.value.set(...(o.sombras || [1, 1, 1])); u.luz.value.set(...(o.luces || [1, 1, 1])); if (o.fc) u.fc.value.set(o.fc); this.paso(this.fi, null);
  }
}
