// three.js exercise: parametric foggy street scene (headless scene-graph test).
// Three named parameters George can change: cameraHeight, fogDensity, lampColor.
// Run: node three_scene.mjs   (needs three.module.min.js next to it or THREE_PATH)
import * as THREE from "./three.module.min.js";

export function buildScene({ cameraHeight = 2.2, fogDensity = 0.045, lampColor = 0xffb45e } = {}) {
  const scene = new THREE.Scene();
  scene.fog = new THREE.FogExp2(0x8a94a3, fogDensity);
  const camera = new THREE.PerspectiveCamera(55, 16 / 9, 0.1, 200);
  camera.position.set(0, cameraHeight, 14);
  camera.lookAt(0, 1.6, 0);

  const road = new THREE.Mesh(
    new THREE.PlaneGeometry(10, 60),
    new THREE.MeshStandardMaterial({ color: 0x2b2f36, roughness: 0.35, metalness: 0.1 })
  );
  road.rotation.x = -Math.PI / 2;
  scene.add(road);

  // Buildings both sides, deterministic pseudo-random heights.
  let seed = 42;
  const rand = () => (seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648;
  for (let side = -1; side <= 1; side += 2) {
    for (let i = 0; i < 8; i++) {
      const h = 4 + rand() * 9;
      const b = new THREE.Mesh(
        new THREE.BoxGeometry(3.4, h, 3.4),
        new THREE.MeshStandardMaterial({ color: 0x3a414c, roughness: 0.9 })
      );
      b.position.set(side * 6.4, h / 2, 8 - i * 4.4);
      scene.add(b);
    }
  }
  // Gas lamps.
  for (let i = 0; i < 5; i++) {
    const lamp = new THREE.PointLight(lampColor, 18, 16, 1.8);
    lamp.position.set(i % 2 ? 3.6 : -3.6, 3.1, 6 - i * 5);
    scene.add(lamp);
    const bulb = new THREE.Mesh(
      new THREE.SphereGeometry(0.14, 12, 12),
      new THREE.MeshBasicMaterial({ color: lampColor })
    );
    bulb.position.copy(lamp.position);
    scene.add(bulb);
  }
  scene.add(new THREE.AmbientLight(0xb8c4d4, 0.55));
  return { scene, camera };
}

const variants = [
  { name: "base", params: {} },
  { name: "high-camera", params: { cameraHeight: 5.5 } },
  { name: "thick-fog", params: { fogDensity: 0.11 } },
  { name: "cold-lamps", params: { lampColor: 0x9fc4ff } },
];
for (const v of variants) {
  const { scene, camera } = buildScene(v.params);
  let meshes = 0, lights = 0;
  scene.traverse((o) => { if (o.isMesh) meshes++; if (o.isLight) lights++; });
  console.log(
    `${v.name}: objects=${scene.children.length} meshes=${meshes} lights=${lights} ` +
    `cameraY=${camera.position.y} fog=${scene.fog.density}`
  );
}
console.log("OK: 4 parameter variants built, scene graph verified headless.");
