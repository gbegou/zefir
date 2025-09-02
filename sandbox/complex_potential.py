import sys
sys.path.append("..")
import matplotlib.pyplot as plt
import numpy as np
from zefir.potential import UniformFlow, PotentialSuperposition, DoubletFlow


flow = PotentialSuperposition()
flow.append(UniformFlow((1., 0.)))
flow.append(DoubletFlow(1., (0., 0.)))

nx, ny = 200,200
xvals = np.linspace(0-1.0, 1.0, num=nx)
yvals = np.linspace(-1.0, 1.0, ny)
xvals, yvals = np.meshgrid(xvals, yvals, indexing="ij")
zvals = xvals +1.0j*yvals

print(zvals)
fvals = flow(zvals)
velocity = flow.velocity(zvals)

plt.contourf(xvals, yvals, fvals.real) # type: ignore
plt.contour(xvals, yvals, fvals.imag) # type: ignore
plt.grid(True) #type: ignore
plt.show() # type: ignore

plt.contourf(xvals, yvals, fvals.imag) # type: ignore
plt.show() # type: ignore
