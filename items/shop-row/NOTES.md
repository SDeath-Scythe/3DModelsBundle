# Row of four shops

A row of four small shops for the other side of the street: a cafe, a pharmacy, a bakery and a market, with striped awnings and flats above. The shop windows are clear, with counters, shelves and goods behind them.

- **Size:** 14.56 m wide, 10.35 m deep, 9.82 m high.
- **Origin:** on the ground in the middle of the item. The shops face the front.
- **Files:** `shop-row.glb`, `shop-row.html` (viewer), `shop-row.blend`, `scripts/build.py`, `renders/`.

**Parts:** `glass_blue`, `glass_shop`, `goods_blue`, `goods_brown`, `goods_cream`, `goods_green`, `goods_red`, `goods_yellow`, `metal_dark`, `metal_silver`, `render_sand`, `render_white`, `shop_floor`, `shop_wall`, `shop_wood`, `sign_bakery`, `sign_cafe`, `sign_market`, `sign_pharmacy`, `tank_*` (2), `wall_back_*`, `wall_front_*` (2), `wall_left_*`, `wall_right_*`, `word_bakery`, `word_cafe`, `word_market`, `word_pharmacy`.

**To recolor:** walls is `render_cream`. lower wall is `render_sand`. All materials: `glass_blue`, `glass_shop`, `goods_blue`, `goods_brown`, `goods_cream`, `goods_green`, `goods_red`, `goods_yellow`, `metal_dark`, `metal_silver`, `render_sand`, `render_white`, `shop_floor`, `shop_wall`, `shop_wood`, `sign_bakery`, `sign_cafe`, `sign_market`, `sign_pharmacy`, `render_cream`, `sign_white`.

**Guessed:** all of it. The shop names are plain words and no real business.

**Checks:** `check_item.py` passes (30 parts, 13,778 triangles, 1.13 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The windows were blue mirrors. They are clear now, with goods inside, and the signs no longer cut into the pillars.
