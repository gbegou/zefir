Théorème de transport de Reynolds
=================================

Énoncé
------

Soit :math:`V(t)` le volume d'une particule fluide en mouvement à la vitesse
:math:`\vec{v}`, et :math:`\Phi` un champ scalaire. Le théorème de transport
s'écrit

.. math::
   :label: transport-scalaire

   \frac{\mathrm{D}}{\mathrm{D}t} \left( \iiint_V \Phi\, \mathrm{d}V \right)
     = \iiint_V \frac{\partial \Phi}{\partial t}\, \mathrm{d}V
     + \oiint_{\partial V} \Phi\, (\vec{v} \cdot \vec{n})\, \mathrm{d}S

Pour un champ vectoriel :math:`\vec{A}`, la forme est identique composante par
composante :

.. math::
   :label: transport-vectoriel

   \frac{\mathrm{D}}{\mathrm{D}t} \left( \iiint_V \vec{A}\, \mathrm{d}V \right)
     = \iiint_V \frac{\partial \vec{A}}{\partial t}\, \mathrm{d}V
     + \oiint_{\partial V} \vec{A}\, (\vec{v} \cdot \vec{n})\, \mathrm{d}S

Application au volume d'une particule fluide
--------------------------------------------

En prenant :math:`\Phi = 1` dans :eq:`transport-scalaire` :

- le terme instationnaire s'annule, :math:`\iiint_V \partial_t \Phi\, \mathrm{d}V = 0` ;
- le terme de flux se transforme par Green-Ostrogradski,
  :math:`\oiint_{\partial V} (\vec{v} \cdot \vec{n})\, \mathrm{d}S
  = \iiint_V \mathrm{div}(\vec{v})\, \mathrm{d}V`.

D'où

.. math::

   \frac{\mathrm{D}V}{\mathrm{D}t} = \iiint_V \mathrm{div}(\vec{v})\, \mathrm{d}V

.. admonition:: Interprétation
   :class: important

   La variation de volume d'une particule fluide est quantifiée par
   :math:`\mathrm{div}(\vec{v})`. Si le volume ne varie pas, alors
   :math:`\mathrm{div}(\vec{v}) = 0` : c'est la définition d'un écoulement
   **conservatif**.

Application à la conservation de la masse
------------------------------------------

Dans un écoulement conservatif, la masse d'une particule fluide se conserve :
:math:`m = \mathrm{cste}`, donc :math:`\mathrm{D}m / \mathrm{D}t = 0`. En
exprimant :math:`m = \iiint_V \rho\, \mathrm{d}V` et en appliquant
:eq:`transport-scalaire` :

.. math::

   \iiint_V \frac{\partial \rho}{\partial t}\, \mathrm{d}V
     + \oiint_{\partial V} \rho (\vec{v} \cdot \vec{n})\, \mathrm{d}S = 0

puis par Green-Ostrogradski :

.. math::

   \iiint_V \left( \frac{\partial \rho}{\partial t}
     + \mathrm{div}(\rho \vec{v}) \right) \mathrm{d}V = 0

Le volume :math:`V` étant quelconque, l'intégrande est nul : on retrouve
l'**équation de continuité** :eq:`continuite`,

.. math::

   \frac{\partial \rho}{\partial t} + \mathrm{div}(\rho \vec{v}) = 0

.. note::

   C'est ce raisonnement — regrouper sous une seule intégrale de volume, puis
   invoquer le caractère quelconque du volume pour annuler l'intégrande — qui
   sera réutilisé tel quel pour passer de la forme intégrale à la forme locale
   de Navier-Stokes.
