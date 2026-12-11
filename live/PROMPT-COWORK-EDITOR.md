# Prompt für Cowork (Wix-Editor)

---

Du arbeitest im Wix-Editor von **novara-media.ch** (Site-ID
`b8f68dd4-94af-4b1e-b474-b6d26ea296e0`). Ich bin Luka Jovkic, der Inhaber.
Der Editor ist offen. Arbeite die Aufgaben der Reihe nach ab und zeige mir
nach jeder Aufgabe kurz, was du gemacht hast.

## ABSOLUTES VERBOT

Unter **Einstellungen → Benutzerdefinierter Code** liegen elf Einträge mit
Namen **"Redesign 0 – Loader"** bis **"Redesign 11 – Rechner-Übernahme"**.

**Diese Einträge NICHT öffnen, NICHT bearbeiten, NICHT löschen, NICHT
deaktivieren, NICHT umbenennen.** Das ist die komplette sichtbare Website.
Eine einzige Änderung dort zerstört die Seite. Die einzige erlaubte
Berührung ist Aufgabe 4, und dort nur das Feld "Seiten", sonst nichts.

Ebenso: **keine Seite löschen**, ausser es steht ausdrücklich hier.
**Keine Designs, Farben, Schriften oder Abschnitte im Editor ändern.**

---

## Aufgabe 1 — Seiten-Adressen korrigieren

Menü **Seiten** öffnen. Dort stehen diese Seiten:

| Seite im Menü | Adresse jetzt | Adresse soll sein |
|---|---|---|
| Impressum | `/blank` | `/impressum` |
| drehservice | `/blank-2` | **Seite löschen** |

**Impressum:** Auf die Seite, dann Zahnrad → **SEO** oder **Seiten-URL** →
Feld "URL-Endung" von `blank` auf `impressum` ändern → speichern.
Wix fragt, ob eine Weiterleitung angelegt werden soll: **Ja**.

**drehservice:** Diese Seite ist komplett leer und wird nicht gebraucht. Das
Angebot steht auf `/agenturen`, und `/drehservice` leitet bereits dorthin
weiter. Die leere Seite `/blank-2` steht aber in Google. Also: Seite
**löschen**. Wenn Wix nach einer Weiterleitung fragt, Ziel `/agenturen`.

Falls Löschen nicht geht: dann stattdessen die URL-Endung von `blank-2` auf
`drehservice-alt` ändern **und** die Seite unter SEO auf "vor Suchmaschinen
verbergen" stellen. Sag mir, wenn du diesen Weg nehmen musstest.

---

## Aufgabe 2 — Alten versteckten Inhalt löschen

Auf der **Startseite** liegen noch alte Abschnitte aus der früheren
Social-Media-Website. Man sieht sie im Browser nicht, weil der neue Code
darüber liegt. Google liest sie aber trotzdem, und sie machen aus einer
Überschrift drei. Das muss weg.

Geh auf die Startseite und lösche die Abschnitte, die diese Texte enthalten:

- **"Wer sind wir?"** mit dem Text über "viel Erfahrung im Bereich Social
  Media"
- **"Unsere Services"**
- **"Unser Prozess: Professioneller Social-Media-Content"** samt den
  Schritten **"01 Strategie"**, 02, 03 und so weiter
- **"Herzlichen Dank an die Sportanlage Balgach"**
- Die alte Überschrift **"der Schritt..."** und ein einzelnes **"&"**

Wichtig: Es geht um **ganze Abschnitte**, nicht nur um Textfelder. Markiere
den Abschnitt und lösche ihn ganz.

Prüf danach auf jeder Seite (Startseite, Videos, Agenturen, Kontakt,
eventvideo), ob dort noch Wix-Abschnitte mit altem Text liegen, und lösche
sie ebenfalls. Auf den Seiten **eventvideo** und den anderen darf am Ende
gar kein eigener Wix-Inhalt mehr stehen — der gesamte sichtbare Inhalt kommt
aus dem Code.

**Was NICHT gelöscht werden darf:** nichts, was "Novara", "Eventvideo",
"Drehservice", "Unternehmensfilm" oder einen Preis enthält, falls so etwas
im Editor auftaucht — das wäre neuer Inhalt. Im Zweifel frag mich.

---

## Aufgabe 3 — /kontakt für Google freigeben

Seite **Kontakt** → Zahnrad → **SEO**. Dort ist "Diese Seite vor
Suchmaschinen verbergen" eingeschaltet. **Ausschalten**, damit die Seite in
die Sitemap kommt.

---

## Aufgabe 4 — Code auf die richtigen Seiten begrenzen

Das ist die einzige erlaubte Berührung des benutzerdefinierten Codes, und
**nur im Feld "Seiten", an keiner anderen Stelle**.

Gehe zu **Einstellungen → Benutzerdefinierter Code**. Bei jedem der elf
Einträge "Redesign 0" bis "Redesign 11" gibt es die Auswahl
**"Alle Seiten"** oder **"Bestimmte Seiten wählen"**.

Stell bei **allen elf Einträgen** gleich ein: **Bestimmte Seiten wählen**,
und zwar genau diese fünf Seiten ankreuzen:

- Home
- Videos
- Agenturen
- Kontakt
- eventvideo

Keine anderen. Das Feld "Code-Platzierung" (Head / Body-Start / Body-Ende)
**nicht anfassen** — das muss so bleiben, wie es ist.

Wenn ein Eintrag bereits auf "Alle Seiten" steht und sich nicht umstellen
lässt, lass ihn so und sag es mir. Lieber unverändert als kaputt.

---

## Aufgabe 5 — Veröffentlichen und prüfen

Oben rechts **Veröffentlichen**. Danach diese fünf Adressen im Browser
öffnen und mir für jede sagen, ob die Seite normal aussieht:

- novara-media.ch
- novara-media.ch/videos
- novara-media.ch/agenturen
- novara-media.ch/kontakt
- novara-media.ch/eventvideo

**/eventvideo muss anders aussehen als die Startseite**: eigene grosse
Überschrift "Eventvideos in der Ostschweiz und Liechtenstein.", darunter 4K
/ 24h / Anfahrt 0.–, zwei Videos, Preis 250.

Wenn eine Seite weiss bleibt oder kaputt aussieht: **sofort aufhören**, mir
sagen welche, und im Editor über **Versionsverlauf** die Version von vor
deinen Änderungen wiederherstellen.
