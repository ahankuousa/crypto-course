#!/usr/bin/env python3
"""Build the crypto-course site. Usage: python3 build.py"""
import os, json

D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, "index.html")

# Read existing header
with open(OUT, encoding="utf-8") as f:
    hdr = f.read()

parts = []

# CAESAR chapter
parts.append("""<section class="ch" id="caesar">
<div class="kh"><span class="kn">第一章</span><h2>凱撒密碼 Caesar Cipher</h2></div>
<p class="sub">最古老的替換密碼，傳由朱利葉斯・凱撒發明。</p>
<div class="sb"><h3>📜 歷史小故事</h3><p>凱撒大帝領軍在外時，把每個字母往後移動三位。敵人即使截獲也無法判讀。凱撒用的是 shift = 3。</p></div>
<div class="th"><h3>📚 原理</h3><p>每個字母後移 N 位。金鑰空間僅<span class="hl">25 種</span>，可經<span class="hl">頻率分析</span>輕鬆破解。</p></div>
<div class="dc"><div class="dh">🔤 互動演示</div><div class="db">
<div class="dr"><div><label class="fl">偏移量</label><input type="number" id="ck" value="3" min="1" max="25" oninput="caesar()"></div>
<div><label class="fl">模式</label><select id="cm" onchange="caesar()"><option value="e">加密</option><option value="d">解密</option></select></div></div>
<div class="dr s"><label class="fl">輸入</label><textarea id="ci" oninput="caesar()">Hello, World!</textarea></div>
<div class="rb"><div class="rl">輸出</div><span id="co" class="so">Khoor, Zruog!</span></div></div></div>
<table class="ct m24"><thead><tr><th>特性</th><th>說明</th></tr></thead><tbody>
<tr><td>發明者</td><td>朱利葉斯・凱撒</td></tr><tr><td>時間</td><td>約公元前 58 年</td></tr>
<tr><td>金鑰空間</td><td>25 種</td></tr><tr><td>破解</td><td>暴力 / 頻率分析</td></tr></tbody></table></section>""")

# VIGENERE
parts.append("""<section class="ch" id="vigenere">
<div class="kh"><span class="kn">第二章</span><h2>維吉尼亞密碼 Vigenère Cipher</h2></div>
<p class="sub">曾稱「不可破解的密碼」長達三百年。</p>
<div class="sb"><h3>📜 歷史小故事</h3><p>1553 年貝拉索發明，誤歸功於維吉尼亞。1854 年才被巴貝奇破解。</p></div>
<div class="th"><h3>📚 原理</h3><p>用<span class="hl">關鍵字</span>對應明文，每個字母不同偏移。同一字可映射為不同密文。</p></div>
<div class="dc"><div class="dh">🔑 互動演示</div><div class="db">
<div class="dr"><div><label class="fl">關鍵字</label><input type="text" id="vk" value="KEY" oninput="vigenere()"></div>
<div><label class="fl">模式</label><select id="vm" onchange="vigenere()"><option value="e">加密</option><option value="d">解密</option></select></div></div>
<div class="dr s"><label class="fl">輸入</label><textarea id="vi" oninput="vigenere()">Attack at dawn</textarea></div>
<div class="rb"><div class="rl">輸出</div><span id="vo" class="so">Kxrkgm kb nwex</span></div></div></div></section>""")

# DES
parts.append("""<section class="ch" id="des">
<div class="kh"><span class="kn">第三章</span><h2>DES 資料加密標準</h2></div>
<p class="sub">1977 年聯邦標準，56 位元金鑰在 1999 年被 22 小時破解。</p>
<div class="sb"><h3>📜 歷史小故事</h3><p>IBM 開發，NSA 修改 S-boxes。當時疑有後門，實則增强安全性，比學界早 15 年懂差分密碼分析。</p></div>
<div class="th"><h3>📚 原理</h3><p>64 位元區塊 + <span class="hl">56 位元金鑰</span>，16 輪<span class="hl">Feistel</span>結構。</p></div>
<div class="dc"><div class="dh">🔐 Feistel 概念</div><div class="db">
<div class="dr s"><label class="fl">輸入（8 字元）</label><input type="text" id="di" value="MySecret" maxlength="8"></div>
<div class="sf"><span class="sb2">Input 64b</span><span class="sa">→</span><span class="sb2">Split L/R</span><span class="sa">→</span><span class="sb2">16 輪</span><span class="sa">→</span><span class="sb2">Output</span></div>
<div class="br m16"><button class="btn b1" onclick="desDemo()">執行</button></div>
<div class="rb"><div class="rl">結果</div><span id="dout">等待...</span></div></div></div>
<table class="ct m24"><thead><tr><th>特性</th><th>說明</th></tr></thead><tbody>
<tr><td>區塊</td><td>64 位元</td></tr><tr><td>金鑰</td><td>56 位元</td></tr>
<tr><td>回合</td><td>16</td></tr><tr><td>破解</td><td>22 小時(1999)</td></tr></tbody></table></section>""")

# 3DES
parts.append("""<section class="ch" id="tdes">
<div class="kh"><span class="kn">第四章</span><h2>3DES 三重 DES</h2></div>
<p class="sub">三次 DES 疊加，使用近 40 年的過渡方案。</p>
<div class="sb"><h3>📜 歷史小故事</h3><p>1981 年標準化。金融業用到 2010 年代 AES 普及。</p></div>
<div class="th"><h3>📚 EDE 模式</h3><p>Encrypt(K1) → <span class="hl">Decrypt(K2)</span> → Encrypt(K3)。中段解密為<span class="hl">向後相容</span>。</p></div>
<div class="dc"><div class="dh">🔐 三階段 EDE</div><div class="db">
<div class="sf m24"><span class="sb2">🔒 E:K1</span><span class="sa">→</span><span class="sb2">🔓 D:K2</span><span class="sa">→</span><span class="sb2">🔒 E:K3</span></div>
<div class="br"><button class="btn b1" onclick="tdDemo()">執行</button></div>
<div class="rb"><div class="rl">最終輸出</div><span id="tout" class="so">等待...</span></div></div></div></section>""")

# AES
parts.append("""<section class="ch" id="aes">
<div class="kh"><span class="kn">第五章</span><h2>AES 進階加密標準</h2></div>
<p class="sub">2001 年聯邦標準，全球最廣泛使用的對稱加密。</p>
<div class="sb"><h3>📜 歷史小故事</h3><p>1997 年 NIST 公開徵求新標準，Rijndael 勝出。密碼學民主化里程碑。</p></div>
<div class="th"><h3>📚 原理</h3><ul>
<li>SubBytes：S-box 非線性替換</li><li>ShiftRows：位元組列錯位</li>
<li>MixColumns：多項式乘法混合</li><li>AddRoundKey：XOR 子金鑰</li>
<li>AES-128（10 回）/ 192（12）/ 256（14）</li></ul></div>
<div class="dc"><div class="dh">🔐 4×4 狀態矩陣</div><div class="db">
<div class="dr"><div><label class="fl">金鑰長度</label><select id="ak" onchange="aesMat()"><option value="128">128 位元（10 回）</option><option value="192">192（12 回）</option><option value="256">256（14 回）</option></select></div>
<div><label class="fl">模式</label><select><option>ECB</option><option>CBC</option><option>GCM</option></select></div></div>
<div class="dr s"><label class="fl">輸入（16 字元）</label><input type="text" id="ai" value="ThisIsASecret123" maxlength="16" oninput="aesMat()"></div>
<div id="ae4" class="cm m16"></div>
<div class="rb"><div class="rl">結果</div><span id="aout">等待...</span></div></div></div>
<table class="ct m24"><thead><tr><th></th><th>AES-128</th><th>AES-192</th><th>AES-256</th></tr></thead><tbody>
<tr><td>金鑰</td><td>128</td><td>192</td><td>256</td></tr>
<tr><td>回合</td><td>10</td><td>12</td><td>14</td></tr></tbody></table></section>""")

# RSA
parts.append("""<section class="ch" id="rsa">
<div class="kh"><span class="kn">第六章</span><h2>RSA 非對稱加密</h2></div>
<p class="sub">1977 年 Rivest, Shamir, Adleman 提出，首個公鑰系統。</p>
<div class="sb"><h3>📜 歷史小故事</h3><p>Rivest 在逾越節閉關研究，反覆修改後發表。RSA 成為 HTTPS 與 SSH 的基石。</p></div>
<div class="th"><h3>📚 原理</h3><p>質數 p, q → <span class="hl">N = p×q</span> → d = e⁻¹ mod φ(N)。已知 N 不知 p,q 無法算 d。</p></div>
<div class="dc"><div class="dh">🔐 教學用互動</div><div class="db">
<div class="dr"><div><label class="fl">質數 p</label><input type="number" id="rp" value="61" oninput="rsaCalc()"></div>
<div><label class="fl">質數 q</label><input type="number" id="rq" value="53" oninput="rsaCalc()"></div></div>
<div class="dr"><div><label class="fl">明文 M</label><input type="number" id="rmx" value="42" oninput="rsaCalc()"></div>
<div><label class="fl">公鑰 e</label><input id="re" value="17" readonly style="background:#eee"></div></div>
<div id="rsaI" class="cm m16"></div></div></div>
<table class="ct m24"><thead><tr><th>特性</th><th>說明</th></tr></thead><tbody>
<tr><td>安全基礎</td><td>整數質因數分解困難</td></tr><tr><td>建議金鑰</td><td>≥ 2048 位元</td></tr>
<tr><td>應用</td><td>HTTPS / SSH / 簽章</td></tr></tbody></table></section>""")

# ECC
parts.append("""<section class="ch" id="ecc">
<div class="kh"><span class="kn">第七章</span><h2>ECC 橢圓曲線密碼學</h2></div>
<p class="sub">以 256 位元達成等同 RSA-3072 的安全。</p>
<div class="sb"><h3>📜 歷史小故事</h3><p>NSA 起初偏好 RSA，但 ECC 更短更快。比特幣 ECDSA、iPhone 都用 ECC。</p></div>
<div class="th"><h3>📚 原理</h3><p><span class="hl">y² = x³+ax+b</span> 點加法。P=d×G，ECDLP 遠比 RSA 困難。</p></div>
<div class="dc"><div class="dh">📊 安全對比</div><div class="db">
<div class="cm"><div class="cb"><div class="cl">對稱式</div><div class="cv">128 bits</div></div><div class="cb"><div class="cl">RSA</div><div class="cv">3072 bits</div></div><div class="cb"><div class="cl">ECC</div><div class="cv" style="color:var(--sage)">256 bits</div></div></div>
<div class="m24" style="text-align:center"><canvas id="ecC" width="400" height="260" style="max-width:400px"></canvas></div>
<div class="rb"><div class="rl">y² = x³ - 3x + 1</div><p style="font-size:.8rem;color:var(--cream)">離散點在有限域上構成密碼學基礎。</p></div></div></div>
<table class="ct m24"><thead><tr><th>特性</th><th>說明</th></tr></thead><tbody>
<tr><td>安全基礎</td><td>ECDLP</td></tr><tr><td>建議金鑰</td><td>256 bits ≈ RSA-3072</td></tr>
<tr><td>應用</td><td>Bitcoin / iPhone / Signal</td></tr></tbody></table></section>""")

# SHA-256
parts.append("""<section class="ch" id="sha256">
<div class="kh"><span class="kn">第八章</span><h2>SHA-256 雜湊函數</h2></div>
<p class="sub">2001 年 NSA 設計，比特幣核心，從未被破解。</p>
<div class="sb"><h3>📜 歷史小故事</h3><p>SHA-256 成為比特幣核心。從未被碰撞成功。</p></div>
<div class="th"><h3>📚 特性</h3><ul>
<li><span class="hl">確定性</span>：相同輸入 → 相同輸出</li>
<li><span class="hl">單向性</span>：不可逆</li>
<li><span class="hl">雪崩效應</span>：改一字，一半改變</li></ul></div>
<div class="dc"><div class="dh">🔏 即時計算</div><div class="db">
<div class="dr s"><label class="fl">輸入</label><textarea id="si" oninput="shaCalc()">Hello, World!</textarea></div>
<div class="rb"><div class="rl">SHA-256</div><span id="so" class="hh">等待...</span></div>
<div class="br m16"><button class="btn b1" onclick="shaCalc()">計算</button><button class="btn b2" onclick="avalanche()">雪崩實驗</button></div>
<div id="sav" class="m16" style="font-family:var(--font-mono);font-size:.74rem"></div></div></div></section>""")

# MD5
parts.append("""<section class="ch" id="md5">
<div class="kh"><span class="kn">第九章</span><h2>MD5 — 失敗的教材</h2></div>
<p class="sub">1991 年 Rivest 設計，2004 年碰撞破解。</p>
<div class="sb"><h3>📜 歷史小故事</h3><p>2004 年王小雲找到碰撞攻擊，2012 年 Flame 利用 MD5 碰撞偽造微軟憑證。</p></div>
<div class="th"><h3>📚 致命缺陷</h3><p>可構造<span class="hl">兩個不同檔案相同 MD5</span>。128 位元太短，禁用。</p></div>
<div class="dc"><div class="dh">🔏 MD5 vs SHA-256</div><div class="db">
<div class="dr s"><label class="fl">輸入</label><input type="text" id="mi" value="Hello" oninput="md5cmp()"></div>
<div class="cm"><div style="background:var(--mahogany);padding:12px;border-radius:var(--radius)"><div class="rl">MD5</div><span id="mo" class="se" style="font-size:.76rem;word-break:break-all">計算中...</span></div>
<div style="background:var(--mahogany);padding:12px;border-radius:var(--radius)"><div class="rl">SHA-256</div><span id="ms" class="so" style="font-size:.76rem;word-break:break-all">計算中...</span></div></div></div></div></section>""")

# Diffie-Hellman
parts.append("""<section class="ch" id="dh">
<div class="kh"><span class="kn">第十章</span><h2>Diffie-Hellman 金鑰交換</h2></div>
<p class="sub">1976 年發明，能在監聽下安全建立共享秘密。</p>
<div class="sb"><h3>📜 歷史小故事</h3><p>Diffie 與 Hellman 革命性論文，開啟公鑰密碼學時代。GCHQ 數學家早幾年發明但因保密未公開。</p></div>
<div class="th"><h3>📚 原理</h3><p>雙方約 p,g → A 選 a 發 A=gᵃ→B → B 選 b 發 B=gᵇ→A → 互