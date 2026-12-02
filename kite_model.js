// ═══════════════════════════════════════════════════════════════
//  Shared KITE 3D model loader (intro.html, drone3d.html).
//  Loads model/kite.glb with the app's look: flat 3-step toon shading,
//  black frame / back guards / props, orange canopy and front guards,
//  ink outlines (light grey in dark theme so the black frame stays
//  visible) and props re-centred on their motors so they can spin.
//  Model axes: Y up, millimetres, front (orange guards) = -Z.
// ═══════════════════════════════════════════════════════════════
import * as THREE from 'three';
import { toCreasedNormals } from './three/examples/jsm/utils/BufferGeometryUtils.js';
import { GLTFLoader } from './three/examples/jsm/loaders/GLTFLoader.js';

const BLACK_PARTS = { kite_toon_dark: 0x1c1c20, kite_toon_prop: 0x1c1c20, kite_toon_deep: 0x101012 };
const INK_LIGHT = 0x000000;
const INK_DARK = 0xc4c4cc;

function toonRamp() {
  const ramp = new THREE.DataTexture(new Uint8Array([120, 120, 120, 255, 200, 200, 200, 255, 255, 255, 255, 255]), 3, 1);
  ramp.minFilter = ramp.magFilter = THREE.NearestFilter;
  ramp.needsUpdate = true;
  return ramp;
}

/**
 * Loads the KITE model. Resolves to
 *   { model, props: [{ prop, disc, dir }], setDark(bool) }
 * `props[i].prop.rotation.y` spins prop i; `disc` is its blur disc.
 */
export function loadKite({ dark = false, url = './kite.glb' } = {}) {
  const ramp = toonRamp();
  return new Promise((resolve, reject) => {
    import('./kite_glb.js').then(({ default: b64 }) => {
      const bin = Uint8Array.from(atob(b64), (c) => c.charCodeAt(0));
      new GLTFLoader().parse(bin.buffer, '', (gltf) => {
      const model = gltf.scene;
      const inks = [];
      // realistic materials: the original model geometry, no outlines or toon ramp
      const mats = {
        kite_toon_orange: new THREE.MeshPhysicalMaterial({ color: 0xff4d00, roughness: .5, metalness: 0, clearcoat: 0 }),
        kite_toon_dark: new THREE.MeshPhysicalMaterial({ color: 0x2a2a30, roughness: .7, metalness: 0, sheen: .6, sheenRoughness: .6, sheenColor: new THREE.Color(0x8a8a96) }),
        kite_toon_deep: new THREE.MeshStandardMaterial({ color: 0x141416, roughness: .55, metalness: .1 }),
        kite_toon_prop: new THREE.MeshStandardMaterial({ color: 0x1d1d21, roughness: .45, metalness: .05 }),
      };
      const SILVER = new THREE.MeshStandardMaterial({ color: 0xdfe3ea, roughness: .22, metalness: 1 });
      const METAL = new THREE.MeshStandardMaterial({ color: 0xd8c27a, roughness: .3, metalness: .9 });
      model.traverse((o) => {
        if (!o.isMesh) return;
        const name = (o.material && o.material.name) || '';
        if (name.includes('ink') || /outline/i.test(o.name)) { o.visible = false; return; }
        let m = mats[name] || new THREE.MeshStandardMaterial({ color: o.material.color, roughness: .6, metalness: .05 });
        let p = o;
        while (p && p !== model) {
          if (/^KITE_(motor_\d|battery)$/.test(p.name)) { m = SILVER; break; }
          if (p.name === 'KITE_pcb_metal') { m = METAL; break; }
          p = p.parent;
        }
        o.material = m;
        o.castShadow = o.receiveShadow = true;
        try { o.geometry = toCreasedNormals(o.geometry, 0.6); } catch (e) {}   // smooth curved parts, keep hard edges
      });

      const props = [];
      for (let i = 0; i < 4; i++) {
        const prop = model.getObjectByName('KITE_prop_' + i);
        const motor = model.getObjectByName('KITE_motor_' + i);
        if (!prop || !motor) continue;
        const c = new THREE.Box3().setFromObject(motor).getCenter(new THREE.Vector3());
        prop.geometry = prop.geometry.clone();
        prop.geometry.translate(-c.x, 0, -c.z);
        prop.position.set(c.x, 0, c.z);
        const disc = new THREE.Mesh(
          new THREE.CircleGeometry(25, 40),
          new THREE.MeshBasicMaterial({ color: 0xbfc0c8, transparent: true, opacity: .2, depthWrite: false }));
        disc.rotation.x = -Math.PI / 2;
        disc.position.set(c.x, 18.6, c.z);
        model.add(disc);
        props.push({ prop, disc, dir: i % 3 === 0 ? 1 : -1 });
      }

      const setDark = (d) => {
        for (const p of props) p.disc.material.color.set(d ? 0xcfcfd6 : 0xbfc0c8);
      };
      setDark(dark);
      resolve({ model, props, setDark });
      }, reject);
    }).catch(reject);
  });
}
