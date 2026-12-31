"""Room color sets. A look gives some fabrics another color; everything else in a room stays as it is.
Use: R.look = LOOKS["blue"] before the furniture is placed, and R.look = None after it. A key is a material, or item/material for one item only."""


def look(name, velvet, chair_piping, drape, rug, rug_edge, sofa, wool, wool2, slippers):
    return name, {"fabric_velvet": velvet, "tub-armchair/fabric_piping": chair_piping, "fabric_drape": drape, "fabric_tie": rug_edge, "fabric_band": drape, "fabric_rug": rug, "fabric_rug_edge": rug_edge,
                  "fabric_sofa": sofa, "fabric_wool_warm": wool, "fabric_wool_sand": wool2, "slippers/fabric_velvet_dark": slippers, "dining-chair/fabric_velvet_dark": chair_piping}


LOOKS = {
    "olive": ("olive", {"dining-chair/fabric_velvet_dark": "#46511f"}),      # the colors of the items themselves; only the chair at the desk is matched to the armchairs
    "blue": look("blue", "#2c4a68", "#1f3349", "#8a98a6", "#b4c4d6", "#5f7890", "#7f8b98", "#2f5a7b", "#9db0bf", "#2b435c"),
    "terracotta": look("terracotta", "#8c4a36", "#5f2e21", "#a99788", "#e4c8b6", "#8f5f48", "#a08e80", "#a5634a", "#c2a27a", "#6f3a2a"),
}
