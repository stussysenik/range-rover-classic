import bpy


DEFS = {
    "alu": ((0.72, 0.74, 0.77, 1), 0.9, 0.38),
    "cast_alu": ((0.52, 0.53, 0.55, 1), 0.85, 0.5),
    "steel_dark": ((0.16, 0.17, 0.18, 1), 0.85, 0.45),
    "steel_bright": ((0.62, 0.64, 0.67, 1), 1.0, 0.22),
    "zinc": ((0.58, 0.60, 0.62, 1), 0.7, 0.42),
    "rubber": ((0.028, 0.028, 0.032, 1), 0.0, 0.92),
    "paint_white": ((0.78, 0.79, 0.80, 1), 0.15, 0.34),
    "black_trim": ((0.035, 0.035, 0.038, 1), 0.05, 0.6),
    "glass": ((0.55, 0.66, 0.75, 1), 0.4, 0.12),
    "red_lens": ((0.45, 0.04, 0.04, 1), 0.1, 0.25),
    "amber_lens": ((0.72, 0.36, 0.04, 1), 0.1, 0.25),
    "lamp_optic": ((0.82, 0.84, 0.86, 1), 0.3, 0.15),
    "plate_front": ((0.90, 0.90, 0.88, 1), 0.0, 0.4),
    "plate_rear": ((0.80, 0.68, 0.06, 1), 0.0, 0.4),
    "grille_dark": ((0.08, 0.08, 0.09, 1), 0.4, 0.35),
    "brake_disc": ((0.55, 0.56, 0.58, 1), 1.0, 0.3),
    "copper_fuel": ((0.62, 0.38, 0.20, 1), 0.9, 0.35),
}


def init():
    for name, (col, met, rough) in DEFS.items():
        if name in bpy.data.materials:
            continue
        mat = bpy.data.materials.new(name)
        mat.use_nodes = True
        bsdf = mat.node_tree.nodes.get("Principled BSDF")
        if bsdf:
            bsdf.inputs["Base Color"].default_value = col
            try:
                bsdf.inputs["Metallic"].default_value = met
                bsdf.inputs["Roughness"].default_value = rough
            except Exception:
                pass
        mat.diffuse_color = col


def get(name):
    return bpy.data.materials[name]


def assign(ob, name):
    ob.data.materials.append(get(name))
