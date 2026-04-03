#!/usr/bin/env python3
"""Append ch5-12 + footer + JS"""
import os
D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, "index.html")
f = open(OUT, "a", encoding="utf-8")

def ch(uid, num, title, sub, story_t, story_b, th_t, th_b, demo_h="", demo_b="", tbl=None):
    f.write(f'<section class="ch" id="{uid}">\n')
    f.write(f'<div class="kh"><span class="kn">{num}</span><h2>{title}</h2></div>\n')
    f.write(f'<p class="sub">{sub}</p>\n')
    f.write(f'<div class="sb"><h3>{story_t}</h3><p>{story_b}</p></div>\n')
    f.write(f'<div class="th"><h3>{th_t}</h3>{th_b}</div>\n')
    if demo_h and demo_b:
        f.write(f'<div class="dc"><div class="dh">{demo_h}</div><div class="db">{demo_b}</div></div>\n')
    if tbl:
        f.write('<table class="ct"><thead><tr><th>\u7279\u6027</th><th>\u8aaa\u660e</th></tr></thead><tbody>\n')
        for k,v in tbl: f.write(f'<tr><td>{k}</td><td>{v}</td></tr>\n')
        f.write('</tbody></table>\n')
    f.write(f'</section>\n\n')

# INTRO
f.write('<section class="ch" id="intro">\n')
f.write('<div class="kh"><span class="kn">\u5c0e\u8ad6</span><h2>\u4ec0\u9ebc\u662f\u5bc6\u78bc\u5b78\uff1f</h2></div>\n')
f.write('<p class="sub">\u4fdd\u8b77\u8cc7\u8a0a\u5b89\u5168\u7684\u79d1\u5b78\u3002</p>\n')
f.write('<div class="sb"><h3>\U0001F4d6 \u6838\u5fc3\u6982\u5ff5</h3><p>\u6a5f\u5bc6\u6027\u3001\u5b8c\u6574\u6027\u3001\u8eab\u4efd\u9a57\u8b49\u3002</p></div>\n')
f.write('<div class="fv m24">')
for e,t1,t2 in [("\U0001F511","\u5c0d\u7a31\u52a0\u5bc6","\u540c\u4e00\u628a\u91d1\u9470"),("\U0001F510","\u975e\u5c0d\u7a31\u52a0\u5bc6","\u516c\u79c1\u9470\u5c0d"),("\U0001F50F","\u96dc\u6e4a\u51fd\u6578","\u55ae\u5411\u6620\u5c04"),("\u270d\ufe0f","\u6578\u4f4d\u7c3d\u7ae0","\u4e0d\u53ef\u5426\u8a8d")]:
    f.write(f'<div style="background:var(--cream);border:1px solid var(--sepia);padding:16px;text-align:center;border-radius:var(--r)"><p style="font-size:1.6rem">{e}</p><p style="font-family:var(--fm);font-size:.7rem;color:var(--sepia);margin:5px 0 2px">{t1}</p><p style="font-weight:700;color:var(--mahogany)">{t2}</p></div>')
f.write('</div></section>\n\n')

# AES
ch("aes","\u7b2c\u4e94\u7ae0","AES \u9032\u968e\u52a0\u5bc6\u6a19\u6e96","2001 \u5e74\u6a19\u6e96\uff0c\u5168\u7403\u6700\u5ee3\u6cdb\u4f7f\u7528\u3002",
    "\U0001F4dc \u6b77\u53f2","1997 NIST \u516c\u958b\u5fb5\u6c42\uff0cRijndael \u52dd\u51fa\u3002",
    "\U0001F4da SubBytes/ShiftRows/MixColumns/AddRoundKey","AES-128(10)/192(12)/256(14) \u56de\u5408\u3002",
    "\U0001F510 4\u00d74 \u72c0\u614b\u77e9\u9663",
    '<div class="dr"><div><label class="fl">\u91d1\u9470</label><select id="ak" onchange="aesMat()"><option value="128">128 (10\u56de)</option><option value="192">192 (12\u56de)</option><option value="256">256 (14\u56de)</option></select></div><div><label class="fl">\u6a21\u5f0f</label><select><option>ECB</option><option>CBC</option><option>GCM</option></select></div></div><div class="dr s"><label class="fl">\u8f38\u5165</label><input type="text" id="ai" value="ThisIsASecret123" maxlength="16" oninput="aesMat()"></div><div id="ae4" class="cm m16"></div><div class="rb"><div class="rl">\u7d50\u679c</div><span id="aout">\u7b49\u5f85...</span></div>',
    [("","AES-128 | AES-192 | AES-256"),("\u91d1\u9470","128 | 192 | 256"),("\u56de\u5408","10 | 12 | 14")])

# RSA
ch("rsa","\u7b2c\u516d\u7ae0","RSA \u975e\u5c0d\u7a31\u52a0\u5bc6","1977 \u5e74\u9996\u500b\u516c\u9470\u7cfb\u7d71\u3002",
    "\U0001F4dc \u6b77\u53f2","Rivest \u5728\u8d8a\u804a\u7bc0\u9589\u95dc\u7814\u7a76\uff0cHTTPS \u57fa\u77f3\u3002",
    "\U0001F4DA \u539f\u7406","\u8cea\u6578 p,q \u2192 <span class=\"hl\">N=p\u00d7q</span> \u2192 d=e\u207b\u00b9 mod \u03c6(N)",
    "\U0001F510 RSA \u8a08\u7b97\u5668",
    '<div class="dr"><div><label class="fl">p</label><input type="number" id="rp" value="61" oninput="rsaCalc()"></div><div><label class="fl">q</label><input type="number" id="rq" value="53" oninput="rsaCalc()"></div></div><div class="dr"><div><label class="fl">M</label><input type="number" id="rmx" value="42" oninput="rsaCalc()"></div><div><label class="fl">e</label><input id="re" value="17" readonly style="background:#eee"></div></div><div id="rsaI" class="cm m16"></div>',
    [("\u57fa\u790e","\u6574\u6578\u8cea\u56e0\u6578\u5206\u89e3"),("\u5efa\u8b70","\u2265 2048 \u4f4d\u5143"),("\u61c9\u7528","HTTPS/SSH/\u7c3d\u7ae0")])

# ECC
ch("ecc","\u7b2c\u4e03\u7ae0","ECC \u692d\u5713\u66f2\u7dda\u5bc6\u78bc\u5b78","256 \u4f4d\u5143 = RSA-3072 \u5b89\u5168\u3002",
    "\U0001F4dc \u6b77\u53f2","\u6bd4\u7279\u5e63 ECDSA\u3001iPhone \u90fd\u7528 ECC\u3002",
    "\U0001F4DA \u539f\u7406","<span class=\"hl\">y\u00b2=x\u00b3+ax+b</span> \u9ede\u52a0\u6cd5\u3002P=d\u00d7G\uff0cECDLP \u96e3\u3002",
    "\U0001F4ca \u5b89\u5168\u5c0d\u6bd4",
    '<div class="cm"><div class="cb"><div class="cl">\u5c0d\u7a31\u5f0f</div><div class="cv">128 bits</div></div><div class="cb"><div class="cl">RSA</div><div class="cv">3072 bits</div></div><div class="cb"><div class="cl">ECC</div><div class="cv" style="color:var(--sage)">256 bits</div></div></div><div class="m24" style="text-align:center"><canvas id="ecC" width="400" height="260" style="max-width:400px"></canvas></div>')

# SHA-256
ch("sha256","\u7b2c\u516b\u7ae0","SHA-256 \u96dc\u6e4a\u51fd\u6578","2001 \u5e74\u767c\u8868\uff0c\u6bd4\u7279\u5e63\u6838\u5fc3\u3002",
    "\U0001F4dc \u6b77\u53f2","\u5f9e\u672a\u88ab\u78b0\u649e\u6216\u9006\u63a8\u6210\u529f\u3002",
    "\U0001F4DA \u7279\u6027","<span class=\"hl\">\u78ba\u5b9a\u6027</span>\u3001<span class=\"hl\">\u55ae\u5411\u6027</span>\u3001<span class=\"hl\">\u96ea\u5d29\u6548\u61c9</span>",
    "\U0001F50f \u5373\u6642\u8a08\u7b97",
    '<div class="dr s"><label class="fl">\u8f38\u5165</label><textarea id="si" oninput="shaCalc()">Hello, World!</textarea></div><div class="rb"><div class="rl">SHA-256</div><span id="so" class="hh">\u7b49\u5f85...</span></div><div class="br m16"><button class="btn b1" onclick="shaCalc()">\u8a08\u7b97</button><button class="btn b2" onclick="avalanche()">\u96ea\u5d29\u5be6\u9a57</button></div><div id="sav" class="m16" style="font-family:var(--fm);font-size:.74rem"></div>')

# MD5
ch("md5","\u7b2c\u4e5d\u7ae0","MD5 \u2014 \u5931\u6557\u7684\u6559\u6750","2004 \u5e74\u78b0\u649e\u7834\u89e3\u3002",
    "\U0001F4dc \u6b77\u53f2","\u738b\u5c0f\u96f2\u627e\u5230\u78b0\u649e\u653b\u64ca\uff0cFlame \u507d\u9020\u5fae\u8edf\u6191\u8b49\u3002",
    "\U0001F4DA \u7f3a\u9677",'\u53ef\u9020<span class="hl">\u4e0d\u540c\u6a94\u6848\u76f8\u540c MD5</span>\u3002\u7981\u7528\u3002',
    "\U0001F50f MD5 vs SHA-256",
    '<div class="dr s"><label class="fl">\u8f38\u5165</label><input type="text" id="mi" value="Hello" oninput="md5cmp()"></div><div class="cm"><div style="background:var(--mahogany);padding:12px;border-radius:var(--r)"><div class="rl">MD5</div><span id="mo" class="se" style="font-size:.76rem;word-break:break-all">\u8a08\u7b97\u4e2d...</span></div><div style="background:var(--mahogany);padding:12px;border-radius:var(--r)"><div class="rl">SHA-256</div><span id="ms" class="so" style="font-size:.76rem;word-break:break-all">\u8a08\u7b97\u4e2d...</span></div></div>')

# DH
ch("dh","\u7b2c\u5341\u7ae0","Diffie-Hellman \u91d1\u9470\u4ea4\u63db","1976 \u5e74\uff0c\u76e3\u807d\u4e0b\u5efa\u7acb\u5171\u4eab\u79d8\u5bc6\u3002",
    "\U0001F4dc \u6b77\u53f2","\u958b\u555f\u516c\u9470\u5bc6\u78bc\u5b78\u6642\u4ee3\u3002GCHQ \u6578\u5b78\u5bb6\u65e9\u767c\u660e\u4f46\u4fdd\u5bc6\u3002",
    "\U0001F4DA \u539f\u7406","p,g \u516c\u958b \u2192 A=g^a mod p, B=g^b mod p \u2192 \u5171\u4eab s=g^(ab) mod p",
    "\U0001F50f DH \u6f14\u793a",
    '<div class="dr"><div><label class="fl">a (Alice)</label><input type="number" id="da" value="15" oninput="dhDemo()"></div><div><label class="fl">b (Bob)</label><input type="number" id="db" value="20" oninput="dhDemo()"></div></div><div id="dhI" class="cm m16"></div>')

# Digital Signature
ch("sig","\u7b2c\u5341\u4e00\u7ae0","\u6578\u4f4d\u7c3d\u7ae0 Digital Signature","\u9a57\u8b49\u8eab\u4efd\u3001\u4e0d\u53ef\u5426\u8a8d\u3002",
    "\U0001F4dc \u6b77\u53f2","\u6578\u4f4d\u7c3d\u7ae0\u662f\u73fe\u4ee3\u96fb\u5b50\u7c3d\u540d\u7684\u57fa\u790e\uff0c\u5ee3\u6cdb\u7528\u65bc\u5408\u7d04\u3001\u8edf\u9ad4\u7c3d\u7f72\u3002",
    "\U0001F4DA \u539f\u7406","\u5c0d\u8a0a\u606f\u53d6\u96dc\u6e4a\u503c \u2192 \u7528 <span class=\"hl\">\u79c1\u9470\u52a0\u5bc6</span> \u2192 \u7528\u516c\u9470\u9a57\u8b49",
    "\u270d\ufe0f \u7c3d\u7ae0\u6f14\u793a",
    '<div class="dr s"><label class="fl">\u8a0a\u606f</label><input type="text" id="stxt" value="Contract #123" oninput="sigDemo()"></div><div class="rb"><div class="rl">\u7c3d\u7ae0</div><span id="sigOut" class="so">\u7b49\u5f85...</span></div><div class="br m16"><button class="btn b2" onclick="sigTamper()">\u6a21\u64ec\u7be1\u6539</button></div><div class="rb m16"><div class="rl">\u9a57\u8b49\u7d50\u679c</div><span id="sigVer">\u7b49\u5f85...</span></div>')

# FOOTER
f.write('<footer><p>\u00a9 \u5bc6\u78bc\u5b78\u4e92\u52d5\u8ab2\u7a0b | \u6240\u6709\u8a08\u7b97\u5728\u672c\u5730\u57f7\u884c\uff0c\u4e0d\u50b3\u8f38\u4efb\u4f55\u8cc7\u6599<br>\n')
f.write('<a href="https://github.com/ahankuousa/crypto-course" target="_blank">GitHub Repo</a></p></footer>\n')

print("All chapters done:", os.path.getsize(OUT))
f.close()
