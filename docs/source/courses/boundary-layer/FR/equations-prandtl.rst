Équations de Prandtl
====================

Les ordres de grandeur du chapitre :doc:`definitions` permettent de simplifier
les équations de Navier-Stokes dans une couche limite **laminaire** 2D. On
complète les variables :eq:`cl-adim` par

.. math::

   \overline{P} = \frac{P}{\rho_\infty U_\infty^2}, \qquad
   \overline{\mu} = \frac{\mu}{\mu_\infty}, \qquad
   \overline{v} = \frac{v}{U_\infty}\sqrt{Re_L}

Quantité de mouvement selon x
-----------------------------

.. math::

   &\rho\frac{\partial u}{\partial t} + \rho u\frac{\partial u}{\partial x} + \rho v\frac{\partial u}{\partial y} = \\
   &\quad -\frac{\partial P}{\partial x} + \frac{\partial}{\partial y}\left(\mu\frac{\partial u}{\partial y}\right)
       + \frac{\partial}{\partial x}\left(\mu\frac{\partial u}{\partial x}\right)
       + \frac{1}{3}\frac{\partial}{\partial x}\left(\mu\,\mathrm{div}\,\vec{v}\right)

Après introduction des variables adimensionnées et simplification par
:math:`\rho_\infty U_\infty^2 / L` :

.. math::

   &\overline{\rho}\frac{\partial \overline{u}}{\partial \overline{t}} + \overline{\rho}\,\overline{u}\frac{\partial \overline{u}}{\partial \overline{x}} + \overline{\rho}\,\overline{v}\frac{\partial \overline{u}}{\partial \overline{y}} = \\
   &\quad -\frac{\partial \overline{P}}{\partial \overline{x}} + \frac{\partial}{\partial \overline{y}}\left(\overline{\mu}\frac{\partial \overline{u}}{\partial \overline{y}}\right)
       + \frac{1}{Re_L}\frac{\partial}{\partial \overline{x}}\left(\overline{\mu}\frac{\partial \overline{u}}{\partial \overline{x}}\right)
       + \frac{1}{3}\frac{1}{Re_L}\frac{\partial}{\partial \overline{x}}\left(\overline{\mu}\,\mathrm{div}\,\vec{\overline{v}}\right)

Les variables adimensionnées et leurs groupements sont d'ordre 1 : les termes en
:math:`1/Re_L` sont négligeables. **Seule la diffusion selon** :math:`y`
**subsiste** : la quantité de mouvement diffuse dans la direction normale à la
paroi, comme la chaleur avec l'hypothèse de plaque mince en thermique.

Quantité de mouvement selon y
-----------------------------

La même démarche, avec une simplification par
:math:`\rho_\infty U_\infty^2 \sqrt{Re_L} / L`, donne

.. math::

   &\frac{1}{Re_L}\left( \overline{\rho}\frac{\partial \overline{v}}{\partial \overline{t}} + \overline{\rho}\,\overline{u}\frac{\partial \overline{v}}{\partial \overline{x}}
     + \overline{\rho}\,\overline{v}\frac{\partial \overline{v}}{\partial \overline{y}} \right) = \\
   &\quad -\frac{\partial \overline{P}}{\partial \overline{y}}
       + \frac{1}{Re_L}\frac{\partial}{\partial \overline{y}}\left(\overline{\mu}\frac{\partial \overline{v}}{\partial \overline{y}}\right)
       + \frac{1}{Re_L^2}\frac{\partial}{\partial \overline{x}}\left(\overline{\mu}\frac{\partial \overline{v}}{\partial \overline{x}}\right)
       + \frac{1}{3}\frac{1}{Re_L}\frac{\partial}{\partial \overline{y}}\left(\overline{\mu}\,\mathrm{div}\,\vec{\overline{v}}\right)

Il ne reste que :math:`\frac{\partial P}{\partial y} = 0` : **la pression est constante dans la
hauteur de la couche limite**, :math:`P = P(t, x)`. Elle est imposée par
l'écoulement extérieur.

Énergie
-------

Pour un gaz calorifiquement parfait (:math:`C_p = cte`), :math:`h = C_p T`,
:math:`C_p - C_v = r` et :math:`C_p = \gamma r / (\gamma - 1)`. L'équation de
l'enthalpie s'écrit

.. math::

   &\rho\frac{\partial h}{\partial t} + \rho u\frac{\partial h}{\partial x} + \rho v\frac{\partial h}{\partial y} = \\
   &\quad \frac{\partial P}{\partial t} + u\frac{\partial P}{\partial x} + v\frac{\partial P}{\partial y}
       + \frac{\partial}{\partial y}\left(\lambda_c\frac{\partial T}{\partial y}\right)
       + \frac{\partial}{\partial x}\left(\lambda_c\frac{\partial T}{\partial x}\right) + \mu\,\Phi_D

où :math:`\Phi_D` est la fonction de dissipation :

.. math::

   &\Phi_D = \left(\frac{\partial u}{\partial y}\right)^2 + \left(\frac{\partial v}{\partial x}\right)^2
     + 2\frac{\partial u}{\partial y}\frac{\partial v}{\partial x} \\
   &\quad + \frac{4}{3}\left[ \left(\frac{\partial u}{\partial x}\right)^2 + \left(\frac{\partial v}{\partial y}\right)^2
       - \frac{\partial u}{\partial x}\frac{\partial v}{\partial y} \right]

En posant de plus :math:`\overline{h} = h / (C_p T_\infty)`, :math:`\overline{T} = T/T_\infty` et
:math:`\overline{\lambda_c} = \lambda_c/\lambda_\infty`, les termes en
:math:`1/Re_L` et :math:`1/Re_L^2` sont à nouveau négligés. Il reste la diffusion
de chaleur selon :math:`y` et le terme de dissipation
:math:`\mu\,(\partial u/\partial y)^2`.

Système complet
---------------

.. admonition:: Équations de Prandtl (couche limite laminaire 2D)
   :class: important

   .. math::
      :label: cl-prandtl

      &\frac{\partial \rho}{\partial t} + \frac{\partial \rho u}{\partial x} + \frac{\partial \rho v}{\partial y} = 0 \\
      &\rho\frac{\partial u}{\partial t} + \rho u\frac{\partial u}{\partial x} + \rho v\frac{\partial u}{\partial y}
        = -\frac{\partial P}{\partial x} + \frac{\partial}{\partial y}\left(\mu\frac{\partial u}{\partial y}\right) \\
      &\frac{\partial P}{\partial y} = 0 \\
      &\rho\frac{\partial h}{\partial t} + \rho u\frac{\partial h}{\partial x} + \rho v\frac{\partial h}{\partial y} = \frac{\partial P}{\partial t} + u\frac{\partial P}{\partial x} \\
      &\qquad + \frac{\partial}{\partial y}\left(\lambda_c\frac{\partial T}{\partial y}\right)
          + \mu\left(\frac{\partial u}{\partial y}\right)^2

Les conditions aux limites sont :

- **à la paroi, vitesse** : adhérence, :math:`u = 0` et :math:`v = 0`, ou
  :math:`v = v_p(x) \neq 0` en cas d'aspiration ou de soufflage (les parois de la
  soufflerie S2MA de l'Onera, à Modane, aspirent la couche limite) ;
- **à la paroi, température** : soit :math:`T_p(x)` est imposée (paroi isotherme)
  et on en déduit :math:`\Phi_p(x)`, soit :math:`\Phi_p(x)` est imposé et on en
  déduit :math:`T_p(x)` (:math:`\Phi_p = 0` : paroi athermane) ;
- **à la frontière de la couche limite** : raccord à un écoulement non visqueux,
  :math:`u = u_e(x)`, :math:`T = T_e(x)`, :math:`\rho = \rho_e(x)` et
  :math:`\frac{\partial u}{\partial y} = \frac{\partial T}{\partial y} = 0`.

Frottement à la paroi
---------------------

Dans une couche limite 2D, la seule contrainte visqueuse restante est
:math:`\mu\,\partial u/\partial y`. L'effort visqueux et le coefficient de
frottement s'en déduisent :

.. math::
   :label: cl-cf

   &\tau_p = \mu\left.\frac{\partial u}{\partial y}\right|_{y=0}, \qquad
   F_{x,v} = \iint \tau_p\,dS \\
   &C_f = \frac{\tau_p}{\frac{1}{2}\rho_e u_e^2}, \qquad
   Re_x = \frac{u_e x}{\nu_e}

.. admonition:: Exemple : traînée visqueuse d'une plaque plane laminaire
   :class: tip

   Pour une couche limite de plaque plane laminaire incompressible,
   :math:`C_f(x) = 0{,}664/\sqrt{Re_x}` (démontré au chapitre
   :doc:`plaque-plane`). Sur une face de longueur :math:`L` et de largeur
   :math:`l` :

   .. math::

      F_{x,v} = \frac{1}{2}\rho_e u_e^2\, l \int_0^L \frac{0{,}664}{\sqrt{Re_x}}\,dx
        = \frac{1}{2}\rho_e u_e^2\, l L\, \frac{1{,}328}{\sqrt{Re_L}}
