# Live-Änderungen novara-media.ch

Die Seite wird nicht aus diesem Repo ausgeliefert. Sie steckt base64-kodiert in
sieben Wix-Custom-Embeds (`Daten 1` bis `Daten 7`), zusammengesetzt vom
`Assembler`-Embed. Dieses Verzeichnis hält fest, was live gesetzt wurde.

## Aufbau

| Baustein | Wo |
|---|---|
| Nutzlast, 7 Teile | Embeds `53e1fa5f…`, `4682152e…`, `5a18c496…`, `f857d188…`, `158bb58a…`, `dbaa9cc8…`, `80914109…` |
| Zusammensetzen, Seitenskript | Embed `e5fbf6a0-34cd-41a3-ac9e-faa92c40b43f` |
| Leiste, WhatsApp | Embed `a4b9ab49-5800-4d2e-8a89-0d5390d15b43` |

Kennung am Anfang und Ende der Nutzlast: `<!--NV:d9f2a3b1-->`. Stimmt sie nicht,
zeigt der Assembler die ursprüngliche Wix-Seite.

Jeder Teil muss eine durch 3 teilbare Bytelänge haben, sonst lässt sich base64
nicht teilweise aneinanderhängen. Pro Embed höchstens 15000 Zeichen.

## Was neu ist

Neues Design: Navigation, Hero, Laufzeile, zwei Kacheln, Leistungen, Projekte,
Preise, Richtpreis-Rechner, Agenturen, Team, Zahlen.

Unverändert aus der alten Seite übernommen: Prozess, Referenzen, Partner, FAQ,
Kontaktformular, Fusszeile, Impressum, AGB, Datenschutz.

Der Assembler greift jetzt auf `/`, `/videos`, `/agenturen` und `/kontakt` und
springt dort zum passenden Abschnitt.

Zwischen den zwei Kacheln und den Leistungen steht der Unternehmensfilm,
86 Sekunden, Abschnitt `#film`.

## Dateien nach Wix bekommen

Der Rechner hier kann nicht direkt in die Wix-Mediathek hochladen, und die
Dateien lassen sich auch nicht durch das Werkzeug schleusen: sie kaemen als
Text an und sprengen den Arbeitsspeicher. Was geht: Datei in dieses oeffentliche
Repo legen, pushen, und Wix die Datei selbst holen lassen:

    POST https://www.wixapis.com/site-media/v1/files/import
    { url, displayName, mediaType, mimeType }

Die Adresse mit dem Commit-Hash bilden, nicht mit dem Zweignamen, weil dieser
Schraegstriche enthaelt:
`https://raw.githubusercontent.com/<owner>/<repo>/<sha>/assets/<datei>`

Wix bereitet Videos danach selbst auf, 1080p bis 360p stehen kurz darauf
bereit.

## Spaeter geaendert

- Partner-Abschnitt (Key Enterprises) entfernt.
- Fusszeilen-Links zeigten auf `#leistungen`, `#beispiel` und `#preise`; die
  ersten beiden gibt es nicht mehr, der dritte hatte keine Sprungmarke. Liste
  neu: Videos, Film, Projekte, Prozess, Preise, Agenturen, Referenzen, Team.
  Dem Preis-Abschnitt `id="preise"` gegeben.
- Zahlen-Leiste auf drei Werte: 80+ Videos, 2'000+ Clips, 24h
  Rohmaterial-Lieferung. Zaehler formatiert jetzt mit `toLocaleString('de-CH')`,
  damit 2000 als 2'000 erscheint.

## Umstellung auf echtes HTML

Bis hierher lag die ganze Seite base64-verpackt in sieben Skript-Bloecken und
wurde erst von JavaScript ausgepackt. Im Quelltext stand davon nichts: ohne
JavaScript sah Google 1532 Zeichen, und zwar den alten Wix-Text.

Gepruefter Befund: Wix schreibt den Inhalt eines Code-Blocks mit
`position: BODY_END` woertlich in den Quelltext. Ein Testschnipsel tauchte dort
unveraendert auf und wurde danach wieder entfernt.

Seither liegt die Seite als echtes HTML in den Bloecken:

| Block | Inhalt |
|---|---|
| 1 bis 3 | `<style data-nv-css="n">` mit je einem Drittel des Stylesheets |
| 4 bis 6 | `<div class="nv-blk" data-nv-i="n">` mit je einem Drittel des Rumpfes |
| 7 | frei |

Jeder Block ist fuer sich gueltiges HTML, kein Element laeuft ueber eine
Blockgrenze. Die Reihenfolge steht in `data-nv-i` und `data-nv-css`, der
Assembler sortiert danach, bevor er die Bloecke in `#nv-host` zusammenzieht und
die Stile in den Kopf haengt. Damit ist die Seite nicht davon abhaengig, in
welcher Reihenfolge Wix die Bloecke ausgibt.

`.nv-blk{display:none}` steht am Anfang des Stylesheets, damit auf Seiten ohne
Uebernahme nicht roher Inhalt unter der Wix-Seite auftaucht. Beim Einsammeln
wandert der Inhalt aus den Bloecken heraus und wird sichtbar. Der Preis: ein
Crawler ohne JavaScript sieht den Text als versteckt. Sauber waere die
Seitenauswahl je Code-Block, die es nur in der Wix-Oberflaeche gibt, nicht
ueber die Schnittstelle.

Ergebnis: sichtbarer Text im Quelltext von 1532 auf 16624 Zeichen.

## Seiten-URLs lassen sich nicht ueber die Schnittstelle aendern

Geprueft: die Wix-API kann Code-Bloecke anlegen, aendern und loeschen, sie kann
statische Seiten auflisten (`POST /ricos/v1/site-context/static-pages/list`) --
aber es gibt keinen Endpunkt, der die URL einer statischen Seite setzt. Das
geht nur im Editor.

Seitenliste mit IDs:

| Titel | ID | Pfad |
|---|---|---|
| Home | c1dmp | /home |
| Videos | msr73 | /videos |
| Agenturen | l8h6a | /agenturen |
| Kontakt | mpbwt | /kontakt |
| Impressum | mw0rd | /blank |
| eventvideo | yjqmk | /blank-1 |
| drehservice | ahgzo | /blank-2 |

Behelf: Weiterleitungen ueber
`POST /seo-redirects-service/v1/create-redirect`.

    /eventvideo  -> /blank-1
    /drehservice -> /agenturen

`/drehservice` zeigt bewusst auf die bestehende Agenturen-Seite statt auf eine
zweite, leere Seite mit demselben Angebot: zwei Adressen fuer dieselbe Sache
teilen die Suchmaschinen-Wirkung auf.

Die Weiterleitung loest die Adresse, nicht die Indexierung: in der Adresszeile
und bei Google steht weiterhin /blank-1. Sauber wird es erst, wenn die
URL-Endung im Editor geaendert wird.

## Fallen, die uns eingeholt haben

**Filter am alten Stylesheet.** Die Auswahl der weiterhin nötigen Regeln lief
über ein Textmuster auf den Auswahlregeln. Steht ein Kommentar unmittelbar vor
einer Regel, gehört er zur gelesenen Auswahlregel. `footer{…}` fiel deshalb
heraus und die Fusszeile stand weiss auf weiss. Regeln mit Punkt im Namen waren
nicht betroffen, weil dort auf Teilzeichenketten geprüft wird. Beim nächsten Mal
Kommentare vor dem Filtern entfernen.

**html-Hintergrund.** Der Versteck-Stil des Assemblers setzt `html` auf
`#1A1A1A`. Ein weisser `body` reicht nicht, weil der Körper nicht die ganze
Höhe einnimmt. `html{background:#FFF}` am Ende des Stylesheets löst es.

**Die alte Seite blitzte beim Oeffnen auf.** Der Assembler hat den
Versteck-Stil erst eingesetzt, wenn er die Seite zusammengebaut hatte. Ein
Sofort-Ausblenden gleich beim Ausfuehren des Skripts reichte nicht: Wix
entfernt den eingefuegten Stil beim Aufbau der eigenen Seite wieder, gemessen
nach rund 2,3 Sekunden, und genau dann war die alte Seite etwa 400 ms
sichtbar. Der Ausblender setzt sich jetzt alle 60 ms selbst neu, bis der Inhalt
steht; kommt nach 9 Sekunden nichts, gibt er die Wix-Seite frei, damit niemand
vor einer leeren Seite sitzt.

**Laufzeile stockte.** Ein Scroll-Handler schrieb bei jedem Ereignis
`animationDuration` neu, was die Animation jedes Mal neu ansetzt. Entfernt.

**PATCH braucht `revision`**, sonst 400. **SEO-PATCH braucht `fieldMask`**,
sonst 400. Ein eigener Veröffentlichen-Aufruf ist nicht nötig: Custom Code geht
sofort live.

## Noch offen

- Ridamm und Hirschen fehlen bei den Projekten, es gibt weder Video noch Logo
  in der Wix-Mediathek.
- `/kontakt` steht auf "vor Suchmaschinen verbergen" und fehlt in der Sitemap.
- `/videos` und `/agenturen` haben noch keine eigenen Suchmaschinen-Angaben.
- Die AGB nennen unter Punkt 5 weiterhin Content-Partnerschaft ab CHF 590 und
  Immobilien-Objektvideo ab CHF 550. Das ist ein Vertragstext, nicht Werbung,
  darum unangetastet. Luka entscheidet.
