#!/usr/bin/env python3
"""Append chapters to crypto-course/index.html"""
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
        for k,v in tbl:
            f.write(f'<tr><td>{k}</td><td>{v}</td></tr>\n')
        f.write('</tbody></table>\n')
    f.write(f'</section>\n\n')

# CAESAR
ch("caesar","\u7b2c\u4e00\u7ae0","\u51f1\u6492\u5bc6\u78bc Caesar Cipher","\u6700\u53e4\u8001\u7684\u66ff\u63db\u5bc6\u78bc\u3002",
    "\U0001F4DC \u6b77\u53f2","\u51f1\u6492\u5927\u5e1d\u9818\u8ecd\u6642\uff0c\u6bcf\u5b57\u6bcd\u5f8c\u79fb\u4e09\u4f4d\u3002\u6575\u4eba\u7121\u6cd5\u5224\u8b80\u3002",
    "\U0001F4DA \u539f\u7406",'\u6bcf\u5b57\u6bcd\u5f8c\u79fb N\u3002\u91d1\u9470\u50c5<span class="hl">25 \u7a2e</span>\uff0c\u53ef\u7d93<span class="hl">\u983b\u7387\u5206\u6790</span>\u7834\u89e3\u3002',
    "\U0001F524 \u6f14\u793a",
    '<div class="dr"><div><label class="fl">\u504f\u79fb</label><input type="number" id="ck" value="3" min="1" max="25" oninput="caesarCalc()"></div><div><label class="fl">\u6a21\u5f0f</label><select id="cm" onchange="caesarCalc()"><option value="e">\u52a0\u5bc6</option><option value="d">\u89e3\u5bc6</option></select></div></div><div class="dr s"><label class="fl">\u8f38\u5165</label><textarea id="ci" oninput="caesarCalc()">Hello, World!</textarea></div><div class="rb"><div class="rl">\u8f38\u51fa</div><span id="co" class="so">Khoor, Zruog!</span></div>',
    [("\u767c\u660e\u8005","\u51f1\u6492"),("\u6642\u9593","\u524d 58 \u5e74"),("\u91d1\u9470","25"),("\u7834\u89e3","\u66b4\u529b")])

# VIGENERE
ch("vigenere","\u7b2c\u4e8c\u7ae0","\u7dad\u5409\u5c3c\u4e9e Vigen\u00e8re","\u66fe\u7a31\u300c\u4e0d\u53ef\u7834\u89e3\u300d\u4e09\u767e\u5e74\u3002",
    "\U0001F4DC \u6b77\u53f2","1553 \u8c9d\u62c9\u7d22\u767c\u660e\uff0c1854 \u5df4\u8c9d\u5947\u7834\u89e3\u3002",
    "\U0001F4DA \u539f\u7406",'\u7528<span class="hl">\u95dc\u9375\u5b57</span>\u6bcf\u5b57\u4e0d\u540c\u504f\u79fb\u3002',
    "\U0001F511 \u6f14\u793a",
    '<div class="dr"><div><label class="fl">\u95dc\u9375\u5b57</label><input type="text" id="vk" value="KEY" oninput="vigCalc()"></div><div><label class="fl">\u6a21\u5f0f</label><select id="vm" onchange="vigCalc()"><option value="e">\u52a0\u5bc6</option><option value="d">\u89e3\u5bc6</option></select></div></div><div class="dr s"><label class="fl">\u8f38\u5165</label><textarea id="vi" oninput="vigCalc()">Attack at dawn</textarea></div><div class="rb"><div class="rl">\u8f38\u51fa</div><span id="vo" class="so">Kxrkgm kb nwex</span></div>')

# DES
ch("des","\u7b2c\u4e09\u7ae0","DES \u8cc7\u6599\u52a0\u5bc6\u6a19\u6e96","56 \u4f4d\u5143\u91d1\u9470\u88ab 22 \u5c0f\u6642\u7834\u89e3\u3002",
    "\U0001F4DC \u6b77\u53f2","IBM \u958b\u767c\uff0cNSA \u4fee\u6539 S-boxes\u3002\u5be6\u5247\u589e\u5f37\u5b89\u5168\u6027\u3002",
    "\U0001F4DA \u539f\u7406","64 \u4f4d\u5143\u5340\u584a + <span class=\"hl\">56 \u4f4d\u5143\u91d1\u9470</span>\uff0c16 \u8f2a<span class=\"hl\">Feistel</span>\u3002",
    "\U0001F510 Feistel",'<div class="dr s"><label class="fl">\u8f38\u5165</label><input type="text" id="di" value="MySecret" maxlength="8"></div><div class="sf"><span class="sb2">Input</span><span class="sa">\u2192</span><span class="sb2">Split</span><span class="sa">\u2192</span><span class="sb2">16\u8f2a</span><span class="sa">\u2192</span><span class="sb2">Output</span></div><div class="br m16"><button class="btn b1" onclick="desDemo()">\u57f7\u884c</button></div><div class="rb"><div class="rl">\u7d50\u679c</div><span id="dout">\u7b49\u5f85...</span></div>',
    [("\u5340\u584a","64 \u4f4d\u5143"),("\u91d1\u9470","56 \u4f4d\u5143"),("\u8ff4\u5408","16"),("\u7834\u89e3","22\u5c0f\u6642(1999)")])

# 3DES
ch("tdes","\u7b2c\u56db\u7ae0","3DES \u4e09\u91cd;\u904e\u6e21\u65b9\u6848",
    "\U0001F4DC \u6b77\u53f2","1981 \u6a19\u6e96\u5316\uff0c\u91d1\u878d\u696d\u7528\u5230 2010 \u5e74\u4ee3\u3002",
    "\U0001F4DA EDE",'E(K1)\u2192<span class="hl">D(K2)</span>\u2192E(K3)\u3002\u4e2d\u6bb5\u89e3\u5bc6\u70ba<span class="hl">\u5411\u5f8c\u76f8\u5bb9</span>\u3002',
    "\U0001F510 EDE",'<div class="sf m24"><span class="sb2">\U0001F512 E:K1</span><span class="sa">\u2192</span><span class="sb2">\U0001F513 D:K2</span><span class="sa">\u2192</span><span class="sb2">\U0001F512 E:K3</span></div><div class="br"><button class="btn b1" onclick="tdDemo()">\u57f7\u884c</button></div><div class="rb"><div class="rl">\u8f38\u51fa</div><span id="tout" class="so">\u7b49\u5f85...</span></div>')

print("Chapters 1-4 done:", os.path.getsize(OUT))
f.close()
