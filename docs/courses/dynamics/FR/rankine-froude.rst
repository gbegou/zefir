Théorie de Rankine-Froude des hélices 1D
========================================

Une hélice est une roue munie d'aubes profilées permettant :

- soit de mettre un fluide en mouvement : ventilateur, avion, hélicoptère ;
- soit de transformer l'énergie cinétique d'un fluide en énergie mécanique de
  rotation : éolienne, moulinet.

La théorie de Rankine-Froude considère l'hélice comme une **machine à
impulsion** communiquant une variation de pression :math:`\Delta P` à chaque
particule traversant le disque balayé.

Hypothèses
----------

- fluide incompressible ;
- fluide parfait ;
- pas d'influence du mouvement de rotation de l'hélice ;
- hélice en translation uniforme ;
- pressions et vitesses uniformes loin en amont et en aval.

.. figure:: /_static/cours/slide-092.jpg
   :width: 100%
   :alt: Tube de courant traversant le disque d'hélice

   Tube de courant, évolution de la vitesse et saut de pression au passage du
   disque.

Bilan de quantité de mouvement sur le tube de courant
-------------------------------------------------------

Sous les hypothèses d'écoulement permanent, de pesanteur négligée et de fluide
parfait, :eq:`thqdm` se réduit à

.. math::

   \oiint_{\partial V} \rho \vec{v} (\vec{v} \cdot \vec{n})\, \mathrm{d}S
     = -\oiint_{\partial V} P \vec{n}\, \mathrm{d}S
     = \vec{F}_{\text{hélice} \to \text{fluide}}

En projection sur l'axe de l'hélice :

.. math::
   :label: rankine-qdm

   F_{\text{hélice} \to \text{fluide}} = q_m (v_2 - v_1) = \rho S v (v_2 - v_1)

Bilan sur une surface plate entourant le disque
-------------------------------------------------

En appliquant le même théorème à un volume infiniment plat entourant le disque
— où la vitesse est constante, donc le flux de quantité de mouvement nul :

.. math::
   :label: rankine-pression

   F_{\text{hélice} \to \text{fluide}} = S (p_1 - p_2)

Vitesse au disque
-----------------

L'identification de :eq:`rankine-qdm` et :eq:`rankine-pression`, combinée à
Bernoulli appliqué de part et d'autre du disque, donne le résultat central de
la théorie :

.. math::
   :label: rankine-vitesse

   \vec{v} = \frac{\vec{v}_1 + \vec{v}_2}{2}

.. admonition:: Interprétation
   :class: important

   La vitesse au disque est la **moyenne** des vitesses amont et aval. La
   moitié de l'accélération du fluide a donc déjà eu lieu en amont du disque,
   l'autre moitié se produit en aval.

.. figure:: /_static/cours/slide-091.jpg
   :width: 100%
   :alt: Rankine et Froude

   William Rankine (1820-1872) et Robert Edmund Froude (1846-1924).

Modélisation en CFD
-------------------

.. todo::

   Reprendre la planche 94 : le modèle de disque actuateur (*actuator disk*)
   utilisé pour représenter une hélice en CFD sans mailler les pales.
