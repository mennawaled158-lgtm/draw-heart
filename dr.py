 const geometry = new THREE.BufferGeometry().setFromPoints(vertices);
 const material = new THREE.PointMaterial(
     { color: 0xee5282, blending:
                      THREE.AdditiveBlending, size: 3 } );
 const particles = new THREE.Point(geometry, material);
 particles.position.x -= 600 / 2;
 particles.position.y += 552 / 2;
 screen.add(particles);
 gsap.fromTo(screen.orientation, {y: -0.2}, {
     y: 0.2, repeat: -1,
     yoyo: true, ease: 'power2.inOut',
     duration: 3
  });