#!/usr/bin/env python3
"""Build the Arabic Bellezza Pharma site from data/products.json.

Run from the repository root:  python3 tools/build.py
It writes index.html, products.html and p/<slug>.html, then the English pages under en/ (tools/build_en.py), and refreshes sitemap.xml.
To change a price or a product, edit data/products.json and run it again.
"""
import json, os, html, urllib.parse, hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://bellezzapharma.github.io/"
D = json.load(open(os.path.join(ROOT, "data", "products.json"), encoding="utf-8"))
CATS = {c["id"]: c for c in D["categories"]}
BRANDS = {b["id"]: b for b in D["brands"]}
P = D["products"]
PHONE = "01095033737"
WA = "https://wa.me/201095033737"
CATALOGUE = SITE + "assets/docs/Bellezza-Pharma-Catalogue-2026.pdf"
e = lambda s: html.escape(str(s), quote=True)


def ver(name):
    """Short content hash for assets/<name>, so phones load a changed file instead of an old cached copy."""
    with open(os.path.join(ROOT, "assets", name), "rb") as f:
        return hashlib.md5(f.read()).hexdigest()[:8]

ICON = {
 "wa": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.4.1-.6.3-.2.2-.8.8-.8 2s.8 2.3.9 2.5c.1.2 1.6 2.5 4 3.5 1.5.6 2 .7 2.8.6.4-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.1-1.2l-.4-.3z"/></svg>',
 "call": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1l-2.3 2.2z"/></svg>',
 "cart": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 18c-1.1 0-2 .9-2 2s.9 2 2 2 2-.9 2-2-.9-2-2-2zM1 2v2h2l3.6 7.6-1.4 2.4c-.1.3-.2.6-.2 1 0 1.1.9 2 2 2h12v-2H7.4c-.1 0-.2-.1-.2-.2v-.1l.9-1.7h7.5c.8 0 1.4-.4 1.7-1l3.6-6.5A1 1 0 0 0 20 4H5.2l-.9-2zm16 16c-1.1 0-2 .9-2 2s.9 2 2 2 2-.9 2-2-.9-2-2-2z"/></svg>',
 "truck": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 5h11v9H3zM14 8h4l3 3v3h-7zM6.5 15.5a2 2 0 1 0 0 4 2 2 0 0 0 0-4zm11 0a2 2 0 1 0 0 4 2 2 0 0 0 0-4z"/></svg>',
 "shield": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2 4 5v6c0 5 3.4 9.3 8 11 4.6-1.7 8-6 8-11V5zm-1.2 14.2-3.5-3.5 1.4-1.4 2.1 2.1 4.8-4.8 1.4 1.4z"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>',
 "card": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 5h18a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zm-1 4v2h20V9zm3 6v2h5v-2z"/></svg>',
 "fb": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13.5 22v-8h2.7l.4-3.2h-3.1V8.8c0-.9.3-1.5 1.6-1.5h1.7V4.4c-.3 0-1.3-.1-2.4-.1-2.4 0-4 1.5-4 4.1v2.4H7.7V14h2.7v8h3.1z"/></svg>',
 "ig": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 7.3a4.7 4.7 0 1 0 0 9.4 4.7 4.7 0 0 0 0-9.4zm0 7.7a3 3 0 1 1 0-6 3 3 0 0 1 0 6zm6-7.9a1.1 1.1 0 1 1-2.2 0 1.1 1.1 0 0 1 2.2 0zM12 4.6c2.4 0 2.7 0 3.6.1 2.4.1 3.6 1.3 3.7 3.7.1.9.1 1.2.1 3.6s0 2.7-.1 3.6c-.1 2.4-1.3 3.6-3.7 3.7-.9.1-1.2.1-3.6.1s-2.7 0-3.6-.1c-2.4-.1-3.6-1.3-3.7-3.7-.1-.9-.1-1.2-.1-3.6s0-2.7.1-3.6c.1-2.4 1.3-3.6 3.7-3.7.9-.1 1.2-.1 3.6-.1zM12 3c-2.4 0-2.8 0-3.7.1C5 3.2 3.2 5 3.1 8.3 3 9.2 3 9.6 3 12s0 2.8.1 3.7c.1 3.3 1.9 5.1 5.2 5.2.9.1 1.3.1 3.7.1s2.8 0 3.7-.1c3.3-.1 5.1-1.9 5.2-5.2.1-.9.1-1.3.1-3.7s0-2.8-.1-3.7C20.8 5 19 3.2 15.7 3.1 14.8 3 14.4 3 12 3z"/></svg>',
 "tt": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M16.6 5.8A4.3 4.3 0 0 1 15.5 3h-3.1v12.4a2.6 2.6 0 1 1-1.8-2.5V9.7a5.7 5.7 0 1 0 4.9 5.7V9.1a7.3 7.3 0 0 0 4.3 1.4V7.4a4.3 4.3 0 0 1-3.2-1.6z"/></svg>',
}
SOCIAL = [("https://www.facebook.com/BellezzaPharmaEG", "fb", "فيسبوك"),
          ("https://www.instagram.com/bellezzapharma", "ig", "إنستجرام"),
          ("https://www.tiktok.com/@bellezza.pharma", "tt", "تيك توك")]


def wa_link(text):
    return WA + "?text=" + urllib.parse.quote(text)


def min_price(p):
    return min(v["price"] for v in p["variants"])


def count_ar(n):
    if n == 1:
        return "منتج واحد"
    if n == 2:
        return "منتجين"
    if 3 <= n <= 10:
        return f"{n} منتجات"
    return f"{n} منتج"


def size_line(p):
    s = " · ".join(v["size_ar"] for v in p["variants"])
    if p["options"]:
        n = len(p["options"])
        word = "روائح" if p["options_label"] == "الروائح" else "درجات"
        s += f" · {n} {word}" if n > 2 else f" · {'رائحتين' if word=='روائح' else 'درجتين'}"
    return s


def order_text(p):
    return f"السلام عليكم، عايز أطلب {p['name_ar']} ({p['name_en']})"


def card(p, b):
    multi = len(p["variants"]) > 1
    br = BRANDS[p["brand"]]
    search = " ".join([p["name_ar"], p["name_en"], br["ar"], br["en"], CATS[p["cat"]]["ar"], p["desc_ar"], p["desc_en"]]).lower()
    price = (f'<span class="from">من </span><b>{min_price(p)}</b> ج.م' if multi else f'<b>{min_price(p)}</b> ج.م')
    if multi or p["options"]:
        what = "الحجم" if multi else ("الرائحة" if p["options_label"] == "الروائح" else "الدرجة")
        action = f'<a class="add" href="{b}p/{p["slug"]}.html">اختار {what}</a>'
    else:
        action = f'<button type="button" class="add" data-add="{p["slug"]}">{ICON["cart"]}أضف للسلة</button>'
    return f'''<article class="card" data-cat="{p['cat']}" data-brand="{p['brand']}" data-price="{min_price(p)}" data-s="{e(search)}">
<a class="ph" href="{b}p/{p['slug']}.html" tabindex="-1" aria-hidden="true"><img src="{b}{p['img']}" alt="{e(p['name_ar'])}" width="720" height="720" loading="lazy"></a>
<div class="cb"><span class="br">{e(br['ar'])}</span><h3><a href="{b}p/{p['slug']}.html">{e(p['name_ar'])}</a></h3><p class="en" dir="ltr">{e(p['name_en'])}</p>
<div class="meta">{e(size_line(p))}</div><div class="pr">{price}</div>
<div class="ca">{action}<a class="wa-i" href="{e(wa_link(order_text(p)))}" target="_blank" rel="noopener" aria-label="اطلب {e(p['name_ar'])} على واتساب">{ICON['wa']}</a></div></div></article>'''


def head(title, desc, path, b, extra="", og_img="assets/photos/cover.jpg", search_meta="", en_path="en/"):
    return f'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
{search_meta}<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{path}">
<link rel="alternate" hreflang="ar" href="{SITE}{path}">
<link rel="alternate" hreflang="en" href="{SITE}{en_path}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}{og_img}">
<meta property="og:locale" content="ar_EG">
<meta name="theme-color" content="#E3141B">
<link rel="icon" href="{b}assets/logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{b}assets/store.css?v={ver('store.css')}">
{extra}</head>
<body data-base="{b}">
'''


def header(b, current="", en_link="en/index.html"):
    opts = "".join(f'<option value="{c["id"]}">{e(c["ar"])}</option>' for c in D["categories"])
    nav = "".join(f'<li><a href="{b}products.html#{c["id"]}"{" aria-current=\"page\"" if current==c["id"] else ""}>{e(c["ar"])}</a></li>' for c in D["categories"])
    home = b + "index.html"
    return f'''<div class="ann">أسعار الجمهور بالجنيه المصري، محدثة {D['updated_ar']} · للطلب والاستفسار <a href="tel:+201095033737" dir="ltr">{PHONE}</a></div>
<header class="hd">
 <div class="wrap row">
  <a class="logo" href="{home}" aria-label="بليزا فارما، الصفحة الرئيسية"><img src="{b}assets/logo.png" alt="Bellezza Pharma" width="74" height="49"></a>
  <form class="sf" role="search" action="{b}products.html" method="get">
   <label class="sr" for="hq">ابحث عن منتج</label>
   <input id="hq" name="q" type="search" placeholder="ابحث عن منتج، مثلا بيدرو أو واقي شمس" autocomplete="off">
   <select name="cat" aria-label="القسم"><option value="">كل الأقسام</option>{opts}</select>
   <button type="submit">بحث</button>
  </form>
  <div class="acts">
   <a class="ib lang" href="{b}{en_link}" hreflang="en" lang="en">English</a>
   <a class="ib wa" href="{WA}" target="_blank" rel="noopener" aria-label="واتساب">{ICON['wa']}<span class="t">واتساب</span></a>
   <a class="ib call" href="tel:+201095033737" aria-label="اتصل {PHONE}">{ICON['call']}<span class="t" dir="ltr">{PHONE}</span></a>
   <button type="button" class="ib cartb" id="cartBtn" aria-label="سلة الطلب">{ICON['cart']}<span class="t">السلة</span><span class="badge" id="cartN" hidden>0</span></button>
  </div>
 </div>
 <nav class="nv" aria-label="الأقسام"><div class="wrap"><ul>
  <li><a href="{b}products.html"{" aria-current=\"page\"" if current=="all" else ""}>كل المنتجات</a></li>{nav}
  <li class="sep" aria-hidden="true"></li>
  <li><a href="{home}#brands">البراندات</a></li><li><a href="{home}#export">التصدير</a></li><li><a href="{home}#offices">فروعنا</a></li><li><a href="{home}#payment">طرق الدفع</a></li><li><a href="{home}#contact">تواصل معنا</a></li>
 </ul></div></nav>
</header>
'''


def footer(b):
    home = b + "index.html"
    cats = "".join(f'<li><a href="{b}products.html#{c["id"]}">{e(c["ar"])}</a></li>' for c in D["categories"])
    soc = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{n}</a></li>' for u, i, n in SOCIAL)
    return f'''<footer class="ft">
 <div class="wrap cols">
  <div><a class="lg" href="{home}"><img src="{b}assets/logo.png" alt="Bellezza Pharma" width="74" height="49"></a>
   <p>بليزا فارما لمستحضرات التجميل والمكملات الغذائية، من 2015. بنوصل منتجاتنا للصيدليات ومحلات التجميل من فروعنا في الجيزة وطنطا وسوهاج.</p>
   <p>اسمنا بالإنجليزي <b dir="ltr">Bellezza Pharma</b> بحرفين z، ومقرنا الرئيسي في شارع الملك فيصل بالجيزة.</p></div>
  <div><h4>الأقسام</h4><ul><li><a href="{b}products.html">كل المنتجات</a></li>{cats}</ul></div>
  <div><h4>الشركة</h4><ul><li><a href="{home}#brands">البراندات</a></li><li><a href="{home}#export">التصدير والتوزيع</a></li><li><a href="{home}#offices">فروعنا</a></li><li><a href="{home}#payment">طرق الدفع</a></li><li><a href="{CATALOGUE}" target="_blank" rel="noopener">الكتالوج (PDF)</a></li><li><a href="{b}en/index.html" lang="en">English</a></li></ul></div>
  <div><h4>تواصل معنا</h4><ul><li><a href="tel:+201095033737" dir="ltr">{PHONE}</a></li><li><a href="tel:+20403759602" dir="ltr">040 375 9602</a></li><li><a href="mailto:info@bellezzapharma.com" dir="ltr">info@bellezzapharma.com</a></li>{soc}</ul></div>
 </div>
 <div class="wrap pays"><span>طرق الدفع:</span><b>فودافون كاش</b><b>تحويل بنكي CIB</b><b>إنستاباي</b><span>ومفيش دفع على الموقع، الطلب بيتأكد على واتساب.</span></div>
 <div class="wrap bot"><span>© بليزا فارما · Inspire confidence · تأسست 2015</span><span lang="en" dir="ltr">Lifestyle photos: Unsplash.</span></div>
</footer>
<a class="fab" href="{WA}" target="_blank" rel="noopener" aria-label="كلمنا على واتساب">{ICON['wa']}</a>
<div class="ov" id="ov" hidden></div>
<aside class="drawer" id="cart" aria-label="سلة الطلب" hidden>
 <div class="dh"><h2>سلة الطلب</h2><button type="button" id="cartX" aria-label="اقفل السلة">×</button></div>
 <div class="dl" id="cartList"></div>
 <div class="df">
  <div class="tot"><span>الإجمالي بسعر الجمهور</span><span><b id="cartTot">0</b> ج.م</span></div>
  <p class="dn">هنأكد معاك الطلب والتوصيل على واتساب، ومفيش دفع على الموقع.</p>
  <a class="btn" id="cartSend" href="{WA}" target="_blank" rel="noopener">{ICON['wa']}ابعت الطلب على واتساب</a>
  <button type="button" class="lnk" id="cartClear">فضّي السلة</button>
 </div>
</aside>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<script src="{b}assets/catalog.js?v={ver('catalog.js')}"></script>
<script src="{b}assets/store.js?v={ver('store.js')}"></script>
'''


def recent():
    return '''<section id="recent" hidden style="padding-top:8px"><div class="wrap"><div class="sh"><div><h2>شوفتها قبل كده</h2></div></div><div class="grid"></div></div></section>'''


def build_catalog():
    cat = {"p": {p["slug"]: {"ar": p["name_ar"], "en": p["name_en"], "img": p["img"], "br": BRANDS[p["brand"]]["ar"], "be": BRANDS[p["brand"]]["en"],
                             "v": [[v["size_ar"], v["price"], v["size_en"]] for v in p["variants"]], "o": p["options"]} for p in P}}
    open(os.path.join(ROOT, "assets", "catalog.js"), "w", encoding="utf-8").write(
        "/* built by tools/build.py from data/products.json */\nwindow.BZ_CAT=" + json.dumps(cat, ensure_ascii=False) + ";\n")


COPY_JS = '''document.querySelectorAll('[data-copy]').forEach(function(b){
  b.addEventListener('click',function(){
    var t=b.getAttribute('data-copy'),old=b.textContent;
    function done(){b.textContent='تم النسخ';b.classList.add('ok');setTimeout(function(){b.textContent=old;b.classList.remove('ok')},1600)}
    function fallback(){try{var ta=document.createElement('textarea');ta.value=t;ta.style.position='fixed';ta.style.opacity='0';document.body.appendChild(ta);ta.select();document.execCommand('copy');document.body.removeChild(ta);done()}catch(e){}}
    try{navigator.clipboard.writeText(t).then(done,fallback)}catch(e){fallback()}
  });
});'''

# Payment details: copied word for word from the current live page.
PAYMENT = '''<section id="payment">
  <div class="wrap">
    <div class="sh"><div>
      <h2>طرق الدفع</h2>
      <p>تقدر تدفع الفاتورة عن طريق فودافون كاش، أو تحويل بنكي على حسابنا في بنك CIB، أو إنستاباي.</p>
    </div></div>
    <div class="paygrid">
      <div class="pm">
        <h3>فودافون كاش</h3>
        <div class="prw"><div class="t"><div class="v" dir="ltr">01000069431</div></div><button class="copy-btn" data-copy="01000069431">نسخ</button></div>
        <div class="prw"><div class="t"><div class="v" dir="ltr">01036315989</div></div><button class="copy-btn" data-copy="01036315989">نسخ</button></div>
        <div class="prw"><div class="t"><div class="v" dir="ltr">01022874520</div></div><button class="copy-btn" data-copy="01022874520">نسخ</button></div>
        <p class="pnote">فيه رسوم تحويل 1%. يعني علشان تدفع 1,000 جنيه، حوّل 1,010 جنيه.</p>
      </div>
      <div class="pm">
        <h3>تحويل بنكي — CIB</h3>
        <div class="prw"><div class="t"><div class="k">رقم الحساب</div><div class="v" dir="ltr">100069957093</div></div><button class="copy-btn" data-copy="100069957093">نسخ</button></div>
        <div class="prw"><div class="t"><div class="k">اسم المستفيد (زي ما هو متسجل في البنك بالظبط)</div><div class="v" lang="ar">شركة بليزا فارما لمستحضرات التجميل والمكملات الغذائية</div></div><button class="copy-btn" data-copy="شركة بليزا فارما لمستحضرات التجميل والمكملات الغذائية">نسخ</button></div>
        <div class="prw"><div class="t"><div class="k">البنك</div><div class="v">البنك التجاري الدولي (CIB)</div></div></div>
      </div>
      <div class="pm">
        <h3>إنستاباي</h3>
        <ol class="steps">
          <li>افتح تطبيق إنستاباي واختار <b>إرسال أموال</b>.</li>
          <li>اختار <b>حساب بنكي</b> وبعدين اختار <b>CIB</b>.</li>
          <li>اكتب رقم الحساب <b dir="ltr">100069957093</b> واسم المستفيد الموجود تحت التحويل البنكي.</li>
        </ol>
        <button class="copy-btn" data-copy="100069957093" style="margin-top:14px">نسخ رقم الحساب</button>
      </div>
    </div>
    <p class="after">بعد الدفع، ابعت صورة التحويل على واتساب <a href="https://wa.me/201095033737" dir="ltr">01095033737</a> علشان نأكد الدفع.</p>
  </div>
</section>'''

ORG_LD = '''<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "@id": "https://bellezzapharma.github.io/#organization",
  "name": "Bellezza Pharma",
  "legalName": "شركة بليزا فارما لمستحضرات التجميل والمكملات الغذائية",
  "alternateName": ["بليزا فارما", "بيليزا فارما", "بلليزا فارما", "BellezzaPharma", "شركة بليزا فارما لمستحضرات التجميل والمكملات الغذائية", "Bellezza Pharma Egypt", "بليزا فارما مصر"],
  "url": "https://bellezzapharma.github.io/",
  "logo": "https://bellezzapharma.github.io/assets/logo.png",
  "slogan": "Inspire Confidence",
  "foundingDate": "2015",
  "description": "Bellezza Pharma (بليزا فارما) is an Egyptian cosmetics and food supplements company founded in 2015, with offices in Giza, Tanta and Sohag. Brands include Pedro, Suez, Baby Locca, Ivy, Omega, Sevapure, Norgin and Colors Lab.",
  "disambiguatingDescription": "Bellezza Pharma, spelled with a double z (Bellezza), the Egyptian cosmetics and food supplements company founded in 2015 with offices in Giza, Tanta and Sohag.",
  "areaServed": "EG",
  "contactPoint": {"@type": "ContactPoint", "contactType": "sales", "telephone": "+201095033737", "areaServed": "EG", "availableLanguage": ["Arabic", "English"]},
  "email": "info@bellezzapharma.com",
  "telephone": "+201095033737",
  "address": {"@type": "PostalAddress", "streetAddress": "Al Salam Tower, 2nd Floor, Al Taawon Area, King Faisal Main Street", "addressLocality": "Giza", "addressRegion": "Giza", "addressCountry": "EG"},
  "brand": __BRANDS__,
  "sameAs": [
    "https://www.facebook.com/BellezzaPharmaEG",
    "https://www.instagram.com/bellezzapharma",
    "https://www.tiktok.com/@bellezza.pharma"
  ],
  "location": [
    {"@type": "Place", "name": "Bellezza Pharma — Head Office, Giza",
     "address": {"@type": "PostalAddress", "streetAddress": "Al Salam Tower, 2nd Floor, Al Taawon Area, King Faisal Main Street", "addressLocality": "Giza", "addressCountry": "EG"}, "hasMap": "https://www.google.com/maps/search/?api=1&query=Al+Salam+Tower%2C+King+Faisal+Main+Street%2C+Al+Taawon%2C+Giza%2C+Egypt"},
    {"@type": "Place", "name": "Bellezza Pharma — Delta Branch, Tanta",
     "address": {"@type": "PostalAddress", "streetAddress": "Al Taqwa Tower, 2nd Floor, Al Wafaa Street, Stadium Area", "addressLocality": "Tanta", "addressRegion": "Gharbia", "addressCountry": "EG"}, "hasMap": "https://www.google.com/maps/search/?api=1&query=Al+Taqwa+Tower%2C+Al+Wafaa+Street%2C+Stadium+Area%2C+Tanta%2C+Gharbia%2C+Egypt"},
    {"@type": "Place", "name": "Bellezza Pharma — Upper Egypt Branch, Sohag",
     "address": {"@type": "PostalAddress", "streetAddress": "Al Tahrir Tower, 3rd Floor, Al Tahrir Street, Al Malek City Area", "addressLocality": "Sohag", "addressCountry": "EG"}, "hasMap": "https://www.google.com/maps/search/?api=1&query=Al+Tahrir+Tower%2C+Al+Tahrir+Street%2C+Sohag%2C+Egypt"}
  ]
}
</script>
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "WebSite",
  "name": "Bellezza Pharma",
  "alternateName": ["بليزا فارما", "بيليزا فارما", "Bellezza Pharma Egypt"],
  "url": "https://bellezzapharma.github.io/",
  "publisher": {"@id": "https://bellezzapharma.github.io/#organization"}
}
</script>
'''

ORG_LD = ORG_LD.replace("__BRANDS__", json.dumps([{"@type": "Brand", "name": x["en"]} for x in D["brands"]], ensure_ascii=False))

TABS_JS = '''{
const tabs=document.querySelectorAll('[data-tab]'),cards=document.querySelectorAll('#home-grid .card');
tabs.forEach(t=>t.addEventListener('click',()=>{
  tabs.forEach(x=>x.setAttribute('aria-pressed',x===t?'true':'false'));
  const c=t.dataset.tab;let n=0;
  cards.forEach(k=>{const ok=c==='all'?n<8:k.dataset.cat===c;k.hidden=!ok;if(ok)n++;});
}));
document.querySelector('[data-tab="all"]').click();
}'''


def build_index():
    b = ""
    brand_count = {}
    for p in P:
        brand_count[p["brand"]] = brand_count.get(p["brand"], 0) + 1
    first_img = {}
    for p in P:
        first_img.setdefault(p["brand"], p["img"])
    first_img["pedro"] = "assets/products/pedro-shampoo.jpg"
    brands = "".join(f'<a href="products.html#brand-{x["id"]}"><img src="{first_img[x["id"]]}" alt="" width="720" height="720" loading="lazy"><b dir="ltr">{e(x["en"])}</b><span>{e(x["ar"])} · {count_ar(brand_count.get(x["id"],0))}</span></a>' for x in D["brands"])
    SL = [
        ("assets/photos/cover.jpg", "center 40%", "h1", "بليزا فارما، عناية بالشعر والبشرة والصحة صناعة مصرية", "بليزا فارما (Bellezza Pharma، وبتتكتب كمان بيليزا فارما) من 2015 بتوفر مستحضرات التجميل والمكملات الغذائية للصيدليات ومحلات التجميل، من فروعنا في الجيزة وطنطا وسوهاج.", "products.html", "تسوق كل المنتجات"),
        ("assets/photos/hair.jpg", "center 35%", "h2", "بيدرو للعناية بالشعر", "سيرم بالكافيين وشامبو بالبروكابيل، بيساعدوا على الحد من تساقط الشعر.", "products.html#brand-pedro", "شوف منتجات بيدرو"),
        ("assets/photos/skin.jpg", "center 40%", "h2", "واقي شمس نورجين SPF 50+", "حماية واسعة من UVA وUVB، مرطب ومقاوم للماء ولا يسد المسام. 50 جم و100 جم.", "p/norgin-sunscreen.html", "شوف نورجين"),
        ("assets/photos/body.jpg", "center 40%", "h2", "سيفابيور، حماية 48 ساعة", "رول أون وسبراي مضاد للتعرق بفيتامين سي، والرول أون بخمس روائح.", "products.html#brand-sevapure", "شوف سيفابيور"),
        ("assets/photos/sup.jpg", "center 40%", "h2", "مكملات بليزا الغذائية", "فيتا برو، أوميجا 3، نقط فيتامين د3، شراب آيفي وألفا أميليز.", "products.html#supplements", "شوف المكملات"),
        ("assets/photos/baby.jpg", "center 40%", "h2", "بيبي لوكا لحديثي الولادة", "سبراي موضعي للعناية بسرة المولود، 60 مل و100 مل.", "products.html#brand-baby-locca", "شوف بيبي لوكا"),
    ]
    wa_btn = f'<a class="btn ghost" href="{WA}" target="_blank" rel="noopener">{ICON["wa"]}اطلب على واتساب</a>'
    slides = "".join(f'<div class="slide" role="group" aria-roledescription="slide" aria-label="{i+1} من {len(SL)}" style="background-image:url(\'{img}\');background-position:{pos}"><div class="st"><{h}>{t}</{h}><p>{d}</p><div class="b"><a class="btn wh" href="{u}">{c}</a>{wa_btn if i == 0 else ""}</div></div></div>' for i, (img, pos, h, t, d, u, c) in enumerate(SL))
    dots = "".join(f'<button type="button" aria-label="الشريحة {i+1}"></button>' for i in range(len(SL)))
    cats = "".join(f'<a href="products.html#{c["id"]}"><div class="c" style="background-image:url(\'{c["img"]}\')" role="img" aria-label="{e(c["ar"])}"></div><b>{e(c["ar"])}</b><span>{count_ar(sum(1 for p in P if p["cat"]==c["id"]))}</span></a>' for c in D["categories"])
    tabs = '<button data-tab="all" aria-pressed="true">الكل</button>' + "".join(f'<button data-tab="{c["id"]}" aria-pressed="false">{e(c["ar"])}</button>' for c in D["categories"])
    grid = "".join(card(p, b) for p in P)
    soc = "".join(f'<a href="{u}" target="_blank" rel="noopener">{ICON[i]}{n}</a>' for u, i, n in SOCIAL)
    meta_search = '<meta name="claude:search" content="Arabic right-to-left website for an Egyptian cosmetics and food supplements company, laid out like an online beauty store. Visitors search products, browse categories and brands, see product cards with consumer prices in Egyptian pounds and order on WhatsApp. Red and white brand look with offices, contact and payment details.">\n'
    out = head("بليزا فارما Bellezza Pharma | مستحضرات تجميل ومكملات غذائية مصرية",
               "بليزا فارما (Bellezza Pharma) شركة مصرية لمستحضرات التجميل والمكملات الغذائية من 2015. منتجات بيدرو وسويس وبيبي لوكا ونورجين وسيفابيور وكولورز لاب بأسعار الجمهور، وفروع في الجيزة وطنطا وسوهاج.",
               "", b, ORG_LD, search_meta=meta_search)
    out += header(b)
    out += f'''<main>
<section class="hero"><div class="wrap">
 <div class="car" role="region" aria-roledescription="carousel" aria-label="أهم منتجات بليزا فارما" tabindex="0">
  <div class="slides">{slides}</div>
  <button type="button" class="cnav prev" aria-label="السابق">›</button><button type="button" class="cnav next" aria-label="التالي">‹</button>
  <div class="dots">{dots}</div>
 </div>
</div></section>

<div class="trust"><div class="wrap"><ul>
 <li>{ICON['shield']}<div><b>من 2015</b><span>خبرة في التجميل والمكملات</span></div></li>
 <li>{ICON['pin']}<div><b>3 فروع</b><span>الجيزة وطنطا وسوهاج</span></div></li>
 <li>{ICON['truck']}<div><b>للصيدليات والمحلات</b><span>فرق مبيعات بتوصل لكل مكان</span></div></li>
 <li>{ICON['card']}<div><b>دفع سهل</b><span>فودافون كاش وCIB وإنستاباي</span></div></li>
</ul></div></div>

<section id="brands"><div class="wrap">
 <div class="sh"><div><h2>براندات بليزا فارما</h2><p>اختار البراند وشوف كل منتجاته وأسعاره.</p></div><a class="all" href="products.html">كل المنتجات ←</a></div>
 <div class="brands">{brands}</div>
</div></section>

<section style="padding-top:0"><div class="wrap">
 <div class="sh"><div><h2>تسوق حسب القسم</h2></div></div>
 <div class="cg">{cats}</div>
</div></section>

<section style="padding-top:8px"><div class="wrap">
 <div class="sh"><div><h2>منتجاتنا</h2><p>أسعار الجمهور بالجنيه المصري، محدثة {D['updated_ar']}.</p></div><a class="all" href="products.html">شوف الـ {len(P)} منتج ←</a></div>
 <div class="tabs" role="group" aria-label="اختار القسم">{tabs}</div>
 <div class="grid" id="home-grid">{grid}</div>
</div></section>

{recent()}
<section class="trade"><div class="wrap">
 <div><h2>بتطلب لصيدلية أو محل تجميل؟</h2><p>كلم فريق المبيعات أو ابعتلنا على واتساب علشان شروط التعامل والتوصيل.</p></div>
 <div class="b"><a class="btn" href="tel:+201095033737">{ICON['call']}<span dir="ltr">{PHONE}</span></a><a class="btn line" href="{WA}" target="_blank" rel="noopener">{ICON['wa']}واتساب</a></div>
</div></section>

<section id="export"><div class="wrap exp">
 <div>
  <div class="sh" style="margin-bottom:18px"><div><h2>التصدير والتوزيع</h2><p>بندور على موزعين ومستوردين ووكلاء في الخليج والعراق والأردن وليبيا والسودان وأفريقيا.</p><p class="en" lang="en" dir="ltr">Export and distribution: we are looking for distributors, importers and agents in the Gulf, Iraq, Jordan, Libya, Sudan and Africa.</p></div></div>
  <ul>
   <li>33 صنف في المكملات الغذائية ومنتجات الأطفال ومستحضرات التجميل</li>
   <li>كتالوج بالعربي والإنجليزي</li>
   <li>مواد تسويقية لكل منتج</li>
   <li>عينات وأوراق التسجيل وعروض أسعار عند الطلب</li>
  </ul>
  <div class="b"><a class="btn wh" href="{CATALOGUE}" target="_blank" rel="noopener">حمّل الكتالوج (PDF)</a><a class="btn ghost" href="mailto:info@bellezzapharma.com?subject=Export%20enquiry">ابعت استفسار</a></div>
 </div>
 <div class="ph" role="img" aria-label="سيدة بتحط كريم على وشها"></div>
</div></section>

<section id="offices"><div class="wrap">
 <div class="sh"><div><h2>فروعنا</h2><p>تلات فروع علشان فرقنا توصل للصيدليات في كل مكان.</p></div></div>
 <div class="offs">
  <div class="off"><h3>الجيزة</h3><div class="rg">المقر الرئيسي</div><address>برج السلام، الدور التاني، منطقة التعاون، شارع الملك فيصل الرئيسي، الجيزة</address><p class="en" lang="en" dir="ltr">Al Salam Tower, 2nd Floor, Al Taawon Area, King Faisal Main Street, Giza</p><a class="map" href="https://www.google.com/maps/search/?api=1&amp;query=Al+Salam+Tower%2C+King+Faisal+Main+Street%2C+Al+Taawon%2C+Giza%2C+Egypt" target="_blank" rel="noopener">افتح على الخريطة</a></div>
  <div class="off"><h3>طنطا</h3><div class="rg">فرع الدلتا</div><address>برج التقوى، الدور التاني، شارع الوفاء، منطقة الاستاد، طنطا، الغربية</address><p class="en" lang="en" dir="ltr">Al Taqwa Tower, 2nd Floor, Al Wafaa Street, Stadium Area, Tanta, Gharbia</p><a class="map" href="https://www.google.com/maps/search/?api=1&amp;query=Al+Taqwa+Tower%2C+Al+Wafaa+Street%2C+Stadium+Area%2C+Tanta%2C+Gharbia%2C+Egypt" target="_blank" rel="noopener">افتح على الخريطة</a></div>
  <div class="off"><h3>سوهاج</h3><div class="rg">فرع الصعيد</div><address>برج التحرير، الدور التالت، شارع التحرير، منطقة مدينة الملك، سوهاج</address><p class="en" lang="en" dir="ltr">Al Tahrir Tower, 3rd Floor, Al Tahrir Street, Al Malek City Area, Sohag</p><a class="map" href="https://www.google.com/maps/search/?api=1&amp;query=Al+Tahrir+Tower%2C+Al+Tahrir+Street%2C+Sohag%2C+Egypt" target="_blank" rel="noopener">افتح على الخريطة</a></div>
 </div>
</div></section>

<section id="contact"><div class="wrap">
 <div class="sh"><div><h2>تواصل معنا</h2><p>للطلبات والتوزيع واستفسارات التصدير.</p></div></div>
 <div class="ct">
  <div class="ci"><div class="k">موبايل وواتساب</div><a class="v" href="tel:+201095033737" dir="ltr">{PHONE}</a></div>
  <div class="ci"><div class="k">تليفون أرضي</div><a class="v" href="tel:+20403759602" dir="ltr">040 375 9602</a></div>
  <div class="ci"><div class="k">الإيميل</div><a class="v" href="mailto:info@bellezzapharma.com" dir="ltr" style="font-size:18px">info@bellezzapharma.com</a></div>
 </div>
 <div class="socials">{soc}</div>
</div></section>

{PAYMENT}
</main>
'''
    out += footer(b)
    out += f"<script>\n{COPY_JS}\n{TABS_JS}\n</script>\n</body>\n</html>\n"
    open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(out)


PRODUCTS_JS = '''{
const q=document.getElementById('q'),cat=document.getElementById('cat'),brand=document.getElementById('brand'),sort=document.getElementById('sort');
const grid=document.getElementById('grid'),cards=[...grid.querySelectorAll('.card')],empty=document.getElementById('empty'),count=document.getElementById('count');
const title=document.getElementById('ttl'),base=title.textContent;
const cats=JSON.parse(document.getElementById('cats').textContent),brands=JSON.parse(document.getElementById('brands').textContent);
cards.forEach((c,i)=>c.dataset.i=i);
function apply(){
  const s=q.value.trim().toLowerCase(),c=cat.value,b=brand.value;let n=0;
  cards.forEach(k=>{const ok=(!c||k.dataset.cat===c)&&(!b||k.dataset.brand===b)&&(!s||k.dataset.s.indexOf(s)>-1);k.hidden=!ok;if(ok)n++;});
  const o=sort.value,list=[...cards].sort((a,z)=>o==='low'?a.dataset.price-z.dataset.price:o==='high'?z.dataset.price-a.dataset.price:a.dataset.i-z.dataset.i);
  list.forEach(k=>grid.appendChild(k));
  empty.style.display=n?'none':'block';
  count.textContent=n+' منتج';
  title.textContent=c?cats[c]:b?brands[b]:base;
  document.querySelectorAll('[data-chip]').forEach(x=>x.setAttribute('aria-pressed',x.dataset.chip===c?'true':'false'));
}
function fromUrl(){
  const p=new URLSearchParams(location.search),h=decodeURIComponent(location.hash.slice(1));
  if(p.get('q'))q.value=p.get('q');
  if(p.get('cat'))cat.value=p.get('cat');
  if(h.startsWith('brand-')){brand.value=h.slice(6);cat.value='';}
  else if(h&&cats[h]){cat.value=h;brand.value='';}
  apply();
}
[q,cat,brand,sort].forEach(x=>x.addEventListener(x===q?'input':'change',apply));
document.querySelectorAll('[data-chip]').forEach(x=>x.addEventListener('click',()=>{cat.value=x.dataset.chip;brand.value='';apply();}));
window.addEventListener('hashchange',fromUrl);
fromUrl();
}'''


def build_products():
    b = ""
    chips = '<button data-chip="" aria-pressed="true">الكل</button>' + "".join(f'<button data-chip="{c["id"]}" aria-pressed="false">{e(c["ar"])}</button>' for c in D["categories"])
    copts = '<option value="">كل الأقسام</option>' + "".join(f'<option value="{c["id"]}">{e(c["ar"])}</option>' for c in D["categories"])
    bopts = '<option value="">كل البراندات</option>' + "".join(f'<option value="{x["id"]}">{e(x["ar"])} · {e(x["en"])}</option>' for x in D["brands"])
    grid = "".join(card(p, b) for p in P)
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": "منتجات بليزا فارما",
          "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{SITE}p/{p['slug']}.html", "name": p["name_ar"]} for i, p in enumerate(P)]}
    extra = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>\n"
    out = head("كل المنتجات والأسعار | بليزا فارما",
               "كل منتجات بليزا فارما: مكملات غذائية ومنتجات أطفال ومستحضرات للشعر والوجه والجسم، بأسعار الجمهور بالجنيه المصري، محدثة " + D["updated_ar"] + ".",
               "products.html", b, extra, en_path="en/products.html")
    out += header(b, "all", "en/products.html")
    out += f'''<main><div class="wrap">
<div class="pg-head"><div class="crumbs"><a href="index.html">الرئيسية</a> / المنتجات</div><h1 id="ttl">كل المنتجات والأسعار</h1><p>أسعار الجمهور بالجنيه المصري، محدثة {D['updated_ar']}. <a href="{CATALOGUE}" target="_blank" rel="noopener">حمّل الكتالوج (PDF)</a></p></div>
<div class="tools">
 <label class="sr" for="q">ابحث</label><input id="q" type="search" placeholder="ابحث عن منتج، مثلا بيدرو أو واقي شمس" autocomplete="off">
 <label class="sr" for="cat">القسم</label><select id="cat">{copts}</select>
 <label class="sr" for="brand">البراند</label><select id="brand">{bopts}</select>
 <label class="sr" for="sort">الترتيب</label><select id="sort"><option value="">الترتيب الافتراضي</option><option value="low">السعر: من الأقل</option><option value="high">السعر: من الأعلى</option></select>
</div>
<div class="tabs" role="group" aria-label="الأقسام">{chips}</div>
<p class="count" id="count" aria-live="polite">{len(P)} منتج</p>
<div class="grid" id="grid">{grid}</div>
<p class="empty" id="empty">مفيش منتج بالاسم ده. جرّب اسم براند زي سيفابيور.</p>
</div>
<section class="trade" style="margin-top:48px"><div class="wrap">
 <div><h2>بتطلب لصيدلية أو محل تجميل؟</h2><p>كلم فريق المبيعات أو ابعتلنا على واتساب علشان شروط التعامل والتوصيل.</p></div>
 <div class="b"><a class="btn" href="tel:+201095033737">{ICON['call']}<span dir="ltr">{PHONE}</span></a><a class="btn line" href="{WA}" target="_blank" rel="noopener">{ICON['wa']}واتساب</a></div>
</div></section>
</main>
<script type="application/json" id="cats">{json.dumps({c["id"]: c["ar"] for c in D["categories"]}, ensure_ascii=False)}</script>
<script type="application/json" id="brands">{json.dumps({x["id"]: "منتجات " + x["ar"] for x in D["brands"]}, ensure_ascii=False)}</script>
'''
    out += footer(b)
    out += f"<script>\n{PRODUCTS_JS}\n</script>\n</body>\n</html>\n"
    open(os.path.join(ROOT, "products.html"), "w", encoding="utf-8").write(out)


def build_product(p):
    b = "../"
    br = BRANDS[p["brand"]]
    c = CATS[p["cat"]]
    multi = len(p["variants"]) > 1
    price = f'{p["variants"][0]["price"]} <small>ج.م</small>'
    sizes = ""
    if multi:
        sizes = '<fieldset class="pick"><legend>الحجم</legend>' + "".join(
            f'<label><input type="radio" name="v" value="{i}"{" checked" if i == 0 else ""}><span>{e(v["size_ar"])} · {v["price"]} ج.م</span></label>' for i, v in enumerate(p["variants"])) + "</fieldset>"
    choose = ""
    if p["options"]:
        lab = "الرائحة" if p["options_label"] == "الروائح" else "الدرجة"
        choose = f'<fieldset class="pick"><legend>اختار {lab}</legend>' + "".join(
            f'<label><input type="radio" name="o" value="{i}"{" checked" if i == 0 else ""}><span>{e(a)} <small dir="ltr">{e(en)}</small></span></label>' for i, (a, en) in enumerate(p["options"])) + "</fieldset>"
    vs = "".join(f'<div class="v"><span>{e(v["size_ar"])} <span class="note" dir="ltr">{e(v["size_en"])}</span></span><b>{v["price"]} ج.م</b></div>' for v in p["variants"]) if multi else ""
    opts = ""
    if p["options"]:
        opts = f'<div class="opts"><h2>{p["options_label"]} المتاحة</h2><ul>' + "".join(f'<li>{e(a)} <span dir="ltr">{e(en)}</span></li>' for a, en in p["options"]) + "</ul></div>"
    related = [x for x in P if x["cat"] == p["cat"] and x["slug"] != p["slug"]][:4]
    if len(related) < 4:
        related += [x for x in P if x["brand"] == p["brand"] and x not in related and x["slug"] != p["slug"]][: 4 - len(related)]
    rel = "".join(card(x, b) for x in related)
    offers = [{"@type": "Offer", "price": str(v["price"]), "priceCurrency": "EGP", "name": v["size_en"]} for v in p["variants"]]
    ld = {"@context": "https://schema.org", "@type": "Product", "name": p["name_en"], "alternateName": p["name_ar"],
          "image": SITE + p["img"], "description": p["desc_ar"] + " " + p["desc_en"], "category": c["en"],
          "brand": {"@type": "Brand", "name": br["en"]}, "manufacturer": {"@type": "Organization", "@id": SITE + "#organization", "name": "Bellezza Pharma", "url": SITE},
          "offers": offers[0] if len(offers) == 1 else offers}
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "بليزا فارما", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": c["ar"], "item": SITE + "products.html#" + c["id"]},
        {"@type": "ListItem", "position": 3, "name": p["name_ar"]}]}
    extra = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>\n" + '<script type="application/ld+json">' + json.dumps(bc, ensure_ascii=False) + "</script>\n"
    out = head(f"{p['name_ar']} | {p['name_en']} | بليزا فارما", f"{p['name_ar']} ({p['name_en']}): {p['desc_ar']} سعر الجمهور {min_price(p)} ج.م.",
               f"p/{p['slug']}.html", b, extra, og_img=p["img"], en_path=f"en/p/{p['slug']}.html")
    out += header(b, p["cat"], f"en/p/{p['slug']}.html")
    out += f'''<main><div class="wrap">
<div class="pg-head" style="padding-bottom:0"><div class="crumbs"><a href="../index.html">الرئيسية</a> / <a href="../products.html#{c['id']}">{e(c['ar'])}</a> / {e(p['name_ar'])}</div></div>
<div class="pd">
 <div class="gal"><img src="../{p['img']}" alt="{e(p['name_ar'])}" width="720" height="720"></div>
 <div>
  <a class="br" href="../products.html#brand-{br['id']}">{e(br['ar'])} · <span dir="ltr">{e(br['en'])}</span></a>
  <h1>{e(p['name_ar'])}</h1>
  <p class="en" dir="ltr">{e(p['name_en'])}</p>
  <div class="price" id="pprice">{price}</div>
  <p class="note">سعر الجمهور بالجنيه المصري، محدث {D['updated_ar']}{'' if multi else ' · ' + e(p['variants'][0]['size_ar'])}</p>
  <form class="buyf" data-slug="{p['slug']}">
   {sizes}{choose}
   <div class="buyrow">
    <div class="qty"><button type="button" data-q="1" aria-label="زوّد الكمية">+</button><label class="sr" for="qty">الكمية</label><input id="qty" type="number" min="1" max="99" value="1" inputmode="numeric"><button type="button" data-q="-1" aria-label="قلّل الكمية">−</button></div>
    <button type="submit" class="btn">{ICON['cart']}أضف للسلة</button>
    <a class="btn line wa-now" href="{e(wa_link(order_text(p)))}" target="_blank" rel="noopener">{ICON['wa']}اطلب على واتساب</a>
   </div>
  </form>
  <div class="desc"><h2>عن المنتج</h2><p>{e(p['desc_ar'])}</p><p dir="ltr" lang="en">{e(p['desc_en'])}</p></div>
  <ul class="perks"><li>للصيدليات ومحلات التجميل: كلمنا على <a href="tel:+201095033737" dir="ltr">{PHONE}</a> علشان شروط التعامل والتوصيل.</li><li>مفيش دفع على الموقع. السلة بتتبعت لنا على واتساب ونأكد معاك الطلب.</li><li>الدفع بفودافون كاش أو تحويل على CIB أو إنستاباي. <a href="../index.html#payment">شوف طرق الدفع</a></li></ul>
 </div>
</div>
<div class="sh"><div><h2>منتجات ممكن تعجبك</h2></div><a class="all" href="../products.html#{c['id']}">كل {e(c['ar'])} ←</a></div>
<div class="grid" style="margin-bottom:24px">{rel}</div>
</div>
{recent()}
</main>
'''
    out += footer(b)
    out += "</body>\n</html>\n"
    os.makedirs(os.path.join(ROOT, "p"), exist_ok=True)
    open(os.path.join(ROOT, "p", p["slug"] + ".html"), "w", encoding="utf-8").write(out)


def build_sitemap():
    urls = ["", "products.html"] + [f"p/{p['slug']}.html" for p in P] + ["en/", "en/products.html"] + [f"en/p/{p['slug']}.html" for p in P]
    today = __import__("datetime").date.today().isoformat()
    body = "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{today}</lastmod></url>\n" for u in urls)
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + "</urlset>\n")


if __name__ == "__main__":
    build_catalog()
    build_index()
    build_products()
    for p in P:
        build_product(p)
    build_sitemap()
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import build_en
    build_en.build_all()
    print("built", len(P), "product pages in Arabic and English")
