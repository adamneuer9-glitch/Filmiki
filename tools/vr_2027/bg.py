import bpy,sys,math,random
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
def mat(n,**k):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes["Principled BSDF"]
    for a,v in k.items(): b.inputs[a.replace("_"," ")].default_value=v
    return m,b
gold,_=mat("g",Base_Color=(.95,.55,.13,1),Metallic=1,Roughness=.22)
def text(t):
    c=bpy.data.curves.new(t,"FONT"); c.body=t; c.font=bpy.data.fonts.load("/home/user/filmiki/tools/fonts/Anton-PL.ttf"); c.size=6.1; c.extrude=.45; c.bevel_depth=.07; c.bevel_resolution=3; c.align_x="CENTER"
    o=bpy.data.objects.new(t,c); sc.collection.objects.link(o); o.rotation_euler=(math.pi/2,0,0); o.location=(0,8,0.02); c.materials.append(gold); return o
ROK=sys.argv[-2]
text(ROK)
bpy.ops.mesh.primitive_plane_add(size=80); g=bpy.context.object
m,b=mat("asf",Roughness=.38); nt=m.node_tree; N=nt.nodes; L=nt.links
tc=N.new("ShaderNodeTexCoord"); no=N.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value=60; no.inputs["Detail"].default_value=8
vo=N.new("ShaderNodeTexVoronoi"); vo.feature="DISTANCE_TO_EDGE"; vo.inputs["Scale"].default_value=.55
n2=N.new("ShaderNodeTexNoise"); n2.inputs["Scale"].default_value=1.5; mx=N.new("ShaderNodeMixRGB"); mx.inputs[0].default_value=.25
L.new(tc.outputs["Object"],mx.inputs[1]); L.new(n2.outputs["Color"],mx.inputs[2]); L.new(tc.outputs["Object"],n2.inputs["Vector"]); L.new(mx.outputs[0],vo.inputs["Vector"]); L.new(tc.outputs["Object"],no.inputs["Vector"])
cr=N.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].position=.0; cr.color_ramp.elements[1].position=.012; L.new(vo.outputs["Distance"],cr.inputs[0])
c2=N.new("ShaderNodeValToRGB"); c2.color_ramp.elements[0].color=(.006,.0065,.008,1); c2.color_ramp.elements[1].color=(.03,.03,.033,1); L.new(no.outputs[0],c2.inputs[0])
mu=N.new("ShaderNodeMixRGB"); mu.blend_type="MULTIPLY"; mu.inputs[0].default_value=.9; L.new(c2.outputs[0],mu.inputs[1]); L.new(cr.outputs[0],mu.inputs[2]); L.new(mu.outputs[0],b.inputs["Base Color"])
bu=N.new("ShaderNodeBump"); bu.inputs["Strength"].default_value=.35; ad=N.new("ShaderNodeMath"); L.new(no.outputs[0],ad.inputs[0]); L.new(cr.outputs[0],ad.inputs[1]); L.new(ad.outputs[0],bu.inputs["Height"]); L.new(bu.outputs[0],b.inputs["Normal"]); g.data.materials.append(m)
def light(t,loc,e,size,col,tgt=(0,0,1.2)):
    d=bpy.data.lights.new("l",t); d.energy=e; d.color=col
    if t=="AREA": d.size=size
    o=bpy.data.objects.new("l",d); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat("-Z","Y").to_euler()
if ROK=="2026":
    light("AREA",(-6,0,8),1500,4,(1,.84,.62),(0,8,2)); light("AREA",(6,1,7),700,4,(1,.8,.55),(1,8,2)); light("AREA",(0,-5,6),140,3,(.6,.75,1),(0,1,0))
else:
    gold.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value=(1,.2,.01,1); gold.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value=.35
    for x in(-3,0,3): light("AREA",(x,5.6,.7),110,1,(1,.3,.04),(x,8,2.4)); light("AREA",(x,9.6,5),230,3,(1,.28,.03),(x,0,0))
w=bpy.data.worlds.new("w"); sc.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(.004,.005,.01,1)
cd=bpy.data.cameras.new("c"); cd.lens=38; co=bpy.data.objects.new("c",cd); sc.collection.objects.link(co); co.location=(0,-6.5,1.15); co.rotation_euler=(math.radians(93),0,0); sc.camera=co
r=sc.render; r.engine="CYCLES"; sc.cycles.samples=24; sc.cycles.use_denoising=True; r.resolution_x=1080; r.resolution_y=1920; r.resolution_percentage=70; r.filepath=sys.argv[-1]; sc.view_settings.view_transform="Standard"; r.threads_mode="FIXED"; r.threads=2; sc.view_settings.look="AgX - Medium High Contrast" if False else "None"
import time; t=time.time(); bpy.ops.render.render(write_still=True); print("czas",time.time()-t)
