"""Room color sets. A look gives some fabrics another color; everything else in a room stays as it is.
Use: R.look = LOOKS["blue"] before the furniture is placed, and R.look = None after it. A key is a material, or item/material for one item only."""


def look(name, velvet, chair_piping, drape, rug, rug_edge, sofa, wool, wool2, slippers):
    return name, {"fabric_velvet": velvet, "tub-armchair/fabric_piping": chair_piping, "fabric_drape": drape, "fabric_tie": rug_edge, "fabric_band": drape, "fabric_rug": rug, "fabric_rug_edge": rug_edge,
                  "fabric_sofa": sofa, "fabric_wool_warm": wool, "fabric_wool_sand": wool2, "slippers/fabric_velvet_dark": slippers}


LOOKS = {
    "olive": None,                                               # the colors of the items themselves
    "blue": look("blue", "#2c4a68", "#1f3349", "#8a98a6", "#b4c4d6", "#5f7890", "#7f8b98", "#2f5a7b", "#9db0bf", "#2b435c"),
    "terracotta": look("terracotta", "#a35538", "#6f3322", "#b59a86", "#eec5ab", "#9c6247", "#a08e80", "#b4694a", "#c9a677", "#7d3f2c"),
}
