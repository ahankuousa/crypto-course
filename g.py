#!/usr/bin/env python3
"""Build crypto-course/index.html - run: uv run python3 g.py"""
import os
D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, "index.html")
f = open(OUT, "w", encoding="utf-8")

# CSS
f.write('<!DOCTYPE html>\n<html lang="zh-Hant">\n<head>\n<meta charset="UTF-8">\n<meta name="viewport" content="width=device-width, initial-scale=1.0">\n')
f.write('<title>\u5bc6\u78bc\u5b78\u4e92\u52d5\u8ab2\u7a0b</title>\n')
f.write('<link href="https://fonts.googleapis.com/css2?family=Noto+Serif+TC:wght@400;600;700;900&family=Share+Tech+Mono&display=swap" rel="stylesheet">\n<style>\n')
f.write("""
:root{--ink:#1a1008;--parchment:#f4ece0;--vellum:#ede3d0;--mahogany:#3d1f0d;--burgundy:#6b1e2d;--gold:#b8860b;--gl:#d4a017;--sage:#4a5d4a;--crimson:#8b0000;--sepia:#704214;--cream:#faf6ee;--sh:rgba(26,16,8,.15);--fs:'Noto Serif TC',Georgia,serif;--fm:'Share Tech Mono',monospace;--r:6px;--t:.3s ease}
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;font-size:16px}
body{font-family:var(--fs);background:var(--parchment);color:var(--ink);line-height:1.75}
::-webkit-scrollbar{width:8px}::-webkit-scrollbar-track{background:var(--vellum)}::-webkit-scrollbar-thumb{background:var(--sepia);border-radius:4px}
nav{position:fixed;top:0;left:0;right:0;z-index:1000;background:var(--mahogany);border-bottom:2px solid var(--gold);box-shadow:0 4px 20px var(--sh)}
.ni{max-width:1200px;margin:0 auto;padding:0 20px;display:flex;align-items:center;justify-content:space-between;height:56px}
.nl{font-size:1.1rem;font-weight:700;color:var(--gold);text-decoration:none}
.nk{display:flex;gap:4px;list-style:none;overflow-x:auto;max-width:68vw}
.nk a{display:block;padding:5px 9px;color:var(--cream);text-decoration:none;font-size:.78rem;border-radius:var(--r);transition:var(--t);white-space:nowrap}
.nk a:hover,.nk a.active{background:var(--gold);color:var(--mahogany)}
.nt{display:none;background:none;border:none;color:var(--gold);font-size:1.4rem;cursor:pointer}
@media(max-width:900px){.nk{display:none}.nk.o{display:flex;flex-direction:column;position:absolute;top:56px;left:0;right:0;background:var(--mahogany);border-bottom:2px solid var(--gold);padding:10px;max-height:60vh;overflow-y:auto}.nt{display:block}}
.hero{padding:100px 20px 60px;text-align:center;background:radial-gradient(ellipse at 50% 0%,rgba(184,134,11,.08),transparent 60%),var(--parchment);border-bottom:1px solid var(--sepia)}
.hero h1{font-size:clamp(1.8rem,5vw,2.8rem);font-weight:900;color:var(--mahogany);margin-bottom:8px}
.hero>p{font-size:1rem;color:var(--sepia);max-width:580px;margin:0 auto 24px;font-style:italic}
.hm{display:flex;gap:10px;justify-content:center;flex-wrap:wrap}
.bdg{background:var(--vellum);border:1px solid var(--sepia);padding:4px 12px;border-radius:14px;font-size:.8rem;color:var(--sepia)}
.ch{max-width:860px;margin:0 auto;padding:58px 18px;border-bottom:1px solid var(--sepia);opacity:0;transform:translateY(24px);transition:opacity .5s ease,transform .5s ease}
.ch.vis{opacity:1;transform:translateY(0)}
.kh{display:flex;align-items:baseline;gap:12px;margin-bottom:18px}
.kn{font-family:var(--fm);font-size:.7rem;color:var(--gold);background:var(--mahogany);padding:3px 10px;border-radius:var(--r);letter-spacing:.1em;white-space:nowrap}
.ch h2{font-size:clamp(1.35rem,3vw,1.8rem);font-weight:700;color:var(--mahogany)}
.sb,.th{border:1px solid var(--sepia);border-radius:0 var(--r) var(--r) 0;padding:18px 22px;margin-bottom:24px}
.sb{background:linear-gradient(135deg,var(--vellum),var(--cream));border-left:4px solid var(--gold)}
.th{background:var(--vellum);border-left:4px solid var(--burgundy)}
.sb h3,.th h3{font-size:.93rem;color:var(--mahogany);margin-bottom:8px}
.th ul{margin:8px 0 0 16px}.th li{margin-bottom:4px}
.hl{background:rgba(184,134,11,.15);padding:1px 4px;border-radius:3px;font-family:var(--fm);font-size:.85em}
.dc{background:var(--cream);border:1px solid var(--sepia);border-radius:var(--r);overflow:hidden;box-shadow:0 4px 13px var(--sh)}
.dh{background:var(--mahogany);color:var(--gold);padding:10px 16px;font-family:var(--fm);font-size:.78rem;letter-spacing:.06em}
.db{padding:18px}
.dr{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-bottom:12px}
.dr.s{grid-template-columns:1fr}
@media(max-width:560px){.dr{grid-template-columns:1fr}}
.fl{display:block;font-size:.74rem;color:var(--sepia);margin-bottom:4px;font-family:var(--fm);letter-spacing:.04em;text-transform:uppercase}
input[type=text],input[type=number],select,textarea{width:100%;padding:8px 11px;border:1px solid var(--sepia);border-radius:var(--r);background:#fff;color:var(--ink);font-family:var(--fm);font-size:.86rem;outline:none;transition:.2s}
input:focus,select:focus,textarea:focus{border-color:var(--gold);box-shadow:0 0 0 3px rgba(184,134,11,.1)}
textarea{resize:vertical;min-height:56px}
select{appearance:none;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='12' height='8' viewBox='0 0 12 8'%3E%3Cpath d='M1 1l5 5 5-5' stroke='%23704214' stroke-width='2' fill='none'/%3E%3C/svg%3E");background-repeat:no-repeat;background-position:right 9px center;padding-right:32px;cursor:pointer}
.br{display:flex;gap:8px;flex-wrap:wrap}
.btn{padding:8px 18px;border:none;border-radius:var(--r);font-family:var(--fs);font-size:.86rem;cursor:pointer;transition:var(--t);font-weight:600}
.b1{background:var(--gold);color:var(--mahogany)}.b1:hover{background:var(--gl)}
.b2{background:var(--vellum);color:var(--mahogany);border:1px solid var(--sepia)}
.rb{background:var(--mahogany);color:var(--cream);border-radius:var(--r);padding:12px 16px;font-family:var(--fm);font-size:.84rem;word-break:break-all;min-height:48px;margin-top:12px;box-shadow:inset 0 2px 6px rgba(0,0,0,.3)}
.rb .rl{font-size:.68rem;color:var(--gold);margin-bottom:5px;letter-spacing:.07em}
.so{color:#7fef7f}.se{color:#ff6b6b}
table.ct{width:100%;border-collapse:collapse;margin-top:24px;font-size:.84rem}
table.ct th{background:var(--mahogany);color:var(--gold);padding:8px 11px;font-size:.74rem;letter-spacing:.04em;text-align:left;font-family:var(--fm)}
table.ct td{padding:8px 11px;border-bottom:1px solid var(--vellum)}
table.ct tr:nth-child(even) td{background:var(--vellum)}
.m16{margin-top:16px}.m24{margin-top:24px}
.fv{display:flex;gap:12px;flex-wrap:wrap}.fv>*{flex:1;min-width:200px}
canvas{border:1px solid var(--sepia);border-radius:var(--r);max-width:100%;display:block;margin:12px auto;background:#fff}
footer{background:var(--mahogany);color:var(--cream);text-align:center;padding:36px 18px;font-size:.8rem}
footer a{color:var(--gold);text-decoration:none}
.sf{display:flex;align-items:center;gap:6px;flex-wrap:wrap;margin:12px 0}
.sb2{background:var(--vellum);border:1px solid var(--sepia);padding:4px 10px;border-radius:var(--r);font-family:var(--fm);font-size:.78rem}
.sa{color:var(--gold);font-weight:bold;background:none;border:none;padding:0}
.cm{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:10px;margin:12px 0}
.cb{background:var(--vellum);border:1px solid var(--sepia);padding:12px;border-radius:var(--r);text-align:center}
.cb .cv{font-size:.95rem;font-weight:700;color:var(--mahogany);font-family:var(--fm)}
.cb .cl{font-size:.7rem;color:var(--sepia);font-family:var(--fm);margin-bottom:3px}
.hh{font-size:.8rem;letter-spacing:.05em}
.sub{font-size:.93rem;color:var(--sepia);font-style:italic;margin-bottom:24px}
""")

f.write('</style>\n</head>\n<body>\n')

# NAV
f.write('<nav><div class="ni">\n')
f.write('<a href="#top" class="nl">\U0001F510 \u5bc6\u78bc\u5b78\u8ab2\u7a0b</a>\n')
f.write('<button class="nt" onclick="document.querySelector(\'.nk\').classList.toggle(\'o\')">\u2630</button>\n')
f.write('<ul class="nk">\n')
for i, t in enumerate([
    ("intro","\u7c21\u4ecb"),("caesar","\u51f1\u6492"),("vigenere","\u7dad\u5409\u5c3c\u4e9e"),
    ("des","DES"),("tdes","3DES"),("aes","AES"),("rsa","RSA"),("ecc","ECC"),
    ("sha256","SHA-256"),("md5","MD5"),("dh","DH"),("sig","\u7c3d\u7ae0")]):
    f.write(f'<li><a href="#{t[0]}">{t[1]}</a></li>\n')
f.write('</ul></div></nav>\n')

# HERO
f.write('<div class="hero" id="top">\n')
f.write('<p style="font-size:2.4rem;color:var(--gold);margin-bottom:12px">\u269c</p>\n')
f.write('<h1>\u5bc6\u78bc\u5b78\u4e92\u52d5\u8ab2\u7a0b</h1>\n')
f.write('<p>\u5f9e\u53e4\u5178\u66ff\u63db\u5bc6\u78bc\u5230\u73fe\u4ee3\u516c\u9470\u52a0\u5bc6<br>\u7528 JavaScript \u4e00\u6b65\u6b65\u63ed\u958b\u5967\u79d5</p>\n')
f.write('<div class="hm"><span class="bdg">\U0001F393 \u5927\u5b78\u751f</span><span class="bdg">\u26a1 \u7d14\u975c\u614b</span><span class="bdg">\U0001F512 \u53ea\u672c\u5730</span></div></div>\n')

print("Header done")
f.close()
