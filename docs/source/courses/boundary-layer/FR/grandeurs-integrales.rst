Grandeurs et équations intégrales
=================================

Épaisseur de déplacement
------------------------

Dans la couche limite, le débit massique est plus faible que celui d'un fluide
parfait qui occuperait la même hauteur :math:`\delta` à la vitesse :math:`u_e`.
On exprime ce déficit par une hauteur :math:`\delta_1` :

.. math::

   \dot m = \int_0^\delta \rho u\,dy = \rho_e u_e (\delta - \delta_1)

.. admonition:: Épaisseur de déplacement
   :class: important

   .. math::
      :label: cl-delta1

      \delta_1 = \int_0^\delta \left( 1 - \frac{\rho u}{\rho_e u_e} \right) dy

   C'est la hauteur dont il faut déplacer la paroi, en fluide parfait, pour
   avoir le même débit massique que dans la couche limite.

Épaisseur de quantité de mouvement
----------------------------------

De la même façon, à débit massique égal, le débit de quantité de mouvement est
plus faible que celui d'un fluide parfait :

.. math::

   \dot q = \int_0^\delta (\rho u)\,u\,dy
     = \rho_e u_e^2 (\delta - \delta_1 - \theta)

.. admonition:: Épaisseur de quantité de mouvement
   :class: important

   .. math::
      :label: cl-theta

      \theta = \int_0^\delta \frac{\rho u}{\rho_e u_e}
        \left( 1 - \frac{u}{u_e} \right) dy

   :math:`\delta_1 + \theta` est la hauteur dont il faut déplacer la paroi, en
   fluide parfait, pour avoir le même débit de quantité de mouvement que dans la
   couche limite.

.. admonition:: Démonstration
   :collapsible: closed

   .. math::

      \theta = \int_0^\delta \frac{\rho u}{\rho_e u_e}\,dy
             - \int_0^\delta \frac{\rho u^2}{\rho_e u_e^2}\,dy
        = (\delta - \delta_1)
          - \frac{1}{\rho_e u_e^2}\int_0^\delta \rho u^2\,dy

   d'où :math:`\int_0^\delta \rho u^2\,dy = \rho_e u_e^2(\delta - \delta_1 - \theta)`.

Autres épaisseurs et facteur de forme
-------------------------------------

.. list-table::
   :header-rows: 1
   :widths: 26 44 30

   * - Grandeur
     - Définition
     - Signification
   * - Facteur de forme
     - :math:`H = \dfrac{\delta_1}{\theta}`
     - forme du profil de vitesse
   * - Épaisseur d'énergie cinétique
     - :math:`\delta_3 = \displaystyle\int_0^\delta \frac{\rho u}{\rho_e u_e}\left(1 - \frac{u^2}{u_e^2}\right)dy`
     - perte d'énergie cinétique :math:`\rho_e u_e^3\delta_3` (utile pour les
       moteurs enterrés)
   * - Épaisseur d'enthalpie totale
     - :math:`\Delta = \displaystyle\int_0^\delta \frac{\rho u}{\rho_e u_e}\left(\frac{h_i}{h_{ie}} - 1\right)dy`
     - excès d'enthalpie totale :math:`\rho_e u_e h_{ie}\Delta`

Les versions **incompressibles** :math:`\delta_{1i}`, :math:`\theta_i`,
:math:`H_i`, :math:`\delta_{3i}` et :math:`\Delta_i` s'obtiennent en remplaçant
:math:`\rho u/(\rho_e u_e)` par :math:`u/u_e`.

Équation de continuité intégrale
--------------------------------

On intègre l'équation de continuité stationnaire entre 0 et :math:`\delta(x)`,
avec le théorème de Leibniz :

.. math::

   \int_0^{\delta(x)} \frac{\partial f}{\partial x}\,dy
     = \frac{d}{dx}\left( \int_0^{\delta(x)} f\,dy \right)
       - \frac{d\delta}{dx}\,f(x, y = \delta(x))

Il vient

.. math::
   :label: cl-continuite-integrale

   \frac{d\dot m}{dx} = \frac{d}{dx}\Big( \rho_e u_e(\delta - \delta_1) \Big)
     = \rho_e u_e \left( \frac{d\delta}{dx} - \frac{v_\delta}{u_e} \right)
     = \rho_e u_e\,C_E

où :math:`C_E` est le coefficient d'entraînement. La variation du débit dans la
couche limite est la différence entre le débit qui entre parce que la frontière
s'élève (:math:`\rho_e u_e\,d\delta`) et celui qui sort par la vitesse verticale
(:math:`\rho_e v_\delta\,dx`).

Équation de von Kármán
----------------------

À la frontière de la couche limite, :math:`\rho \to \rho_e` et
:math:`\frac{\partial u}{\partial y} \to 0`, donc l'équation de quantité de mouvement devient

.. math::
   :label: cl-euler-exterieur

   \rho_e u_e \frac{du_e}{dx} = -\frac{dP}{dx}

En remplaçant :math:`dP/dx` et en intégrant l'équation de quantité de mouvement
sur la hauteur de la couche limite, on obtient :

.. admonition:: Équation de von Kármán
   :class: important

   .. math::
      :label: cl-von-karman

      \frac{d\theta}{dx} + \theta\left( \frac{H + 2}{u_e}\frac{du_e}{dx}
        + \frac{1}{\rho_e}\frac{d\rho_e}{dx} \right) = \frac{C_f}{2}

Couplage Euler et couche limite
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Si on connaît :math:`u_e(x)` et :math:`\rho_e(x)` à la paroi par un calcul non
visqueux, et :math:`\theta` et :math:`H` par des corrélations (Drela, 2014), on en
déduit :math:`C_f`, donc :math:`\tau_p` puis l'effort visqueux.

L'écoulement non visqueux peut venir d'un calcul des équations d'Euler, d'une
méthode de panneaux, de la méthode VLM (*Vortex Lattice Method*), de la ligne
portante de Prandtl, de la théorie des profils minces, de la méthode des
caractéristiques ou de la théorie choc-détente.

Dans un **couplage fort**, on calcule :math:`\delta_1 = H\theta`, on l'ajoute aux
parois et on recommence jusqu'à convergence. C'est le principe de Xfoil
(M. Drela) : méthode des panneaux 2D et équation de von Kármán.

Application à une plaque plane
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Avec :math:`u_e` et :math:`\rho_e` constantes, :eq:`cl-von-karman` se réduit à

.. math::
   :label: cl-von-karman-plaque

   \frac{d\theta}{dx} = \frac{C_f}{2}

La traînée visqueuse d'une face de longueur :math:`L` et de profondeur :math:`l`
est donc

.. math::

   F_{x,v} = \int_0^L \rho_\infty U_\infty^2 \frac{d\theta}{dx}\,l\,dx
     = \rho_\infty U_\infty^2\,\theta(L)\,l
   \qquad\Rightarrow\qquad
   C_x = \frac{F_{x,v}}{\frac{1}{2}\rho_\infty U_\infty^2\,l L}
     = \frac{2\,\theta(L)}{L}

.. admonition:: Exemple : traînée d'un profil NACA 0012
   :class: tip

   On assimile un profil NACA 0012 de corde :math:`L = 1` m à une plaque plane,
   avec :math:`Re_L = 0{,}7\,10^6`. Le profil a **deux faces**, donc
   :math:`C_x = 4\,\theta(L)/L` :

   - laminaire, :math:`\theta = 0{,}664\,x/\sqrt{Re_x}` :
     :math:`C_x = 0{,}0032` ;
   - turbulent, :math:`\theta = 0{,}037\,x/Re_x^{1/5}` : :math:`C_x = 0{,}0100`.

   La valeur expérimentale, 0,009, est comprise entre les deux.

Résumé des relations de plaque plane incompressible
---------------------------------------------------

.. list-table::
   :header-rows: 1

   * - Grandeur
     - Laminaire (:doc:`plaque-plane`)
     - Turbulent (:doc:`turbulente`)
   * - Hauteur
     - :math:`\delta = 5{,}2\,x\,Re_x^{-1/2}`
     - :math:`\delta = 0{,}38\,x\,Re_x^{-1/5}`
   * - Épaisseur de déplacement
     - :math:`\delta_1 = 1{,}72\,x\,Re_x^{-1/2}`
     - :math:`\delta_1 = 0{,}0475\,x\,Re_x^{-1/5}`
   * - Épaisseur de quantité de mouvement
     - :math:`\theta = 0{,}664\,x\,Re_x^{-1/2}`
     - :math:`\theta = 0{,}037\,x\,Re_x^{-1/5}`
   * - Coefficient de frottement
     - :math:`C_f = 0{,}664\,Re_x^{-1/2}`
     - :math:`C_f = 0{,}0592\,Re_x^{-1/5}`
