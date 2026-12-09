# Motor de render (`engine/engine.py`): referencia del spec

One JSON spec produces one 1080×1920 reel in HyperFrames. Run every command **from `engine/`**:
```
py -3.14 engine.py build  specs/<id>.json        # prepara clips y música, imprime cortes y WARNINGS
py -3.14 engine.py snap   specs/<id>.json [t1,t2,...]   # + cuadros en build/<id>/snap/contact-sheet.jpg
py -3.14 engine.py render specs/<id>.json        # MP4 en renders/pro/<store>/<id>.mp4
```
Fix every WARNING before rendering. The engine warns about internal cuts in a shot, slow-motion under 0.6×, text that will not fit, text that is too small, a piece over 32 s and a missing `direction`.

```json
{
  "id": "cbba-colec-catalogo", "store": "cbba", "direction": "catalogo-editorial",
  "music": {"id": "orhan_age_of_emotions", "entry": 159.705, "hit_at": 0.4},
  "base_dim": 0.08,
  "shots": [
    {"src": "raw/tt_anatolia_concept_cbba/7665425035749772562.mp4", "in": 9.6, "out": 11.4, "dur": 1.5, "trans": "cut"}
  ],
  "texts": [ {"type": "label", "at": 0.0, "until": 1.5, "index": "[01]", "text": "COMEDOR · 200×300"} ],
  "endcard": {"title": "NUEVA COLECCIÓN", "line": "Alfombras turcas de diseño", "dur": 3.5, "footnote": false}
}
```
- `src` is relative to the project root (`raw/<account>/<id>.mp4`). `in`/`out` are source seconds. `dur` is time on screen. `"still": true` marks a photo.
- `crop`: `top` (Instagram repost header), `bottom`, `wm`. `trans`: `cut`, `fade` or `wipe` (a panel in the store colour).
- `music.entry` = the song time that lands on video time `hit_at`. Cuts and text starts snap to the beats. Tracks are in `engine/music/catalog.json`.
- `base_dim`: video dimming with no text on screen (default 0.2). Use 0.05–0.1 for editorial pieces with little text.
- `long: true` allows pieces over 32 s.

## Bloques de texto (`texts[]`)
Each block takes `type`, `at` and `until` (or `"end"`), plus optional `dim`. Wrap a word in `*asterisks*` to make it gold. Long lines shrink on their own to fit.

| type | for | key fields |
|---|---|---|
| `hero` | centred headline (oferta-bold) | `kicker`, `lines` `[["TEXT","white|gold",px]]`, `pill`, `sub`, `y` |
| `big` | giant number | `label`, `value` ("60%" counts up), `sub`, `note` |
| `caption` | centred sentence | `text`, `y` (1150), `size` (≥ 48) |
| `swiss` | swiss minimal, left aligned | `label`, `lines` (lowercase, full stop), `size` (124), `y` (300) |
| `label` | editorial corner label | `text`, `index` ("[03]"), `sub`, `pos` tl/tr/bl/br, `size` (≥ 28) |
| `chapter` | colour card with one word (covers the video) | `word`, `kicker`, `color` (store colour by default), `size` |
| `kinetic` | one word per beat | `words`, `every` (s per word), `size`, `hold_last` |
| `step` | numbered tip | `num`, `title` (`<br>` allowed), `text`, `y` |
| `list` | stacked words | `kicker`, `items`, `every`, `size` |
| `tag` | product card, bottom left | `label`, `title`, `pill` |
| `badge` | small fixed pill at the top | `text` |
| `marquee` | two sliding bands | `text` |
| `dates` | two-line dates | `label`, `first`, `mid`, `second` |
| `cta` | TE ESPERAMOS EN + city + address (no phone) | (automatic) |
| `logo` | logo | `y`, `width` |
| `sparkle` | gold twinkles (Christmas only) | `count` |

`endcard`: `style`:
- `classic`: store colour and a big logo.
- `split`: the last shot keeps playing on top, with a colour panel below.
- `type`: paper background, the city huge in the store colour.
- `over`: logo and title over the darkened last shot.

Other fields: `title`, gold `line` and `wa: true` (shows WhatsApp). `footnote: true` adds «Válido en modelos seleccionados.» (promotions only). Do not repeat the style of the store's last piece.
`music_required: true` (top level) only when the brief names the song.
