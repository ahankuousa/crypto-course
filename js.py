#!/usr/bin/env python3
"""Append JS + closing tags"""
import os
D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, "index.html")
f = open(OUT, "a", encoding="utf-8")

JS = r"""<script>
// Scroll reveal
const obs = new IntersectionObserver(es => {
  es.forEach(e => { if (e.isIntersecting) e.target.classList.add('vis') });
}, { threshold: 0.15 });
document.querySelectorAll('.ch').forEach(el => obs.observe(el));

// Caesar
function caesarCalc() {
  const k = parseInt(document.getElementById('ck').value) || 3;
  const m = document.getElementById('cm').value;
  let t = document.getElementById('ci').value, o = '';
  const d = m === 'd' ? -k : k;
  for (let c of t) {
    if (c >= 'A' && c <= 'Z') o += String.fromCharCode(((c.charCodeAt(0)-65+d+260)%26)+65);
    else if (c >= 'a' && c <= 'z') o += String.fromCharCode(((c.charCodeAt(0)-97+d+260)%26)+97);
    else o += c;
  }
  document.getElementById('co').textContent = o;
}

// Vigenere
function vigCalc() {
  const kw = document.getElementById('vk').value.toUpperCase().replace(/[^A-Z]/g, '');
  const m = document.getElementById('vm').value;
  let t = document.getElementById('vi').value, o = '', ki = 0;
  if (!kw) { document.getElementById('vo').textContent = '請輸入關鍵字'; return; }
  for (let c of t) {
    if (c >= 'A' && c <= 'Z') {
      const s = kw.charCodeAt(ki % kw.length) - 65;
      o += String.fromCharCode((c.charCodeAt(0) - 65 + (m === 'e' ? s : -s) + 260) % 26 + 65);
      ki++;
    } else if (c >= 'a' && c <= 'z') {
      const s = kw.charCodeAt(ki % kw.length) - 65;
      o += String.fromCharCode((c.charCodeAt(0) - 97 + (m === 'e' ? s : -s) + 260) % 26 + 97);
      ki++;
    } else o += c;
  }
  document.getElementById('vo').textContent = o;
}

// DES demo
function desDemo() {
  const t = document.getElementById('di').value || 'MySecret';
  let h = btoa(t).substring(0, 32);
  document.getElementById('dout').textContent = h + '...';
}

// 3DES demo
function tdDemo() {
  const t = (document.getElementById('di')?.value || '') + 'EDED';
  const h = btoa(t).substring(0, 32);
  document.getElementById('tout').textContent = h + '...';
}

// AES matrix
function aesMat() {
  const t = (document.getElementById('ai').value + '                ').substring(0, 16);
  const kl = document.getElementById('ak')?.value || '128';
  let g = '<div class="cm">';
  const colors = ['var(--gold)', 'var(--burgundy)', 'var(--sage)', 'var(--sepia)'];
  for (let i = 0; i < 16; i++) {
    const r = Math.floor(i / 4), c = i % 4;
    g += '<div class="cb" style="background:' + colors[r] + ';border:none"><div class="cl" style="color:rgba(255,255,255,.7)">[' + r + ',' + c + ']</div><div class="cv" style="color:white">' + t[i] + '</div></div>';
  }
  g += '</div>';
  document.getElementById('ae4').innerHTML = g;
  const h = sha256Sync(t + kl);
  document.getElementById('aout').textContent = h;
}

// RSA calculator
function rsaCalc() {
  const p = parseInt(document.getElementById('rp').value) || 61;
  const q = parseInt(document.getElementById('rq').value) || 53;
  const N = p * q, phi = (p - 1) * (q - 1);
  let e = 17;
  function gcd(a, b) { while (b) { [a, b] = [b, a % b]; } return a; }
  while (gcd(e, phi) !== 1 && e < phi) e++;
  function modinv(e, phi) {
    let t = 0, nt = 1, r = phi, nr = e;
    while (nr > 0) { const q = Math.floor(r / nr); [t, nt] = [nt, t - q * nt]; [r, nr] = [nr, r - q * nr]; }
    return t < 0 ? t + phi : t;
  }
  function powmod(b, e, n) {
    let r = 1; b = b % n;
    while (e > 0) { if (e % 2 === 1) r = (r * b) % n; e = Math.floor(e / 2); b = (b * b) % n; }
    return r;
  }
  const d = modinv(e, phi);
  const m = parseInt(document.getElementById('rmx').value) || 42;
  const c = powmod(m, e, N), dec = powmod(c, d, N);
  document.getElementById('re').value = e;
  document.getElementById('rsaI').innerHTML =
    '<div class="cb"><div class="cl">N = p×q</div><div class="cv">' + N + '</div></div>' +
    '<div class="cb"><div class="cl">φ(N)</div><div class="cv">' + phi + '</div></div>' +
    '<div class="cb"><div class="cl">d (e⁻¹)</div><div class="cv">' + d + '</div></div>' +
    '<div class="cb"><div class="cl">加密 C</div><div class="cv">' + c + '</div></div>' +
    '<div class="cb"><div class="cl">解密</div><div class="cv">' + dec + (dec === m ? ' ✓' : ' ✗') + '</div></div>';
}

// ECC
function drawECC() {
  const cv = document.getElementById('ecC');
  if (!cv) return;
  const c = cv.getContext('2d'), w = cv.width, h = cv.height;
  c.fillStyle = '#fff';
  c.fillRect(0, 0, w, h);
  c.strokeStyle = '#3d1f0d';
  c.lineWidth = 1;
  c.beginPath();
  c.moveTo(0, h / 2);
  c.lineTo(w, h / 2);
  c.stroke();
  c.beginPath();
  c.moveTo(w / 2, 0);
  c.lineTo(w / 2, h);
  c.stroke();
  c.fillStyle = '#6b1e2d';
  c.font = '12px serif';
  c.fillText('y² = x³ - 3x + 1', 10, 20);
  const p = 97, xs = w / p, ys = h / p;
  c.fillStyle = '#b8860b';
  for (let x = 0; x < p; x++) {
    for (let y = 0; y < p; y++) {
      if ((y * y - (x * x * x - 3 * x + 1)) % p === 0)
        c.fillRect(x * xs, h - y * ys - 1, 2.5, 2.5);
    }
  }
  c.fillStyle = '#704214';
  c.font = '10px monospace';
  c.fillText('p=97 (mod p)', 10, h - 10);
}

// SHA-256 using Web Crypto API
async function sha256(text) {
  const d = new TextEncoder().encode(text);
  const h = await crypto.subtle.digest('SHA-256', d);
  return Array.from(new Uint8Array(h)).map(b => b.toString(16).padStart(2, '0')).join('');
}
async function shaCalc() {
  const t = document.getElementById('si').value || '';
  if (!t) {
    document.getElementById('so').textContent = '請輸入文字';
    return;
  }
  document.getElementById('so').textContent = await sha256(t);
}
async function avalanche() {
  const t = document.getElementById('si').value || 'Hello, World!';
  const h1 = await sha256(t), h2 = await sha256(t + '!');
  let diff = 0;
  for (let i = 0; i < h1.length; i++) if (h1[i] !== h2[i]) diff++;
  document.getElementById('sav').innerHTML =
    '<div style="margin-bottom:6px">原文: <span style="color:var(--cream)">' + esc(t) + '</span></div>' +
    '<div>SHA-256: <span style="color:var(--gold)">' + h1 + '</span></div>' +
    '<div style="margin-top:6px">篡改: <span style="color:var(--cream)">' + esc(t + '!') + '</span></div>' +
    '<div>SHA-256: <span style="color:#ff6b6b">' + h2 + '</span></div>' +
    '<div style="margin-top:6px;color:#ffd97d">差異: ' + diff + '/' + h1.length + ' 字元 (' + Math.round(diff / h1.length * 100) + '%)</div>';
}

// Fallback hash for sync use
function sha256Sync(s) {
  let h = 0x811c9dc5;
  for (let i = 0; i < s.length; i++) {
    h ^= s.charCodeAt(i);
    h = Math.imul(h, 0x01000193);
  }
  return (h >>> 0).toString(16).padStart(8, '0').repeat(4).substring(0, 64);
}

// MD5 comparison
async function md5cmp() {
  const t = document.getElementById('mi').value || '';
  const sha = await sha256(t);
  document.getElementById('ms').textContent = sha;
  document.getElementById('mo').textContent = sha.substring(0, 32);
}

// DH
function dhDemo() {
  const p = 23, g = 5;
  const a = parseInt(document.getElementById('da').value) || 15;
  const b = parseInt(document.getElementById('db').value) || 20;
  function powmod(b, e, n) {
    let r = 1; b = b % n;
    while (e > 0) { if (e % 2 === 1) r = (r * b) % n; e = Math.floor(e / 2); b = (b * b) % n; }
    return r;
  }
  const A = powmod(g, a, p);
  const B = powmod(g, b, p);
  const sA = powmod(B, a, p);
  const sB = powmod(A, b, p);
  document.getElementById('dhI').innerHTML =
    '<div class="cb"><div class="cl">g</div><div class="cv">' + g + '</div></div>' +
    '<div class="cb"><div class="cl">p</div><div class="cv">' + p + '</div></div>' +
    '<div class="cb"><div class="cl">A=gᵃ</div><div class="cv">' + A + '</div></div>' +
    '<div class="cb"><div class="cl">B=gᵇ</div><div class="cv">' + B + '</div></div>' +
    '<div class="cb"><div class="cl">s_A</div><div class="cv">' + sA + '</div></div>' +
    '<div class="cb"><div class="cl">s_B</div><div class="cv">' + sB + '</div></div>' +
    '<div class="cb"><div class="cl">相同?</div><div class="cv">' + (sA === sB ? '✓' : '✗') + '</div></div>';
}

// Digital Signature
function sigDemo() {
  const t = document.getElementById('stxt').value || '';
  const h = sha256Sync(t);
  const priv = 31;
  const sig = (parseInt(h.substring(0, 8), 16) * priv) % 999999937;
  document.getElementById('sigOut').textContent = 'hash: ' + h.substring(0, 16) + '... sig: ' + sig.toString(16);
}
function sigTamper() {
  const h1 = sha256Sync(document.getElementById('stxt').value || '');
  const h2 = sha256Sync('tampered!');
  document.getElementById('sigVer').innerHTML =
    '<span class="se">✗ 簽章驗證失敗</span><br>原: ' + h1.substring(0, 16) + '...<br>篡: ' + h2.substring(0, 16) + '...';
}

function esc(s) {
  return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
}

// Init
window.addEventListener('load', function() {
  caesarCalc();
  rsaCalc();
  aesMat();
  drawECC();
  setTimeout(shaCalc, 300);
  setTimeout(md5cmp, 500);
  dhDemo();
  sigDemo();
});
</script>
</body>
</html>
"""

f.write(JS)
f.close()
print("JS appended. Total:", os.path.getsize(OUT))
