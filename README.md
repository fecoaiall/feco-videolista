# Feco videólista

Megnézendő YouTube-videók listája: https://fecoaiall.github.io/feco-videolista/ (nyilvános, jelszó nélkül; a Pages forrása: main ág, /docs)

- `adat/videok.json`: témák, változásnapló, videók. Csak ezt kell szerkeszteni.
- `forras/epit.py`: ellenőrzi az adatot, és a `forras/sablon.html`-ből elkészíti a `docs/index.html`-t. Hibás adatnál leáll.
- Az indítóképeket az oldal közvetlenül a YouTube képszerveréről tölti be a videó azonosítója alapján, képet nem kell feltölteni.

## Új videó felvétele

1. A `videok` listába új bejegyzés:
   - `id`: a videó 11 jegyű azonosítója, egy videó csak egyszer szerepelhet
   - `tipus`: `short` (youtube.com/shorts/…) vagy `video`
   - `tema`: egy meglévő téma azonosítója. Új téma csak akkor kell, ha legalább két videó tartozik bele, és egyik meglévőbe sem illik.
   - `kuldve`: mikor küldte magának, budapesti idő, `ÉÉÉÉ-HH-NN ÓÓ:PP`
   - `mp`: hossz másodpercben, 0 = ismeretlen; `feltoltve`: `ÉÉÉÉ-HH-NN` vagy üres; `csatorna`: név vagy üres
   - `cim`: eredeti cím a felesleges címkék nélkül; `leiras`: egy-két magyar mondat, saját szavakkal, csak a címből és a videó leírásából igazolható tartalommal
   - `hianyos`: `true`, ha a videó oldala nem volt olvasható; a következő frissítés pótolja
2. A `valtozasok` lista elejére: `ido`, `uj` (az új azonosítók), `szoveg`.
3. `python3 forras/epit.py`, majd commit és push a main ágra.

Az oldal nyilvános: e-mail-cím, levélszöveg vagy más személyes adat nem kerülhet a tárhelyre.

Feco kérései: a videó mindig a YouTube-on nyíljon meg (ne beágyazva), mert ott a saját Premium-előfizetésével nézi. Minden videónál legyen ott a link és a „Link másolása” gomb.
