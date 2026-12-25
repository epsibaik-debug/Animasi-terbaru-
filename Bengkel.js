// Adegan bengkel Calvin
const stage = makeStage({ sky: '#cfe8ff', ground: '#8a939e' });
const { scene, camera } = stage;
makeRoom(scene, { wall: '#dfe7ee', ceiling: '#f2f2f2', floor: '#9aa3ad', back: -14, d: 34 });
chalkboard(scene, -4.6, 8.6, -13.8, 7.5, 3.6, (c, w, h) => {
  chalk(c, SPEC.board[0] || 'SMK', w / 2, h * .12, 150);
  chalk(c, SPEC.board[1] || 'OTOMOTIF', w / 2, h * .52, 150);
});
PROPS.clock(scene, 6.8, 9.2, -13.8, 8, 0);
PROPS.window(scene, 5.2, 6.2, -13.9);

// mobil
const car = group(scene, 2.2, 0, -6.5);
add(car, block(9.6, 1.7, 3.6, { r: .35 }), '#e83a30', 0, 1.75, 0);
add(car, block(5.2, 1.6, 3.3, { r: .4 }), '#e83a30', -.4, 3.3, 0);
add(car, block(4.6, 1.15, 3.42, { r: .3 }), '#a9dcf7', -.4, 3.35, 0);
add(car, block(9.8, .5, 3.7, { r: .2 }), '#2b2e36', 0, .95, 0);
for (const s of [-1, 1]) {
  add(car, ball(.34), glowing('#fff6c8', 1.6), 4.85, 1.95, s * 1.25);
  add(car, block(.25, .5, 1.1, { r: .1 }), '#ffd667', -4.85, 1.95, s * 1.1);
}
const wheels = [];
for (const x of [-3.2, 3.2]) for (const z of [-1.75, 1.75]) {
  const w = group(car, x, .95, z);
  add(w, tube(.95, .55, { seg: 28 }), '#22242a', 0, 0, 0, 90);
  add(w, tube(.45, .6, { seg: 20 }), '#cfd6de', 0, 0, 0, 90);
  wheels.push(w);
}
// kap mesin kebuka
const hood = group(car, 2.2, 2.65, 0);
add(hood, block(2.9, .22, 3.3, { r: .08 }), '#c92a20', 1.45, 0, 0);
hood.rotation.z = .62;
add(car, block(1.7, .9, 2.2, { r: .15 }), '#3a3f4a', 3.6, 2.35, 0);
add(car, block(.9, .35, 1.2, { r: .08 }), '#ffc928', 3.6, 2.95, 0);

// lemari perkakas + ban + cone
const cab = group(scene, -7.6, 0, -7);
add(cab, block(2.6, 4.6, 1.6, { r: .12 }), '#d92b20', 0, 2.3, 0);
for (let i = 0; i < 5; i++) { add(cab, block(2.2, .62, .1, { r: .04 }), '#b01e14', 0, .65 + i * .85, .82); add(cab, block(1.1, .12, .12, { r: .04 }), '#e8edf2', 0, .65 + i * .85, .9); }
for (let i = 0; i < 3; i++) add(scene, tube(1.05, .62, { seg: 28 }), '#22242a', 7.8, .35 + i * .66, -3.2);
for (const [x, z] of [[-6.4, -1.5], [6.9, .5]]) {
  add(scene, block(1.1, .18, 1.1, { r: .05 }), '#ff6a1c', x, .09, z);
  add(scene, once('cone', () => shaded(new THREE.ConeGeometry(.55, 1.5, 24), .15)), '#ff6a1c', x, .9, z);
  add(scene, tube(.4, .3, { top: .3, seg: 24 }), '#ffffff', x, .85, z);
}

// Calvin
const hero = makeKid({ shirt: SPEC.hoodie, hoodie: true, pants: '#2e3444', shoes: '#ffffff', hair: ['short', '#1c1410'], hat: ['cap', SPEC.beanie], badge: ['bolt', '#ffc
