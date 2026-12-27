import sys, bpy, math; sys.path.insert(0, sys.argv[-2]); D = sys.argv[-1]
import piezas as Z; Z.TX = D + 'tx/'; Z.PH = D + 'ph/'
bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene
a = Z.avatar(); a.pose(br=((0, .42, 0), (0, .42, 0)), an=(.1, .1)); g, d = Z.saldo(a.tor, 'av', ['n12'], .95, (0, -.70, 3.35 - 2.36))
b = Z.avatar.__globals__['vecino']('ab', '#a8714e', '#6a35b0', '#5a2414', cara='abuela', pelo='mono', pcol='#8d8f94'); Z.gafas(b); b.pose((3.6, 0, 0), br=((.2, .2, 0), (0, .2, 0)))
c = Z.vecino('em', '#b9794f', '#5aa9e6', '#15161f', cara='preocupado', pelo='copete'); c.pose((-3.7, 0, 0), br=((.9, .2, 0), (-.5, .2, 0)), an=(.6, .3), pies=[(.6, .7, 0), (-.3, 0, 0)])
p, pc = Z.pipe3d(); p.location = (6.4, 0, 0); p.rotation_euler = (0, 0, .3)
q = Z.avatar('av2') if 0 else None
Z.obj('piso', Z.malla('piso', [(-40, -40, 0), (40, -40, 0), (40, 40, 0), (-40, 40, 0)], [(0, 1, 2, 3)]), None, Z.mat('piso', '#8a8078', .7))
w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.35, .5, .75, 1)
l = bpy.data.lights.new('s', 'SUN'); l.energy = 4; l.angle = .03; l.color = (1, .9, .75); o = Z.obj('s', l); o.rotation_euler = (.85, .1, .6)
k = bpy.data.cameras.new('c'); k.sensor_fit = 'VERTICAL'; k.angle = .5; o = Z.obj('c', k, loc=(1.2, -21, 5)); o.rotation_euler = (math.radians(86), 0, 0); s.camera = o
s.render.engine = 'CYCLES'; s.cycles.samples = 24; s.cycles.use_denoising = True; s.render.resolution_x = 1500; s.render.resolution_y = 1000; s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Medium High Contrast'
s.render.filepath = D + 'm/pz.png'; bpy.ops.render.render(write_still=True)
