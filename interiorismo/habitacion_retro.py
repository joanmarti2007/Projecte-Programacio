"""Variante retrofuturista (space age años 70) de la habitación.

Parte del modelo de habitacion_3d.py y cambia materiales y piezas:
cromo, luz cálida ámbar, lámpara donut naranja, lámpara seta, lámpara de pie
de 3 globos, cabecero curvo bouclé, ropa de cama naranja tostado y alfombra
redonda de pelo largo.

Uso en Blender: abre este archivo en Scripting (junto a habitacion_3d.py) > Run Script.
"""
import math
import os
import sys

import bpy

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import habitacion_3d as h  # noqa: E402


def material(nombre, color, rough=0.5, metal=0.0, emision=None, fuerza=0.0, sheen=0.0):
    m = h.mat(nombre, color, rough, metal, emision, fuerza)
    if sheen:
        m.node_tree.nodes["Principled BSDF"].inputs["Sheen Weight"].default_value = sheen
    return m


def asignar(prefijos, m):
    for o in bpy.data.objects:
        if o.type == "MESH" and any(o.name.startswith(p) for p in prefijos):
            o.data.materials.clear()
            o.data.materials.append(m)


def borrar(prefijos):
    for o in list(bpy.data.objects):
        if any(o.name.startswith(p) for p in prefijos):
            bpy.data.objects.remove(o, do_unlink=True)


def construir_retro():
    sc = h.construir()
    e = h.ESCRITORIO

    cromo = material("Cromo", (0.95, 0.95, 0.96), 0.06, metal=1.0)
    cuero = material("Polipiel crema", (0.82, 0.74, 0.60), 0.35)
    naranja = material("Naranja tostado", (0.55, 0.20, 0.05), 0.85, sheen=0.4)
    crema = material("Crema", (0.85, 0.78, 0.66), 0.85, sheen=0.4)
    marron = material("Marrón chocolate", (0.20, 0.10, 0.05), 0.85, sheen=0.4)
    boucle = material("Bouclé crema", (0.86, 0.80, 0.70), 0.95, sheen=0.6)
    shag = material("Alfombra óxido", (0.26, 0.09, 0.03), 1.0, sheen=1.0)
    vidrio_naranja = material("Vidrio naranja", (1.0, 0.45, 0.10), 0.2,
                              emision=(1.0, 0.42, 0.08), fuerza=6)
    opalo = material("Ópalo cálido", (1, 0.9, 0.75), 0.3, emision=(1.0, 0.78, 0.5), fuerza=8)
    ambar = material("LED ámbar", (1, 0.6, 0.3), 0.5, emision=(1.0, 0.55, 0.2), fuerza=14)

    # ---- cromo en estructuras
    asignar(["Pata", "RAMSHULT", "SKURUP", "Espejo marco", "Columna",
             "BERGSHULT", "Balda mesa 2", "TJUSIG", "Marco 0", "Marco 1"], cromo)
    for o in bpy.data.objects:  # base redonda de la silla
        if o.type == "MESH" and o.name.startswith("Cylinder") and o.location.z < 0.1:
            o.data.materials.clear()
            o.data.materials.append(cromo)
    asignar(["Asiento", "Respaldo"], cuero)
    asignar(["Funda nórdica"], crema)
    asignar(["Manta"], naranja)
    asignar(["Cojín"], marron)

    # Paneles de techo más cálidos y suaves
    for m in bpy.data.materials:
        if m.name.startswith("Panel techo"):
            p = m.node_tree.nodes["Principled BSDF"]
            p.inputs["Emission Color"].default_value = (1.0, 0.62, 0.32, 1)
            p.inputs["Emission Strength"].default_value = 0.8
    luz = bpy.data.objects["Relleno techo"].data
    luz.color = (1.0, 0.68, 0.40)
    luz.energy = 18

    # ---- alfombra redonda de pelo largo
    borrar(["Alfombra"])
    bpy.ops.mesh.primitive_cylinder_add(radius=0.75, depth=0.03, vertices=64,
                                        location=(1.35, 1.75, 0.015))
    o = bpy.context.active_object
    o.name = "Alfombra redonda"
    o.data.materials.append(shag)
    o.modifiers.new("bisel", "BEVEL").width = 0.012

    # ---- cabecero curvo bouclé
    cab = h.caja("Cabecero bouclé", 0.10, h.CAMA["ancho"] + 0.10, 0.75, 0, -0.03, 0.28, boucle, 0.045)
    cab.modifiers["bisel"].segments = 8

    # ---- lámpara donut naranja (VARMBLIXT) en el escritorio
    bpy.ops.mesh.primitive_torus_add(major_radius=0.12, minor_radius=0.045,
                                     location=(0.16, e["y0"] + 1.28, e["alto"] + 0.17),
                                     rotation=(0, math.radians(90), 0))
    d = bpy.context.active_object
    d.name = "VARMBLIXT"
    d.data.materials.append(vidrio_naranja)
    h.luz_punto("Luz donut", 20, (1.0, 0.5, 0.15), (0.30, e["y0"] + 1.28, e["alto"] + 0.17), 0.10)

    # ---- lámpara seta (TOKABO) en lugar del flexo
    borrar(["TERTIAL", "Cone"])
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.14, location=(0.17, e["y0"] + 0.18, e["alto"] + 0.30))
    s = bpy.context.active_object
    s.name = "TOKABO pantalla"
    s.scale = (1, 1, 0.55)
    s.data.materials.append(opalo)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.03, depth=0.28,
                                        location=(0.17, e["y0"] + 0.18, e["alto"] + 0.14))
    bpy.context.active_object.data.materials.append(opalo)

    # ---- lámpara de pie cromada con 3 globos (SIMRISHAMN), en la esquina
    fx, fy = 2.25, 0.25
    bpy.ops.mesh.primitive_cylinder_add(radius=0.16, depth=0.02, location=(fx, fy, 0.01))
    bpy.context.active_object.data.materials.append(cromo)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.012, depth=1.30, location=(fx, fy, 0.65))
    bpy.context.active_object.data.materials.append(cromo)
    for i, (dx, dy, z) in enumerate([(0.0, 0.0, 1.50), (0.13, 0.05, 1.32), (-0.10, 0.10, 1.18)]):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.09, location=(fx + dx, fy + dy, z))
        bpy.context.active_object.data.materials.append(opalo)
        h.luz_punto(f"Luz globo {i}", 12, (1.0, 0.7, 0.4), (fx + dx, fy + dy, z), 0.09)

    # ---- tira LED ámbar encima del PAX (luz indirecta al techo)
    y_pax = h.LARGO - h.PAX["fondo"]
    h.caja("LED PAX", h.PAX["modulos"] * h.PAX["ancho_mod"], 0.01, 0.01,
           h.PAX["x0"], y_pax - 0.01, h.PAX["alto"] + 0.23, ambar, 0)
    h.luz_area("Luz PAX", 40, (1.0, 0.55, 0.25), 0.05,
               (h.ANCHO / 2, y_pax, h.PAX["alto"] + 0.25), rot=(math.pi, 0, 0),
               tam_y=None).data.size = 2.4

    # LED de las baldas más ámbar
    for o in bpy.data.objects:
        if o.type == "LIGHT" and o.name.startswith("Luz MITTLED"):
            o.data.color = (1.0, 0.58, 0.28)
    sc.view_settings.exposure = -0.9
    return sc


if __name__ == "__main__":
    construir_retro()
