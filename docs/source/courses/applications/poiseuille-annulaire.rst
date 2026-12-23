.. _app-poiseuille-annulaire:

Écoulement de Poiseuille annulaire
==================================

Un fluide s'écoule entre deux cylindres coaxiaux fixes, de rayons :math:`R_1 < R_2`
et de longueur :math:`L`, sous l'effet de la différence de pression :math:`P_0 - P_L`.

`Page interactive <../../_static/interactive/poiseuille.html>`_ : coupe de l'écoulement, passage au
Poiseuille plan et à la conduite, démarrage depuis le repos. Elle s'ouvre aussi sur téléphone.

Équation
--------

Écoulement stationnaire, laminaire, incompressible, établi, axisymétrique et sans
rotation autour de l'axe : :math:`\vec{v} = v_z(r)\, \vec{e_z}`. La projection sur
:math:`r` donne une pression qui ne dépend que de :math:`z`, et

.. math::

   \frac{dP}{dz} = -G, \qquad G = \frac{P_0 - P_L}{L}

La projection sur l'axe se réduit à l'équilibre entre pression et viscosité :

.. math::

   \frac{1}{r} \frac{d}{dr} \left( r \frac{dv_z}{dr} \right) = - \frac{G}{\mu},
   \qquad v_z(R_1) = v_z(R_2) = 0

Solution
--------

Deux intégrations donnent

.. math::

   v_z = - \frac{G r^2}{4 \mu} + C_1 \ln r + C_2

En conduite, le terme en :math:`\ln r` est éliminé car il est infini sur l'axe. Ici,
:math:`r = 0` n'est pas dans le fluide : on le garde. Les deux conditions
d'adhérence donnent

.. math::

   v_z = \frac{G}{4\mu} \left[ R_2^2 - r^2
         + (R_2^2 - R_1^2)\, \frac{\ln(r / R_2)}{\ln(R_2 / R_1)} \right]

Contrainte, maximum et débit
----------------------------

.. math::

   \tau_{rz} = \mu \frac{dv_z}{dr}
             = \frac{G}{4} \left[ \frac{R_2^2 - R_1^2}{r \ln(R_2 / R_1)} - 2r \right]

La vitesse est maximale là où la contrainte s'annule :

.. math::

   r_{max}^2 = \frac{R_2^2 - R_1^2}{2 \ln(R_2 / R_1)}

.. math::

   q_v = \frac{\pi G}{8 \mu} \left[ R_2^4 - R_1^4
         - \frac{(R_2^2 - R_1^2)^2}{\ln(R_2 / R_1)} \right]

Cas limites
-----------

.. image:: ../../_static/figures/applications/poiseuille_annulaire.png
   :alt: Profils annulaires comparés au Poiseuille plan et à la conduite
   :width: 100%

- :math:`R_1 \to R_2` : on retrouve l'écoulement de Poiseuille plan. L'écart est déjà faible
  pour :math:`R_1 / R_2 = 0{,}5`.
- :math:`R_1 \to 0` : on tend vers la conduite, mais très lentement. L'écart sur le débit
  décroît comme :math:`1 / \ln(R_2 / R_1)`, soit encore 7 % pour
  :math:`R_1 / R_2 = 10^{-6}`.

Avec zefir
----------

.. code-block:: python

   from zefir.viscous import AnnularPoiseuille

   flow = AnnularPoiseuille(r1=5e-3, r2=10e-3, gradient=2, mu=1e-3)
   flow.r_max               # 7,36e-3 m
   flow.velocity(flow.r_max)
   flow.flow_rate
