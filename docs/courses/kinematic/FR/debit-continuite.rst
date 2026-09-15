Débit et conservation de la masse
=================================

Débit massique et débit volumique
---------------------------------

À travers une surface :math:`S` de normale :math:`\vec{n}` :

.. math::
   :label: debits

   q_v = \iint_S \vec{v} \cdot \vec{n}\, \mathrm{d}S
   \qquad\qquad
   q_m = \iint_S \rho\, \vec{v} \cdot \vec{n}\, \mathrm{d}S

En écoulement incompressible, :math:`q_m = \rho\, q_v`.

Pour un tube de courant de sections :math:`S_1` et :math:`S_2`, le fluide ne
traversant pas la paroi latérale, la conservation du débit massique en régime
permanent donne

.. math::

   \rho_1 v_1 S_1 = \rho_2 v_2 S_2
   \qquad \xrightarrow{\ \text{incompressible}\ } \qquad
   v_1 S_1 = v_2 S_2

Équation de continuité
----------------------

La forme locale de la conservation de la masse s'écrit

.. math::
   :label: continuite

   \frac{\partial \rho}{\partial t} + \mathrm{div}(\rho \vec{v}) = 0

soit, en développant et en faisant apparaître la dérivée particulaire
:eq:`derivee-particulaire-scalaire` :

.. math::

   \frac{\mathrm{D}\rho}{\mathrm{D}t} + \rho\, \mathrm{div}\,\vec{v} = 0

Deux cas particuliers importants :

- écoulement **permanent** : :math:`\mathrm{div}(\rho \vec{v}) = 0` ;
- écoulement **incompressible** : :math:`\mathrm{div}\,\vec{v} = 0`, l'écoulement
  est alors *conservatif*.

.. admonition:: Applications — partiel 2019
   :class: tip

   .. todo::

      Reprendre les énoncés et corrigés des planches 21 et 23 du support
      PowerPoint (applications « partiel 2019 » sur le débit et sur l'équation
      de continuité).
