# Gera moeda.glb e moeda.usdz para o WebAR: 20 cm, base no chão, giro de 4 s em loop.
import bpy, math
SRC = "/Users/joaocarneiro/Documents/Moeda OdontoCarneiro - Master/Moeda_OdontoCarneiro_master.glb"
OUT = "/Users/joaocarneiro/Documents/Moeda WebAR/"
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=SRC)
coin = bpy.context.scene.objects["Moeda_OdontoCarneiro"]
coin.scale = (2, 2, 2)
bpy.context.view_layer.objects.active = coin
coin.select_set(True)
bpy.ops.object.transform_apply(scale=True)
coin.location = (0, 0, 0.10)          # base encostada no chão
bpy.ops.object.empty_add(location=(0, 0, 0))
pivot = bpy.context.active_object; pivot.name = "Giro"
coin.parent = pivot
sc = bpy.context.scene
sc.render.fps = 24; sc.frame_start = 1; sc.frame_end = 97
pivot.rotation_euler = (0, 0, 0); pivot.keyframe_insert("rotation_euler", frame=1)
pivot.rotation_euler = (0, 0, 2*math.pi); pivot.keyframe_insert("rotation_euler", frame=97)
for fc in pivot.animation_data.action.fcurves:
    for k in fc.keyframe_points: k.interpolation = 'LINEAR'
bpy.ops.export_scene.gltf(filepath=OUT+"moeda.glb", export_format='GLB', export_animations=True, export_frame_range=True)
sc.frame_end = 96
bpy.ops.wm.usd_export(filepath=OUT+"moeda.usdz", export_animation=True, export_materials=True)
print("OK")
