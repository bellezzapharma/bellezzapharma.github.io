#!/usr/bin/env python3
"""English pages of the Bellezza Pharma site, in the same store design as the Arabic pages.

tools/build.py runs this after the Arabic pages, so one command builds both:  python3 tools/build.py
It writes en/index.html, en/products.html and en/p/<slug>.html from data/products.json.
"""
import json, os
import build as B

ROOT, SITE, D, P, CATS, BRANDS = B.ROOT, B.SITE, B.D, B.P, B.CATS, B.BRANDS
ICON, PHONE, WA, CATALOGUE, e = B.ICON, B.PHONE, B.WA, B.CATALOGUE, B.e
SOCIAL = [(u, i, n) for (u, i, _), n in zip(B.SOCIAL, ["Facebook", "Instagram", "TikTok"])]
UPDATED = "December 2026"
BLURB = {
    "supplements": "Vita Pro, Ivy syrup, Omega-3, Vitamin D3 drops and Alpha Amylase.",
    "baby-care": "Baby Locca umbilical cord spray and Pedro oral care spray.",
    "hair-care": "Pedro caffeine serums and anti-hair fall shampoo, Strands of Herbs leave-in.",
    "skin-care": "Jackstril facial wash, Treo vitamin C serum, whitening cream, Suez, Norgin SPF 50+ and Colors-Lab concealer.",
    "body-care": "Sevapure roll-ons and sprays, Dianty-Glam body mists and Pedro intimate wash.",
}
# Payment details: the same numbers, account and beneficiary name as the Arabic page, with English wording.
PAYMENT = '''<section id="payment">
  <div class="wrap">
    <div class="sh"><div>
      <h2>Payment</h2>
      <p>You can pay your invoice by Vodafone Cash, by bank transfer to our account at CIB, or by InstaPay.</p>
    </div></div>
    <div class="paygrid">
      <div class="pm">
        <h3>Vodafone Cash</h3>
        <div class="prw"><div class="t"><div class="v">01000069431</div></div><button class="copy-btn" data-copy="01000069431">Copy</button></div>
        <div class="prw"><div class="t"><div class="v">01036315989</div></div><button class="copy-btn" data-copy="01036315989">Copy</button></div>
        <div class="prw"><div class="t"><div class="v">01022874520</div></div><button class="copy-btn" data-copy="01022874520">Copy</button></div>
        <p class="pnote">There is a 1% transfer fee. To pay EGP 1,000, transfer EGP 1,010.</p>
      </div>
      <div class="pm">
        <h3>Bank transfer — CIB</h3>
        <div class="prw"><div class="t"><div class="k">Account number</div><div class="v">100069957093</div></div><button class="copy-btn" data-copy="100069957093">Copy</button></div>
        <div class="prw"><div class="t"><div class="k">Beneficiary name (in Arabic, exactly as registered at the bank)</div><div class="v" lang="ar" dir="rtl">شركة بليزا فارما لمستحضرات التجميل والمكملات الغذائية</div></div><button class="copy-btn" data-copy="شركة بليزا فارما لمستحضرات التجميل والمكملات الغذائية">Copy</button></div>
        <div class="prw"><div class="t"><div class="k">Bank</div><div class="v">Commercial International Bank (CIB)</div></div></div>
      </div>
      <div class="pm">
        <h3>InstaPay</h3>
        <ol class="steps">
          <li>Open the InstaPay app and choose <b>Send money</b>.</li>
          <li>Choose <b>Bank account</b>, then choose <b>CIB</b>.</li>
          <li>Enter the account number <b>100069957093</b> and the beneficiary name shown under bank transfer.</li>
        </ol>
        <button class="copy-btn" data-copy="100069957093" style="margin-top:14px">Copy account number</button>
      </div>
    </div>
    <p class="after">After paying, send a screenshot of the transfer on WhatsApp to <a href="https://wa.me/201095033737">01095033737</a> so we can confirm the payment.</p>
  </div>
</section>'''
COPY_JS = B.COPY_JS.replace("'تم النسخ'", "'Copied'")
assert COPY_JS != B.COPY_JS


def count_en(n):
    return "1 product" if n == 1 else f"{n} products"


def opt_word(p):
    return "scents" if p["options_label"] == "الروائح" else "shades"


def size_line(p):
    s = " · ".join(v["size_en"] for v in p["variants"])
    if p["options"]:
        s += f" · {len(p['options'])} {opt_word(p)}"
    return s


def order_text(p):
    return f"Hello, I'd like to order {p['name_en']} ({p['name_ar']})"


def money(n):
    return f"EGP <b>{n}</b>"


def card(p, a, l):
    """a: path to the site root (assets), l: path to the English root (pages)."""
    multi = len(p["variants"]) > 1
    br = BRANDS[p["brand"]]
    search = " ".join([p["name_ar"], p["name_en"], br["ar"], br["en"], CATS[p["cat"]]["ar"], CATS[p["cat"]]["en"], p["desc_ar"], p["desc_en"]]).lower()
    price = (f'<span class="from">from </span>{money(B.min_price(p))}' if multi else money(B.min_price(p)))
    if multi or p["options"]:
        what = "size" if multi else opt_word(p)[:-1]
        action = f'<a class="add" href="{l}p/{p["slug"]}.html">Choose {what}</a>'
    else:
        action = f'<button type="button" class="add" data-add="{p["slug"]}">{ICON["cart"]}Add to basket</button>'
    return f'''<article class="card" data-cat="{p['cat']}" data-brand="{p['brand']}" data-price="{B.min_price(p)}" data-s="{e(search)}">
<a class="ph" href="{l}p/{p['slug']}.html" tabindex="-1" aria-hidden="true"><img src="{a}{p['img']}" alt="{e(p['name_en'])}" width="720" height="720" loading="lazy"></a>
<div class="cb"><span class="br">{e(br['en'])}</span><h3><a href="{l}p/{p['slug']}.html">{e(p['name_en'])}</a></h3><p class="en" dir="rtl" lang="ar">{e(p['name_ar'])}</p>
<div class="meta">{e(size_line(p))}</div><div class="pr">{price}</div>
<div class="ca">{action}<a class="wa-i" href="{e(B.wa_link(order_text(p)))}" target="_blank" rel="noopener" aria-label="Order {e(p['name_en'])} on WhatsApp">{ICON['wa']}</a></div></div></article>'''


def head(title, desc, path, ar_path, a, l, extra="", og_img="assets/photos/cover.jpg"):
    return f'''<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{path}">
<link rel="alternate" hreflang="en" href="{SITE}{path}">
<link rel="alternate" hreflang="ar" href="{SITE}{ar_path}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}{og_img}">
<meta property="og:locale" content="en_US">
<meta name="theme-color" content="#E3141B">
<link rel="icon" href="{a}assets/logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{a}assets/store.css?v={B.ver('store.css')}">
{extra}</head>
<body data-base="{a}" data-link="{l}">
'''


def header(a, l, ar_link, current=""):
    opts = "".join(f'<option value="{c["id"]}">{e(c["en"])}</option>' for c in D["categories"])
    nav = "".join(f'<li><a href="{l}products.html#{c["id"]}"{" aria-current=\"page\"" if current==c["id"] else ""}>{e(c["en"])}</a></li>' for c in D["categories"])
    home = l + "index.html"
    return f'''<div class="ann">Consumer prices in Egyptian pounds, updated {UPDATED} · Orders and enquiries <a href="tel:+201095033737">{PHONE}</a></div>
<header class="hd">
 <div class="wrap row">
  <a class="logo" href="{home}" aria-label="Bellezza Pharma home"><img src="{a}assets/logo.png" alt="Bellezza Pharma" width="74" height="49"></a>
  <form class="sf" role="search" action="{l}products.html" method="get">
   <label class="sr" for="hq">Search products</label>
   <input id="hq" name="q" type="search" placeholder="Search products, e.g. Pedro or sunscreen" autocomplete="off">
   <select name="cat" aria-label="Category"><option value="">All categories</option>{opts}</select>
   <button type="submit">Search</button>
  </form>
  <div class="acts">
   <a class="ib lang" href="{a}{ar_link}" hreflang="ar" lang="ar">العربية</a>
   <a class="ib wa" href="{WA}" target="_blank" rel="noopener" aria-label="WhatsApp">{ICON['wa']}<span class="t">WhatsApp</span></a>
   <a class="ib call" href="tel:+201095033737" aria-label="Call {PHONE}">{ICON['call']}<span class="t">{PHONE}</span></a>
   <button type="button" class="ib cartb" id="cartBtn" aria-label="Order basket">{ICON['cart']}<span class="t">Basket</span><span class="badge" id="cartN" hidden>0</span></button>
  </div>
 </div>
 <nav class="nv" aria-label="Categories"><div class="wrap"><ul>
  <li><a href="{l}products.html"{" aria-current=\"page\"" if current=="all" else ""}>All products</a></li>{nav}
  <li class="sep" aria-hidden="true"></li>
  <li><a href="{home}#brands">Brands</a></li><li><a href="{home}#export">Export</a></li><li><a href="{home}#offices">Offices</a></li><li><a href="{home}#payment">Payment</a></li><li><a href="{home}#contact">Contact</a></li>
 </ul></div></nav>
</header>
'''


def footer(a, l, ar_link):
    home = l + "index.html"
    cats = "".join(f'<li><a href="{l}products.html#{c["id"]}">{e(c["en"])}</a></li>' for c in D["categories"])
    soc = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{n}</a></li>' for u, i, n in SOCIAL)
    return f'''<footer class="ft">
 <div class="wrap cols">
  <div><a class="lg" href="{home}"><img src="{a}assets/logo.png" alt="Bellezza Pharma" width="74" height="49"></a>
   <p>Bellezza Pharma, cosmetics and food supplements since 2015. We supply pharmacies and beauty shops from our offices in Giza, Tanta and Sohag.</p>
   <p>Our name is spelled <b>Bellezza</b>, with a double z. Head office: King Faisal Street, Giza.</p></div>
  <div><h4>Categories</h4><ul><li><a href="{l}products.html">All products</a></li>{cats}</ul></div>
  <div><h4>Company</h4><ul><li><a href="{home}#brands">Brands</a></li><li><a href="{home}#export">Export and distribution</a></li><li><a href="{home}#offices">Offices</a></li><li><a href="{home}#payment">Payment</a></li><li><a href="{CATALOGUE}" target="_blank" rel="noopener">Catalogue (PDF)</a></li><li><a href="{a}{ar_link}" lang="ar">العربية</a></li></ul></div>
  <div><h4>Contact</h4><ul><li><a href="tel:+201095033737">{PHONE}</a></li><li><a href="tel:+20403759602">040 375 9602</a></li><li><a href="mailto:info@bellezzapharma.com">info@bellezzapharma.com</a></li>{soc}</ul></div>
 </div>
 <div class="wrap pays"><span>Payment:</span><b>Vodafone Cash</b><b>CIB bank transfer</b><b>InstaPay</b><span>No payment on the website. Orders are confirmed on WhatsApp.</span></div>
 <div class="wrap bot"><span>© Bellezza Pharma · Inspire confidence · Founded 2015</span><span>Lifestyle photos: Unsplash.</span></div>
</footer>
<a class="fab" href="{WA}" target="_blank" rel="noopener" aria-label="Chat with us on WhatsApp">{ICON['wa']}</a>
<div class="ov" id="ov" hidden></div>
<aside class="drawer" id="cart" aria-label="Order basket" hidden>
 <div class="dh"><h2>Order basket</h2><button type="button" id="cartX" aria-label="Close basket">×</button></div>
 <div class="dl" id="cartList"></div>
 <div class="df">
  <div class="tot"><span>Total at consumer prices</span><span>EGP <b id="cartTot">0</b></span></div>
  <p class="dn">We confirm the order and delivery with you on WhatsApp. There is no payment on the website.</p>
  <a class="btn" id="cartSend" href="{WA}" target="_blank" rel="noopener">{ICON['wa']}Send order on WhatsApp</a>
  <button type="button" class="lnk" id="cartClear">Empty basket</button>
 </div>
</aside>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<script src="{a}assets/catalog.js?v={B.ver('catalog.js')}"></script>
<script src="{a}assets/store.js?v={B.ver('store.js')}"></script>
'''


def recent():
    return '''<section id="recent" hidden style="padding-top:8px"><div class="wrap"><div class="sh"><div><h2>Recently viewed</h2></div></div><div class="grid"></div></div></section>'''


def trade():
    return f'''<section class="trade"><div class="wrap">
 <div><h2>Ordering for a pharmacy or beauty shop?</h2><p>Call our sales team or message us on WhatsApp for trade terms and delivery.</p></div>
 <div class="b"><a class="btn" href="tel:+201095033737">{ICON['call']}<span>{PHONE}</span></a><a class="btn line" href="{WA}" target="_blank" rel="noopener">{ICON['wa']}WhatsApp</a></div>
</div></section>'''


def write(rel, html):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(html)


def build_index():
    a, l = "../", ""
    brand_count, first_img = {}, {}
    for p in P:
        brand_count[p["brand"]] = brand_count.get(p["brand"], 0) + 1
        first_img.setdefault(p["brand"], p["img"])
    first_img["pedro"] = "assets/products/pedro-shampoo.jpg"
    brands = "".join(f'<a href="products.html#brand-{x["id"]}"><img src="{a}{first_img[x["id"]]}" alt="" width="720" height="720" loading="lazy"><b>{e(x["en"])}</b><span>{count_en(brand_count.get(x["id"],0))}</span></a>' for x in D["brands"])
    SL = [
        ("assets/photos/cover.jpg", "center 40%", "h1", "Bellezza Pharma: hair, skin and wellness care, made in Egypt", "Bellezza Pharma has supplied cosmetics and food supplements to pharmacies and beauty shops since 2015, from offices in Giza, Tanta and Sohag.", "products.html", "Shop all products"),
        ("assets/photos/hair.jpg", "center 35%", "h2", "Pedro hair care", "Caffeine hair serums and a Procapil shampoo that help control hair loss.", "products.html#brand-pedro", "See Pedro products"),
        ("assets/photos/skin.jpg", "center 40%", "h2", "Norgin sunscreen SPF 50+", "Broad spectrum UVA/UVB, moisturizing, water resistant and non-comedogenic. 50 g and 100 g.", "p/norgin-sunscreen.html", "See Norgin"),
        ("assets/photos/body.jpg", "center 40%", "h2", "Sevapure, 48h protection", "Anti-perspirant roll-ons and sprays with vitamin C. The roll-on comes in five scents.", "products.html#brand-sevapure", "See Sevapure"),
        ("assets/photos/sup.jpg", "center 40%", "h2", "Bellezza food supplements", "Vita Pro, Omega-3, Vitamin D3 drops, Ivy syrup and Alpha Amylase.", "products.html#supplements", "See supplements"),
        ("assets/photos/baby.jpg", "center 40%", "h2", "Baby Locca for newborns", "Topical spray for newborn umbilical cord care, 60 ml and 100 ml.", "products.html#brand-baby-locca", "See Baby Locca"),
    ]
    wa_btn = f'<a class="btn ghost" href="{WA}" target="_blank" rel="noopener">{ICON["wa"]}Order on WhatsApp</a>'
    slides = "".join(f'<div class="slide" role="group" aria-roledescription="slide" aria-label="{i+1} of {len(SL)}" style="background-image:url(\'{a}{img}\');background-position:{pos}"><div class="st"><{h}>{t}</{h}><p>{d}</p><div class="b"><a class="btn wh" href="{u}">{c}</a>{wa_btn if i == 0 else ""}</div></div></div>' for i, (img, pos, h, t, d, u, c) in enumerate(SL))
    dots = "".join(f'<button type="button" aria-label="Slide {i+1}"></button>' for i in range(len(SL)))
    cats = "".join(f'<a href="products.html#{c["id"]}"><div class="c" style="background-image:url(\'{a}{c["img"]}\')" role="img" aria-label="{e(c["en"])}"></div><b>{e(c["en"])}</b><span>{count_en(sum(1 for p in P if p["cat"]==c["id"]))}</span></a>' for c in D["categories"])
    tabs = '<button data-tab="all" aria-pressed="true">All</button>' + "".join(f'<button data-tab="{c["id"]}" aria-pressed="false">{e(c["en"])}</button>' for c in D["categories"])
    grid = "".join(card(p, a, l) for p in P)
    soc = "".join(f'<a href="{u}" target="_blank" rel="noopener">{ICON[i]}{n}</a>' for u, i, n in SOCIAL)
    out = head("Bellezza Pharma | Cosmetics & Food Supplements, Egypt",
               "Bellezza Pharma is an Egyptian cosmetics and food supplements company founded in 2015. Pedro, Suez, Baby Locca, Norgin, Sevapure and Colors Lab at consumer prices, with offices in Giza, Tanta and Sohag.",
               "en/", "", a, l, B.ORG_LD)
    out += header(a, l, "index.html")
    out += f'''<main>
<section class="hero"><div class="wrap">
 <div class="car" role="region" aria-roledescription="carousel" aria-label="Bellezza Pharma highlights" tabindex="0">
  <div class="slides">{slides}</div>
  <button type="button" class="cnav prev" aria-label="Previous">‹</button><button type="button" class="cnav next" aria-label="Next">›</button>
  <div class="dots">{dots}</div>
 </div>
</div></section>

<div class="trust"><div class="wrap"><ul>
 <li>{ICON['shield']}<div><b>Since 2015</b><span>Cosmetics and supplements</span></div></li>
 <li>{ICON['pin']}<div><b>3 offices</b><span>Giza, Tanta and Sohag</span></div></li>
 <li>{ICON['truck']}<div><b>For pharmacies and shops</b><span>Sales teams across Egypt</span></div></li>
 <li>{ICON['card']}<div><b>Easy payment</b><span>Vodafone Cash, CIB and InstaPay</span></div></li>
</ul></div></div>

<section id="brands"><div class="wrap">
 <div class="sh"><div><h2>Bellezza Pharma brands</h2><p>Pick a brand to see all its products and prices.</p></div><a class="all" href="products.html">All products →</a></div>
 <div class="brands">{brands}</div>
</div></section>

<section style="padding-top:0"><div class="wrap">
 <div class="sh"><div><h2>Shop by category</h2></div></div>
 <div class="cg">{cats}</div>
</div></section>

<section style="padding-top:8px"><div class="wrap">
 <div class="sh"><div><h2>Our products</h2><p>Consumer prices in Egyptian pounds, updated {UPDATED}.</p></div><a class="all" href="products.html">See all {len(P)} products →</a></div>
 <div class="tabs" role="group" aria-label="Choose a category">{tabs}</div>
 <div class="grid" id="home-grid">{grid}</div>
</div></section>

{recent()}
{trade()}

<section id="export"><div class="wrap exp">
 <div>
  <div class="sh" style="margin-bottom:18px"><div><h2>Export and distribution</h2><p>We are looking for distributors, importers and agents in the Gulf, Iraq, Jordan, Libya, Sudan and Africa.</p></div></div>
  <ul>
   <li>33 products in food supplements, baby care and cosmetics</li>
   <li>Bilingual catalogue in English and Arabic</li>
   <li>Marketing material for every product</li>
   <li>Samples, registration documents and quotations on request</li>
  </ul>
  <div class="b"><a class="btn wh" href="{CATALOGUE}" target="_blank" rel="noopener">Download the catalogue (PDF)</a><a class="btn ghost" href="mailto:info@bellezzapharma.com?subject=Export%20enquiry">Send an enquiry</a></div>
 </div>
 <div class="ph" role="img" aria-label="Woman applying face cream"></div>
</div></section>

<section id="offices"><div class="wrap">
 <div class="sh"><div><h2>Our offices</h2><p>Three offices so our teams can reach pharmacies across the country.</p></div></div>
 <div class="offs">
  <div class="off"><h3>Giza</h3><div class="rg">Head office</div><address>Al Salam Tower, 2nd Floor, Al Taawon Area, King Faisal Main Street, Giza</address><a class="map" href="https://www.google.com/maps/search/?api=1&amp;query=Al+Salam+Tower%2C+King+Faisal+Main+Street%2C+Al+Taawon%2C+Giza%2C+Egypt" target="_blank" rel="noopener">Open in Google Maps</a></div>
  <div class="off"><h3>Tanta</h3><div class="rg">Delta branch</div><address>Al Taqwa Tower, 2nd Floor, Al Wafaa Street, Stadium Area, Tanta, Gharbia</address><a class="map" href="https://www.google.com/maps/search/?api=1&amp;query=Al+Taqwa+Tower%2C+Al+Wafaa+Street%2C+Stadium+Area%2C+Tanta%2C+Gharbia%2C+Egypt" target="_blank" rel="noopener">Open in Google Maps</a></div>
  <div class="off"><h3>Sohag</h3><div class="rg">Upper Egypt branch</div><address>Al Tahrir Tower, 3rd Floor, Al Tahrir Street, Al Malek City Area, Sohag</address><a class="map" href="https://www.google.com/maps/search/?api=1&amp;query=Al+Tahrir+Tower%2C+Al+Tahrir+Street%2C+Sohag%2C+Egypt" target="_blank" rel="noopener">Open in Google Maps</a></div>
 </div>
</div></section>

<section id="contact"><div class="wrap">
 <div class="sh"><div><h2>Talk to us</h2><p>For orders, distribution and export enquiries.</p></div></div>
 <div class="ct">
  <div class="ci"><div class="k">Mobile and WhatsApp</div><a class="v" href="tel:+201095033737">{PHONE}</a></div>
  <div class="ci"><div class="k">Landline</div><a class="v" href="tel:+20403759602">040 375 9602</a></div>
  <div class="ci"><div class="k">Email</div><a class="v" href="mailto:info@bellezzapharma.com" style="font-size:18px">info@bellezzapharma.com</a></div>
 </div>
 <div class="socials">{soc}</div>
</div></section>

{PAYMENT}
</main>
'''
    out += footer(a, l, "index.html")
    out += f"<script>\n{COPY_JS}\n{B.TABS_JS}\n</script>\n</body>\n</html>\n"
    write("en/index.html", out)


def build_products():
    a, l = "../", ""
    chips = '<button data-chip="" aria-pressed="true">All</button>' + "".join(f'<button data-chip="{c["id"]}" aria-pressed="false">{e(c["en"])}</button>' for c in D["categories"])
    copts = '<option value="">All categories</option>' + "".join(f'<option value="{c["id"]}">{e(c["en"])}</option>' for c in D["categories"])
    bopts = '<option value="">All brands</option>' + "".join(f'<option value="{x["id"]}">{e(x["en"])}</option>' for x in D["brands"])
    grid = "".join(card(p, a, l) for p in P)
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": "Bellezza Pharma products",
          "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{SITE}en/p/{p['slug']}.html", "name": p["name_en"]} for i, p in enumerate(P)]}
    extra = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>\n"
    out = head("All products and prices | Bellezza Pharma",
               f"All Bellezza Pharma products: food supplements, baby care, and hair, face and body care, at consumer prices in Egyptian pounds, updated {UPDATED}.",
               "en/products.html", "products.html", a, l, extra)
    out += header(a, l, "products.html", "all")
    js = B.PRODUCTS_JS.replace("count.textContent=n+' منتج';", "count.textContent=n+(n===1?' product':' products');")
    assert js != B.PRODUCTS_JS
    out += f'''<main><div class="wrap">
<div class="pg-head"><div class="crumbs"><a href="index.html">Home</a> / Products</div><h1 id="ttl">All products and prices</h1><p>Consumer prices in Egyptian pounds, updated {UPDATED}. <a href="{CATALOGUE}" target="_blank" rel="noopener">Download the catalogue (PDF)</a></p></div>
<div class="tools">
 <label class="sr" for="q">Search</label><input id="q" type="search" placeholder="Search products, e.g. Pedro or sunscreen" autocomplete="off">
 <label class="sr" for="cat">Category</label><select id="cat">{copts}</select>
 <label class="sr" for="brand">Brand</label><select id="brand">{bopts}</select>
 <label class="sr" for="sort">Sort</label><select id="sort"><option value="">Default order</option><option value="low">Price: low to high</option><option value="high">Price: high to low</option></select>
</div>
<div class="tabs" role="group" aria-label="Categories">{chips}</div>
<p class="count" id="count" aria-live="polite">{count_en(len(P))}</p>
<div class="grid" id="grid">{grid}</div>
<p class="empty" id="empty">No product matches that name. Try a brand name such as Sevapure.</p>
</div>
<div style="margin-top:48px"></div>
{trade()}
</main>
<script type="application/json" id="cats">{json.dumps({c["id"]: c["en"] for c in D["categories"]}, ensure_ascii=False)}</script>
<script type="application/json" id="brands">{json.dumps({x["id"]: x["en"] + " products" for x in D["brands"]}, ensure_ascii=False)}</script>
'''
    out += footer(a, l, "products.html")
    out += f"<script>\n{js}\n</script>\n</body>\n</html>\n"
    write("en/products.html", out)


def build_product(p):
    a, l = "../../", "../"
    br, c = BRANDS[p["brand"]], CATS[p["cat"]]
    multi = len(p["variants"]) > 1
    price = f'<small>EGP</small> {p["variants"][0]["price"]}'
    sizes = ""
    if multi:
        sizes = '<fieldset class="pick"><legend>Size</legend>' + "".join(
            f'<label><input type="radio" name="v" value="{i}"{" checked" if i == 0 else ""}><span>{e(v["size_en"])} · EGP {v["price"]}</span></label>' for i, v in enumerate(p["variants"])) + "</fieldset>"
    choose = ""
    if p["options"]:
        choose = f'<fieldset class="pick"><legend>Choose {opt_word(p)[:-1]}</legend>' + "".join(
            f'<label><input type="radio" name="o" value="{i}"{" checked" if i == 0 else ""}><span>{e(en)} <small lang="ar" dir="rtl">{e(ar)}</small></span></label>' for i, (ar, en) in enumerate(p["options"])) + "</fieldset>"
    related = [x for x in P if x["cat"] == p["cat"] and x["slug"] != p["slug"]][:4]
    if len(related) < 4:
        related += [x for x in P if x["brand"] == p["brand"] and x not in related and x["slug"] != p["slug"]][: 4 - len(related)]
    rel = "".join(card(x, a, l) for x in related)
    offers = [{"@type": "Offer", "price": str(v["price"]), "priceCurrency": "EGP", "name": v["size_en"]} for v in p["variants"]]
    ld = {"@context": "https://schema.org", "@type": "Product", "name": p["name_en"], "alternateName": p["name_ar"],
          "image": SITE + p["img"], "description": p["desc_en"], "category": c["en"],
          "brand": {"@type": "Brand", "name": br["en"]}, "manufacturer": {"@type": "Organization", "@id": SITE + "#organization", "name": "Bellezza Pharma", "url": SITE},
          "offers": offers[0] if len(offers) == 1 else offers}
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Bellezza Pharma", "item": SITE + "en/"},
        {"@type": "ListItem", "position": 2, "name": c["en"], "item": SITE + "en/products.html#" + c["id"]},
        {"@type": "ListItem", "position": 3, "name": p["name_en"]}]}
    extra = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>\n" + '<script type="application/ld+json">' + json.dumps(bc, ensure_ascii=False) + "</script>\n"
    out = head(f"{p['name_en']} | Bellezza Pharma", f"{p['name_en']}: {p['desc_en']} Consumer price from EGP {B.min_price(p)}.",
               f"en/p/{p['slug']}.html", f"p/{p['slug']}.html", a, l, extra, og_img=p["img"])
    out += header(a, l, f"p/{p['slug']}.html", p["cat"])
    out += f'''<main><div class="wrap">
<div class="pg-head" style="padding-bottom:0"><div class="crumbs"><a href="../index.html">Home</a> / <a href="../products.html#{c['id']}">{e(c['en'])}</a> / {e(p['name_en'])}</div></div>
<div class="pd">
 <div class="gal"><img src="{a}{p['img']}" alt="{e(p['name_en'])}" width="720" height="720"></div>
 <div>
  <a class="br" href="../products.html#brand-{br['id']}">{e(br['en'])}</a>
  <h1>{e(p['name_en'])}</h1>
  <p class="en" lang="ar" dir="rtl">{e(p['name_ar'])}</p>
  <div class="price" id="pprice">{price}</div>
  <p class="note">Consumer price in Egyptian pounds, updated {UPDATED}{'' if multi else ' · ' + e(p['variants'][0]['size_en'])}</p>
  <form class="buyf" data-slug="{p['slug']}">
   {sizes}{choose}
   <div class="buyrow">
    <div class="qty"><button type="button" data-q="-1" aria-label="Decrease quantity">−</button><label class="sr" for="qty">Quantity</label><input id="qty" type="number" min="1" max="99" value="1" inputmode="numeric"><button type="button" data-q="1" aria-label="Increase quantity">+</button></div>
    <button type="submit" class="btn">{ICON['cart']}Add to basket</button>
    <a class="btn line wa-now" href="{e(B.wa_link(order_text(p)))}" target="_blank" rel="noopener">{ICON['wa']}Order on WhatsApp</a>
   </div>
  </form>
  <div class="desc"><h2>About this product</h2><p>{e(p['desc_en'])}</p></div>
  <ul class="perks"><li>For pharmacies and beauty shops: call <a href="tel:+201095033737">{PHONE}</a> for trade terms and delivery.</li><li>No payment on the website. Your basket is sent to us on WhatsApp and we confirm the order with you.</li><li>Pay by Vodafone Cash, CIB bank transfer or InstaPay. <a href="../index.html#payment">See payment details</a></li></ul>
 </div>
</div>
<div class="sh"><div><h2>You may also like</h2></div><a class="all" href="../products.html#{c['id']}">All {e(c['en'])} →</a></div>
<div class="grid" style="margin-bottom:24px">{rel}</div>
</div>
{recent()}
</main>
'''
    out += footer(a, l, f"p/{p['slug']}.html")
    out += "</body>\n</html>\n"
    write(f"en/p/{p['slug']}.html", out)


def build_all():
    build_index()
    build_products()
    for p in P:
        build_product(p)
