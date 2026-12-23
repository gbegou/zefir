.. _cours:

Cours de mécanique des fluides
==============================

Cours de Guillaume Bégou dispensé dans le cadre du cursus ingénieur de l'ESTACA.

Textes et figures sous licence `CC BY-NC-ND 4.0
<https://creativecommons.org/licenses/by-nc-nd/4.0/deed.fr>`_.


.. toctree::
   :maxdepth: 2
   :caption: Chapitres

   kinematic/FR/index
   dynamics/FR/index
   headloss/FR/index
   boundary-layer/FR/index
   cfd/FR/index

.. toctree::
   :maxdepth: 1
   :caption: Applications et annexes

   applications/index
   experimenter

Conventions de notation
-----------------------

.. list-table::
   :header-rows: 1
   :widths: 20 80

   * - Symbole
     - Définition
   * - :math:`\vec{v}`
     - vitesse, de composantes :math:`(v_x, v_y, v_z)` ou :math:`(v_r, v_\theta, v_z)`
   * - :math:`\vec{\Omega}`
     - vorticité, :math:`\vec{\Omega} = \tfrac{1}{2}\,\vec{\mathrm{rot}}\,\vec{v}`
   * - :math:`\varphi`
     - potentiel des vitesses, :math:`\vec{v} = \vec{\mathrm{grad}}\,\varphi`
   * - :math:`\psi`
     - fonction de courant
   * - :math:`f`
     - potentiel complexe, :math:`f(z) = \varphi + i\psi`
   * - :math:`\Gamma`
     - circulation
   * - :math:`q_v`
     - débit volumique (source si :math:`q_v > 0`, puits si :math:`q_v < 0`)

.. warning::

   Attention à la convention de vorticité : ce cours pose
   :math:`\vec{\Omega} = \tfrac{1}{2}\vec{\mathrm{rot}}\,\vec{v}`, alors qu'une
   partie de la littérature anglo-saxonne appelle *vorticity* le rotationnel
   lui-même, sans le facteur :math:`1/2`.
