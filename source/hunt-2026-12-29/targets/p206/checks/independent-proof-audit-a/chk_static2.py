from chk_static import *
lam=10.
anch = mix((0.05, bump(0, .1)), (0.05, bump(np.pi/2, .1)), (0.5, bump(1.0, .3)))
anch2 = mix((0.05, bump(np.pi, .1)), (0.05, bump(1.5*np.pi, .1)), (0.5, bump(4.0, .3)))
rest = bump(.8, .15)
d = [Dens(anch), Dens(anch2), Dens(anch), Dens(anch2), Dens(rest)]
for use in (('cot1','tan1'), ('cot1',), ('tan1',)):
    for D in (8, 16): run(5, d, 40., D, 200000, 'few anchors '+'+'.join(use), use=use)
# all anchors on the same side (m_j=0): signs of large cot still both possible
a0 = mix((0.05, bump(0, .1)), (0.05, bump(np.pi/2, .1)), (0.5, bump(.7, .3)))
d = [Dens(a0)]*4+[Dens(bump(.5, .1))]
for use in (('cot1','tan1'), ('cot1','tan1','q+','q-')): run(5, d, 40., 16, 200000, 'all in (0,1) '+'+'.join(use), use=use)
