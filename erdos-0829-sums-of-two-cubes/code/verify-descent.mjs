// Run with Node.js. All comparisons use exact integers.
import assert from 'node:assert/strict';

const scale = 18162n;
const core = 35n;
const n = core * scale ** 3n;
const first = [2n * scale, 3n * scale];
const second = [8693n, 59347n];
const sum = ([a, b]) => a + b;
const difference = ([a, b]) => a - b;
const cubeSum = ([a, b]) => a ** 3n + b ** 3n;

assert.equal(n, 209680989963480n);
assert.equal(cubeSum(first), n);
assert.equal(cubeSum(second), n);
assert.equal(sum(first), 90810n);
assert.equal(sum(second), 68040n);

// E^- for the core. The tangent slope at T is -42 and the secant slope
// for T and 2T is 127/3. Point coordinates are affine rationals.
const curveMinus = -432n * core ** 2n;
const tx = 84n, ty = -252n;
assert.equal(ty ** 2n, tx ** 3n + curveMinus);
assert.equal(tx * (2n + 3n), 12n * core);
assert.equal(ty * (2n + 3n), 36n * core * (2n - 3n));
const tangent = -42n;
assert.equal(tangent * 2n * ty, 3n * tx ** 2n);
const doubleX = tangent ** 2n - 2n * tx;
const doubleY = tangent * (tx - doubleX) - ty;
assert.deepEqual([doubleX, doubleY], [1596n, 63756n]);
assert.equal(127n * (doubleX - tx), 3n * (doubleY - ty));
const tripleX9 = 127n ** 2n - 9n * (doubleX + tx);
const tripleY27 = 127n * (9n * tx - tripleX9) - 27n * ty;
assert.deepEqual([tripleX9, tripleY27], [1009n, -25327n]);
// For the second pair on F_core the rational coordinates are divided by scale.
assert.equal(tripleX9 * sum(second), 9n * 12n * core * scale);
assert.equal(tripleY27 * sum(second), 27n * 36n * core * difference(second));

// If T were a double, its reduction at this good prime would be a double.
// The numerator of x(2Q)-x(T) must then have a root modulo 11.
assert.notEqual((6n * curveMinus) % 11n, 0n);
for (let x = 0n; x < 11n; x++) {
  const numerator = x ** 4n - 4n * tx * x ** 3n - 8n * curveMinus * x - 4n * curveMinus * tx;
  assert.notEqual(numerator % 11n, 0n);
}

// E^+ at n. Let C=10090, E=210, D=21189. The two square roots
// generate a biquadratic field with sqrt(C)*sqrt(E)=10*sqrt(D).
const C = 10090n, E = 210n, D = 21189n;
assert.equal(C, 2n * 5n * 1009n);
for (let divisor = 2n; divisor * divisor <= 1009n; divisor++) {
  assert.notEqual(1009n % divisor, 0n);
}
assert.equal(E, 2n * 3n * 5n * 7n);
assert.equal(C * E, 100n * D);
assert.equal(D * C, 1009n ** 2n * E);
assert.equal(D * E, 21n ** 2n * C);
assert.equal(sum(first), 3n ** 2n * C);
assert.equal(sum(second), 18n ** 2n * E);

// Q has coordinates (A+B*sqrt(D))/5, (U*sqrt(C)+V*sqrt(E))/25.
const A = 14493276n, B = 108972n, U = 1867344192n, V = 12864471516n;
const curvePlus = 108n * n;
// Compare the rational and sqrt(D) coefficients of y^2=x^3+108n.
assert.equal(C * U ** 2n + E * V ** 2n, 5n * (A ** 3n + 3n * A * B ** 2n * D) + 625n * curvePlus);
assert.equal(20n * U * V, 5n * (3n * A ** 2n * B + B ** 3n * D));

// R is the conjugate fixing sqrt(C) and negating sqrt(E). The slopes
// through Q,R and Q,-R are 117*sqrt(C)/5 and 816*sqrt(E)/5.
const x1 = -3n * sum(first), x2 = -3n * sum(second);
const y1Coefficient = 9n * difference(first) * 3n;
const y2Coefficient = 9n * difference(second) * 18n;
assert.equal(V, 117n * B * 1009n);
assert.equal(U, 816n * B * 21n);
assert.equal(117n ** 2n * C - 10n * A, 25n * x1);
assert.equal(816n ** 2n * E - 10n * A, 25n * x2);
assert.equal(117n * (A - 5n * x1) - U, 25n * y1Coefficient);
assert.equal(816n * (A - 5n * x2) - V, 25n * y2Coefficient);

console.log('Verified both cube sums and T2 = 3 T1 on the rational curve.');
console.log('The reduction of T1 modulo 11 has no half.');
console.log('Verified the biquadratic points Q+R = P1 and Q-R = P2, hence 2Q = P1+P2.');
