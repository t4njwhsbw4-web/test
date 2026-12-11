# -*- coding: utf-8 -*-
L = {
 "fatboys": "https://static.wixstatic.com/media/db768b_2e870c25304e435ca14d9cb2a776afd8~mv2.png",
 "hookipa": "https://static.wixstatic.com/media/db768b_9968c034606e4d79922e3531e5f7566d~mv2.png",
 "aroma":   "https://static.wixstatic.com/media/db768b_5c987d82faf544b096cf01afd021adcd~mv2.png",
}
FB_VID = "db768b_e76809db9d254f3194a35b78b84209f6"
FB_POS = "https://static.wixstatic.com/media/db768b_16a818c1bd7c4c56bd32869d1fc98bd1~mv2.jpg"
HK_VID = "db768b_77acb56cc09b47bbb492146f55a26514"
HK_POS = "https://static.wixstatic.com/media/db768b_fde6ee2b9e394a38a39e6af51db76c81~mv2.jpg"

def bild(cls, url, alt):
    return '<span class="k-item %s"><img src="%s" alt="%s" loading="lazy"></span>' % (cls, url, alt)
def wort(name, ort):
    return '<span class="k-item k-word"><b>%s</b><small>%s</small></span>' % (name, ort)

KUNDEN = '''<section class="kunden">
  <div class="wrap">
    <span class="kunden-label">Kunden, f&uuml;r die wir gedreht haben</span>
    <div class="kunden-row">
      ''' + bild("k-fatboys", L["fatboys"], "Fatboys, St. Gallen") + '''
      ''' + bild("k-hookipa", L["hookipa"], "Hookipa, Staad") + '''
      ''' + wort("RIDAMM CITY", "Vaduz") + '''
      ''' + wort("GASTHAUS HIRSCHEN", "Mauren") + '''
      ''' + bild("k-aroma", L["aroma"], "Aroma Arte") + '''
      ''' + wort("REBSTOCK", "Wil") + '''
      ''' + wort("GEMEINDE BALGACH", "Rheintal") + '''
    </div>
  </div>
</section>

'''

MINI = '''<section class="sec" style="padding-top:0;padding-bottom:0">
  <div class="wrap">
    <a class="mini rv" href="#eventvideo">
      <span class="mini-t">
        <span class="mini-k">Eigene Seite</span>
        <b>Eventvideos in der Ostschweiz und Liechtenstein</b>
      </span>
      <span class="mini-ar">&rarr;</span>
    </a>
  </div>
</section>

'''

def karte(vid, pos, titel, meta):
    return (
'      <div class="pj rv">\n'
'        <div class="vid-card">\n'
'          <video playsinline preload="none" poster="POS">\n'
'            <source src="https://video.wixstatic.com/video/VID/720p/mp4/file.mp4" type="video/mp4">\n'
'            <source src="https://video.wixstatic.com/video/VID/file" type="video/mp4">\n'
'          </video>\n'
'          <button class="vid-cover" type="button" aria-label="Video abspielen"><span class="vid-play">'
'<svg width="24" height="24" viewBox="0 0 24 24"><path d="M8 5v14l11-7z"></path></svg></span>'
'<span class="vid-cap"><b>TITEL</b><span>META</span></span></button>\n'
'        </div>\n'
'      </div>'
    ).replace("POS", pos).replace("VID", vid).replace("TITEL", titel).replace("META", meta)

EVENT = '''<section class="sec" id="eventvideo">
  <div class="wrap">
    <span class="sec-k rv">Eventvideo</span>
    <h2 class="big rv">Eventvideos in der Ostschweiz und Liechtenstein.</h2>
    <p class="sec-note rv">Partys, Firmenevents und Er&ouml;ffnungen. Wir sind vor Ort, drehen mit, schneiden und liefern. Gedreht haben wir unter anderem in St.&nbsp;Gallen, im Rheintal und in Vaduz.</p>

    <div class="pg pg-event">
''' + karte(FB_VID, FB_POS, "Fatboys, St.&nbsp;Gallen", "28 Sek. &middot; mit Ton") + '''

''' + karte(HK_VID, HK_POS, "Hookipa Pub, Staad", "27 Sek. &middot; mit Ton") + '''
    </div>

    <div class="ev-preis rv">
      <div>
        <span class="ev-k">Preis</span>
        <div class="ev-amt">250<small> CHF je Video</small></div>
        <p>Ab drei Videos aus einem Dreh CHF 200 je Video. Dreh vor Ort, Schnitt, Musik und Farbkorrektur sind enthalten.</p>
      </div>
      <a class="btn btn-fill" href="#kontakt" data-nv-msg="Ich brauche ein Eventvideo. Anlass und Ort: ">Eventvideo anfragen <i>&rarr;</i></a>
    </div>
  </div>
</section>

'''

CSS = (
 '.kunden{border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:clamp(34px,4vw,54px) 0}'
 '.kunden-label{display:block;text-align:center;font-family:var(--d);font-weight:700;font-size:11.5px;letter-spacing:.2em;text-transform:uppercase;color:var(--mute);margin-bottom:clamp(24px,3vw,36px)}'
 '.kunden-row{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:clamp(22px,3.4vw,52px)}'
 '.k-item{display:flex;align-items:center;justify-content:center;opacity:.52;filter:grayscale(1);transition:opacity .3s ease,filter .3s ease,transform .35s cubic-bezier(.16,1,.3,1)}'
 '.k-item:hover{opacity:1;filter:grayscale(0);transform:translateY(-2px)}'
 '.k-item img{width:auto;display:block}'
 '.k-fatboys img{height:30px}.k-hookipa img{height:46px}.k-aroma img{height:24px}'
 '.k-word{flex-direction:column;gap:3px;text-align:center;opacity:.62;filter:none}'
 '.k-word:hover{opacity:1}'
 '.k-word b{font-family:var(--d);font-weight:800;font-size:14.5px;letter-spacing:.04em;line-height:1.1;white-space:nowrap}'
 '.k-word small{font-family:var(--d);font-weight:700;font-size:9.5px;letter-spacing:.16em;text-transform:uppercase;color:var(--mute)}'
 '@media(max-width:700px){.kunden-row{gap:20px 26px}.k-fatboys img{height:22px}.k-hookipa img{height:34px}.k-aroma img{height:18px}.k-word b{font-size:12.5px}.k-word small{font-size:8.5px}}'
 '.mini{display:flex;align-items:center;justify-content:space-between;gap:18px;border:1px solid var(--line);padding:22px 26px;transition:border-color .3s,transform .4s cubic-bezier(.16,1,.3,1)}'
 '.mini:hover{border-color:var(--ink);transform:translateY(-2px)}'
 '.mini-t{display:flex;flex-direction:column;gap:5px}'
 '.mini-k{font-family:var(--d);font-weight:700;font-size:10.5px;letter-spacing:.2em;text-transform:uppercase;color:var(--pink)}'
 '.mini b{font-family:var(--d);font-weight:700;font-size:clamp(16.5px,2.1vw,22px);letter-spacing:-.03em;line-height:1.15}'
 '.mini-ar{font-family:var(--d);font-weight:700;font-size:19px;color:var(--mute);flex:none;transition:transform .45s cubic-bezier(.16,1,.3,1),color .3s}'
 '.mini:hover .mini-ar{transform:translateX(7px);color:var(--pink)}'
 '@media(max-width:560px){.mini{padding:18px 20px;gap:14px}}'
 '.pg-event{max-width:720px}'
 '.ev-preis{display:flex;align-items:flex-end;justify-content:space-between;gap:clamp(22px,3vw,48px);flex-wrap:wrap;margin-top:clamp(34px,4vw,52px);border-top:1px solid var(--line);padding-top:clamp(26px,3vw,38px)}'
 '.ev-k{display:block;font-family:var(--d);font-weight:700;font-size:11.5px;letter-spacing:.2em;text-transform:uppercase;color:var(--mute)}'
 '.ev-amt{font-family:var(--d);font-weight:700;font-size:clamp(38px,5.4vw,64px);letter-spacing:-.05em;line-height:1;margin:12px 0 10px}'
 '.ev-amt small{font-size:.26em;letter-spacing:0;color:var(--mute);font-weight:500}'
 '.ev-preis p{color:var(--mute);font-size:15.5px;max-width:46ch}'
)

ANKER = {
  "kunden": '<section class="sec film" id="film">',
  "mini":   '<section class="sec" style="padding-top:0" id="projekte">',
  "event":  '<section class="process" id="prozess">',
}
BLOCK = {"kunden": KUNDEN, "mini": MINI, "event": EVENT}

def anwenden(body):
    for k in ("kunden", "mini", "event"):
        a = ANKER[k]
        if body.count(a) != 1:
            raise SystemExit("Anker nicht eindeutig: %s (%d)" % (k, body.count(a)))
        body = body.replace(a, BLOCK[k] + a)
    return body

if __name__ == "__main__":
    import io
    body = io.open("live-body.html", encoding="utf8").read()
    io.open("neu-body.html", "w", encoding="utf8").write(anwenden(body))
    css = io.open("live.css", encoding="utf8").read()
    io.open("neu.css", "w", encoding="utf8").write(css + CSS)
    io.open("block-kunden.html", "w", encoding="utf8").write(KUNDEN)
    io.open("block-mini.html", "w", encoding="utf8").write(MINI)
    io.open("block-event.html", "w", encoding="utf8").write(EVENT)
    io.open("block.css", "w", encoding="utf8").write(CSS)
    print("ok | css +%d | body +%d" % (len(CSS), len(KUNDEN)+len(MINI)+len(EVENT)))
