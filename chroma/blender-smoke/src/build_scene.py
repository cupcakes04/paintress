"""Smoke-test scene: Poly Haven barber chair + studio HDRI -> EEVEE still.
Run inside Blender (via bl.py `code`). Needs the chair and HDRI already imported:
  download_polyhaven_asset BarberShopChair_01 (models, 1k, blend) and photo_studio_01 (hdris, 2k).
Both CC0 (Poly Haven): chair by Fernando Quinn, HDRI by Sergej Majboroda.
"""
import bpy, math
from mathutils import Vector

AZ = 35.0   # camera azimuth around the chair, degrees (0 = -Y side); the job rendered 35 and -32
OUT = r"d:/Projects/paintress/chroma/blender-smoke/out/chair_AZ.png".replace("AZ", str(int(AZ)))

# --- clean the default scene (keep the chair)
for n in ("Cube", "Light"):
    o = bpy.data.objects.get(n)
    if o: bpy.data.objects.remove(o, do_unlink=True)
for n in ("Floor", "Target", "Key", "Rim", "Camera"):
    o = bpy.data.objects.get(n)
    if o: bpy.data.objects.remove(o, do_unlink=True)

scene = bpy.context.scene
chair = bpy.data.objects["BarberShopChair_01"]

# --- floor
bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 0, 0))
floor = bpy.context.active_object; floor.name = "Floor"
m = bpy.data.materials.new("FloorMat"); m.use_nodes = True
b = m.node_tree.nodes["Principled BSDF"]
b.inputs["Base Color"].default_value = (0.03, 0.027, 0.025, 1)
b.inputs["Roughness"].default_value = 0.45
nt2 = m.node_tree
tc = nt2.nodes.new("ShaderNodeTexCoord")
ln = nt2.nodes.new("ShaderNodeVectorMath"); ln.operation = "LENGTH"
mr = nt2.nodes.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = 0.8; mr.inputs["From Max"].default_value = 4.2
em = nt2.nodes.new("ShaderNodeEmission"); em.inputs["Color"].default_value = (0.012, 0.011, 0.012, 1); em.inputs["Strength"].default_value = 1.0
mx = nt2.nodes.new("ShaderNodeMixShader")
outn = next(n for n in nt2.nodes if n.type == "OUTPUT_MATERIAL")
nt2.links.new(tc.outputs["Object"], ln.inputs[0])
nt2.links.new(ln.outputs["Value"], mr.inputs["Value"])
nt2.links.new(mr.outputs["Result"], mx.inputs["Fac"])
nt2.links.new(b.outputs["BSDF"], mx.inputs[1])
nt2.links.new(em.outputs["Emission"], mx.inputs[2])
nt2.links.new(mx.outputs["Shader"], outn.inputs["Surface"])
floor.data.materials.append(m)

# --- world: HDRI lights the chair, camera sees a dark warm backdrop
w = scene.world
nt = w.node_tree
env = next((n for n in nt.nodes if n.type == "TEX_ENVIRONMENT"), None)
for n in list(nt.nodes):
    if n.type in ("OUTPUT_WORLD",): out = n
bg_hdri = nt.nodes.new("ShaderNodeBackground"); bg_hdri.inputs["Strength"].default_value = 0.6
bg_dark = nt.nodes.new("ShaderNodeBackground")
bg_dark.inputs["Color"].default_value = (0.012, 0.011, 0.012, 1); bg_dark.inputs["Strength"].default_value = 1.0
lp = nt.nodes.new("ShaderNodeLightPath")
mix = nt.nodes.new("ShaderNodeMixShader")
nt.links.new(env.outputs["Color"], bg_hdri.inputs["Color"])
nt.links.new(lp.outputs["Is Camera Ray"], mix.inputs["Fac"])
nt.links.new(bg_hdri.outputs["Background"], mix.inputs[1])
nt.links.new(bg_dark.outputs["Background"], mix.inputs[2])
nt.links.new(mix.outputs["Shader"], out.inputs["Surface"])

# --- lights
def area(name, loc, energy, size, color, target):
    d = bpy.data.lights.new(name, "AREA"); d.energy = energy; d.size = size; d.color = color
    o = bpy.data.objects.new(name, d); scene.collection.objects.link(o); o.location = loc
    c = o.constraints.new("TRACK_TO"); c.target = target; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
    return o

tgt = bpy.data.objects.new("Target", None); scene.collection.objects.link(tgt); tgt.location = (0, 0, 0.68)
area("Key", (-2.6, -2.2, 2.6), 380, 2.4, (1.0, 0.86, 0.68), tgt)   # warm, soft, high
area("Rim", (2.4, 2.6, 1.9), 520, 1.2, (0.62, 0.78, 1.0), tgt)     # cool edge from behind

# --- camera
cd = bpy.data.cameras.new("Camera"); cd.lens = 70
cam = bpy.data.objects.new("Camera", cd); scene.collection.objects.link(cam); scene.camera = cam
r = 7.4; a = math.radians(AZ)
cam.location = (r*math.sin(a), -r*math.cos(a), 1.25)
c = cam.constraints.new("TRACK_TO"); c.target = tgt; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"

# --- render
scene.render.engine = "BLENDER_EEVEE"
scene.render.resolution_x, scene.render.resolution_y = 1280, 720
scene.render.image_settings.file_format = "PNG"
scene.view_settings.view_transform = "AgX"
scene.render.filepath = OUT
bpy.ops.render.render(write_still=True)
print("wrote", OUT)
