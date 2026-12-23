Appendix — Turbulence models
============================

Boussinesq hypothesis
---------------------

Turbulence has effects comparable to those of viscosity. Boussinesq (1877) therefore
proposed to model :math:`\overline{\overline{R}}` on the expression of the viscous
stress tensor,
:math:`\overline{\overline{\overline{\sigma}_v}} = 2\mu\overline{\overline{D}}`:

.. admonition:: Boussinesq hypothesis
   :class: important

   .. math::
      :label: bl-boussinesq

      \overline{\overline{R}} = 2\mu_t\overline{\overline{D}} - \frac{2}{3}\rho k_t\overline{\overline{I}}, \qquad
      \overline{\overline{D}} = \frac{1}{2}\left( \overline{\overline{\mathrm{grad}}}\,\vec{\overline{V}}
        + \left(\overline{\overline{\mathrm{grad}}}\,\vec{\overline{V}}\right)^T \right)

   :math:`\mu_t(x, y, z)` is a turbulent "viscosity". It is a property of the flow,
   whereas :math:`\mu` is a property of the fluid.

The term :math:`-\frac{2}{3}\rho k_t\overline{\overline{I}}` makes the traces
consistent: in incompressible flow
:math:`\mathrm{tr}(\overline{\overline{D}}) = \mathrm{div}\,\vec{\overline{V}} = 0`,
whereas :math:`\mathrm{tr}(\overline{\overline{R}}) = -2\rho k_t`. It is sometimes
ignored, when the model does not provide :math:`k_t`.

Families of models
------------------

- **First-order models** (*Eddy Viscosity Models*): :math:`\overline{\overline{R}}` is
  modelled with a turbulent viscosity.

  - algebraic models, without a transport equation (Baldwin-Lomax);
  - one-equation models (Spalart-Allmaras);
  - two-equation models (:math:`k-\varepsilon`, :math:`k-\omega`, :math:`k-\omega` SST).

- **Second-order models** (*Reynolds Stress Models*): equations are solved for the
  :math:`\overline{u_i'u_j'}` and the unknown terms that appear in them are modelled.

Spalart-Allmaras model
----------------------

Spalart and Allmaras (1994) write a transport equation for the turbulent viscosity
:math:`\nu_t = \mu_t/\rho`:

.. math::

   \frac{D\nu_t}{Dt} = P + D - \varepsilon

- **Production**: the more turbulence and the more deformation there is, the more
  turbulence is produced. :math:`P = c_{b1} S \nu_t`, where :math:`S` is the magnitude
  of the vorticity.
- **Diffusion**: a classical form of diffusion, completed by a term in :math:`c_{b2}`:

  .. math::

     D = \frac{1}{\sigma}\left[ \mathrm{div}\left( (\nu + \nu_t)\,\vec{\mathrm{grad}}\,\nu_t \right)
       + c_{b2}\left(\vec{\mathrm{grad}}\,\nu_t\right)^2 \right]

- **Destruction**: it takes place near the wall, at the distance :math:`d`:
  :math:`\varepsilon = c_{w1} f_w \left[ \nu_t/d \right]^2`.

For a better behaviour near the wall, a variable :math:`\tilde\nu` derived from
:math:`\nu_t` is used:

.. math::
   :label: bl-spalart-allmaras

   &\frac{\partial \tilde\nu}{\partial t} + \vec{\overline{V}}\cdot\vec{\mathrm{grad}}\,\tilde\nu
     = c_{b1}\tilde S\tilde\nu
       - c_{w1} f_w \left[ \frac{\tilde\nu}{d} \right]^2 \\
   &\quad       + \frac{1}{\sigma}\left[ \mathrm{div}\left( (\nu + \tilde\nu)\,\vec{\mathrm{grad}}\,\tilde\nu \right)
         + c_{b2}\left(\vec{\mathrm{grad}}\,\tilde\nu\right)^2 \right]

The coefficients :math:`c_{b1} = 0.1355`, :math:`c_{b2} = 0.622`, :math:`\sigma = 2/3`,
:math:`c_{w1}` and the function :math:`f_w` are calibrated on reference flows.

Variants:

- **SA-neg**: if :math:`\tilde\nu` becomes negative, another equation is solved and
  :math:`\mu_t = 0`. More robust on under-resolved meshes and transients;
- **SA-RC**: rotation and curvature correction of the production term;
- **SA-R**: reduces :math:`\mu_t` where the vorticity exceeds the strain rate, in
  vortices for example;
- **SA-LRe**: modification of :math:`c_{w2}` for low Reynolds number cases;
- **SA-QCR2000**: replaces the Boussinesq hypothesis with the QCR relation.

Two-equation models
-------------------

:math:`\nu_t` is rebuilt from the turbulent kinetic energy :math:`k` and its dissipation
rate :math:`\varepsilon`, or from the specific rate
:math:`\omega = \varepsilon/(C_\mu k)`:

.. math::

   \nu_t = C_\mu\frac{k^2}{\varepsilon} = \frac{k}{\omega}, \qquad C_\mu = 0.09

:math:`k-\varepsilon` **models** (Launder and Sharma, 1974):

.. math::

   \frac{\partial k}{\partial t} + \vec{\overline{V}}\cdot\vec{\mathrm{grad}}\,k &= P_k
     + \mathrm{div}\left[ \left(\nu + \frac{\nu_t}{\sigma_k}\right)\vec{\mathrm{grad}}\,k \right]
     - \varepsilon \\
   \frac{\partial \varepsilon}{\partial t} + \vec{\overline{V}}\cdot\vec{\mathrm{grad}}\,\varepsilon
     &= C_{\varepsilon,1}\frac{\varepsilon}{k}P_k
     + \mathrm{div}\left[ \left(\nu + \frac{\nu_t}{\sigma_\varepsilon}\right)
       \vec{\mathrm{grad}}\,\varepsilon \right]
     - C_{\varepsilon,2}\frac{\varepsilon^2}{k}

:math:`k-\omega` **models** (Wilcox, 1988):

.. math::

   \frac{\partial k}{\partial t} + \vec{\overline{V}}\cdot\vec{\mathrm{grad}}\,k &= P_k
     + \mathrm{div}\left[ (\nu + \sigma^*\nu_t)\,\vec{\mathrm{grad}}\,k \right] - \beta^* k\omega \\
   \frac{\partial \omega}{\partial t} + \vec{\overline{V}}\cdot\vec{\mathrm{grad}}\,\omega
     &= \alpha\frac{\omega}{k}P_k
     + \mathrm{div}\left[ (\nu + \sigma\nu_t)\,\vec{\mathrm{grad}}\,\omega \right] - \beta\omega^2

Each equation has the same structure: transport on the left; production, diffusion and
destruction on the right. The destruction of :math:`k` is the dissipation of the small
scales. The constants are calibrated on canonical flows.

The :math:`k-\omega` model gives better results with walls and pressure gradients, but
it is sensitive to the upstream conditions. The :math:`k-\omega` **SST** model (Menter,
1993) combines both: :math:`k-\varepsilon` far from the wall, :math:`k-\omega` near the
wall.

Non-linear relations: QCR
-------------------------

The QCR relations (*Quadratic Constitutive Relation*, Spalart) correct the Boussinesq
hypothesis :math:`\overline{\overline{R}}_B` with quadratic terms. For the 2000 version:

.. math::

   &R_{ij} = R_{B,ij} - C_{cr1}\left( O_{ik}R_{B,jk} + O_{jk}R_{B,ik} \right) \\
   &O_{ik} = \frac{2 W_{ik}}
     {\sqrt{\frac{\partial \overline{u}_m}{\partial x_n}\frac{\partial \overline{u}_m}{\partial x_n}}},
   \qquad
   W_{ik} = \frac{1}{2}\left( \frac{\partial \overline{u}_i}{\partial x_k} - \frac{\partial \overline{u}_k}{\partial x_i} \right)

The 2013 and 2020 versions add an isotropic term, useful when the model does not provide
:math:`k_t`.

Reference
---------

P. R. Spalart and S. R. Allmaras, *A One-Equation Turbulence Model for Aerodynamic
Flows*, La Recherche Aérospatiale, no. 1, 1994, pp. 5-21.
