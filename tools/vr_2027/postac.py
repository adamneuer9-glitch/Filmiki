# postac: kurtka ze zdjecia napompowana do 3D + ciemne spodnie i buty z chodem
import bpy,sys,math,numpy as np
from mathutils import Vector
from PIL import Image
import cv2
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
im=Image.open("kurt.png").convert("RGBA"); im.thumbnail((900,900)); W,H=im.size; A=np.array(im)[...,3]>128
A=cv2.morphologyEx(A.astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9))); A=(cv2.GaussianBlur(A.astype(np.float32),(0,0),5)>.5).astype(np.uint8)
D=cv2.distanceTransform(A,cv2.DIST_L2,5); st=3; HT=.92; px=HT/H
R=70.; dd=np.clip(D/R,0,1); Z=np.sqrt(1-(1-dd)**2)*.15; Z=cv2.GaussianBlur(Z.astype(np.float32),(0,0),4)
ys,xs=np.arange(0,H,st),np.arange(0,W,st); idx={}; V=[];F=[];UV=[]
for side in(1,-1):
    for y in ys:
        for x in xs:
            if A[y,x]: idx[(side,y,x)]=len(V); V.append(((x-W/2)*px,-side*Z[y,x],(H-y)*px)); UV.append((x/W,1-y/H))
    for y in ys[:-1]:
        for x in xs[:-1]:
            q=[(side,y,x),(side,y+st,x),(side,y+st,x+st),(side,y,x+st)]
            if all(k in idx for k in q): f=[idx[k] for k in q]; F.append(f if side==1 else f[::-1])
me=bpy.data.meshes.new("k"); me.from_pydata(V,[],F); uv=me.uv_layers.new()
for l in me.loops: uv.data[l.index].uv=UV[l.vertex_index]
for p in me.polygons: p.use_smooth=True
k=bpy.data.objects.new("kurtka",me); sc.collection.objects.link(k)
rgb=np.array(im)[...,:3]; mask=(A==0).astype(np.uint8); Image.fromarray(cv2.inpaint(rgb[...,::-1].copy(),mask,9,cv2.INPAINT_TELEA)[...,::-1]).save("kurt_t.png")
m=bpy.data.materials.new("km"); m.use_nodes=True; nt=m.node_tree; b=nt.nodes["Principled BSDF"]; t=nt.nodes.new("ShaderNodeTexImage"); t.image=bpy.data.images.load("kurt_t.png")
nt.links.new(t.outputs[0],b.inputs["Base Color"]); b.inputs["Roughness"].default_value=.42; bu=nt.nodes.new("ShaderNodeBump"); bu.inputs["Strength"].default_value=.5; bu.inputs["Distance"].default_value=.02; nt.links.new(t.outputs[0],bu.inputs["Height"]); nt.links.new(bu.outputs[0],b.inputs["Normal"]); me.materials.append(m)
bpy.ops.import_scene.gltf(filepath="mod/Soldier.glb"); arm=bpy.data.objects["Character"]; body=bpy.data.objects["vanguard_Mesh"]
for n in("vanguard_visor","Icosphere"): bpy.data.objects.remove(bpy.data.objects[n])
walk=bpy.data.actions["Walk"]; arm.animation_data.action=walk; 
for tr in arm.animation_data.nla_tracks: tr.mute=True
try: arm.animation_data.action_slot=walk.slots[0]
except Exception as e: print(e)
keep={g.index for g in body.vertex_groups if any(s in g.name for s in("Leg","Foot","Toe","Hips"))}
import bmesh; bm=bmesh.new(); bm.from_mesh(body.data); dl=bm.verts.layers.deform.active
bmesh.ops.delete(bm,geom=[v for v in bm.verts if sum(w for g,w in v[dl].items() if g in keep)<.5],context="VERTS"); bm.to_mesh(body.data); bm.free()
bl=bpy.data.materials.new("bl"); bl.use_nodes=True; q=bl.node_tree.nodes["Principled BSDF"]; q.inputs["Base Color"].default_value=(.012,.012,.014,1); q.inputs["Roughness"].default_value=.6; body.data.materials.clear(); body.data.materials.append(bl)
print("arm rot",arm.rotation_mode,arm.location,arm.scale)
piv=bpy.data.objects.new("piv",None); sc.collection.objects.link(piv); arm.parent=piv; piv.rotation_euler=(0,0,math.pi); k.parent=None
def light(loc,e,size,col,tgt=(0,0,1.1)):
    d=bpy.data.lights.new("l","AREA"); d.energy=e; d.color=col; d.size=size; o=bpy.data.objects.new("l",d); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat("-Z","Y").to_euler()
PO=sys.argv[-2]=="po"; out=sys.argv[-1]
light((-3,-3,3.4),150,1.5,(1,.88,.74)); light((3,-4,1.5),40,2,(.6,.75,1))
for x in(-3,3): light((x,2.5,2.4),330 if PO else 60,1.2,(1,.4,.08) if PO else (1,.75,.4))
sc.world=bpy.data.worlds.new("w"); cd=bpy.data.cameras.new("c"); cd.lens=95; co=bpy.data.objects.new("c",cd); sc.collection.objects.link(co); co.location=(0,-8.2,1.0); co.rotation_euler=(math.radians(90),0,0); sc.camera=co
r=sc.render; r.engine="CYCLES"; sc.cycles.samples=12; sc.cycles.use_denoising=True; r.resolution_x=540; r.resolution_y=960; r.film_transparent=True; sc.view_settings.view_transform="Standard"; r.threads_mode="FIXED"; r.threads=2
hn=[b.name for b in arm.pose.bones if b.name.endswith("Hips")][0]
for f in range(0,24,2):
    sc.frame_set(f); bpy.context.view_layer.update(); hb=arm.matrix_world@arm.pose.bones[hn].head
    k.location=(hb.x,hb.y-.03,hb.z-.24); k.rotation_euler=(0,math.radians(2.5)*math.sin(f/24.8*2*math.pi),math.radians(8)*math.sin(f/24.8*2*math.pi))
    for nm,hk,hb2 in(("n",True,False),("k",False,True)):
        k.hide_render=hk; body.hide_render=hb2; r.filepath=f"{out}_{nm}{f:02d}.png"; bpy.ops.render.render(write_still=True)
