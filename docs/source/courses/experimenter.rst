Expérimenter avec Python
========================

Chaque script ci-dessous traite un seul phénomène et tient dans un seul fichier. Il
n'est pas nécessaire de connaître Python pour s'en servir.

Mode d'emploi
-------------

1. Installer Python avec un éditeur, par exemple `Spyder <https://www.spyder-ide.org>`_,
   qui contient déjà ``numpy`` et ``matplotlib``. Avec un autre éditeur, les installer
   avec ``pip install numpy matplotlib``.
2. Télécharger un script et l'ouvrir dans l'éditeur.
3. Lancer le script : une figure s'affiche.
4. Modifier une valeur sous la ligne ``Parameters to change``, puis relancer.

Un ``#`` commence un commentaire, ignoré par Python. Les nombres s'écrivent avec un
point : ``0.8``. ``1e5`` signifie :math:`10^5`.

Advection
---------

:download:`advection.py <../../examples/advection.py>` : transport d'un signal à la vitesse
:math:`a`, voir :doc:`cfd/FR/schema-spatial`.

- Passer ``cfl`` à ``1.0``, puis à ``1.1``.
- Passer ``n`` à ``400`` : la diffusion numérique diminue-t-elle ?
- Choisir ``scheme = "centred"`` avec ``cfl = 0.2``.

Tube à choc
-----------

:download:`shock_tube.py <../../examples/shock_tube.py>` : volumes finis pour les équations
d'Euler 1D, voir :doc:`cfd/FR/riemann`.

- Comparer ``"van-leer"`` et ``"lax-friedrichs"``.
- Passer ``n`` à ``400`` : quelle onde reste la plus étalée ?
- Diminuer ``p_right`` : comment évolue la vitesse du choc ? La comparer à la vitesse du
  son dans le gaz de droite, :math:`\sqrt{\gamma p_R/\rho_R}`.

Convergence du résidu
---------------------

:download:`steady_residual.py <../../examples/steady_residual.py>` : itérations vers une
solution stationnaire, voir :doc:`cfd/FR/integration-temporelle`.

- Diviser ``cfl`` par 2 : que devient le nombre d'itérations ?
- Passer ``cfl`` à ``1.1``.
- Doubler ``n`` : le nombre d'itérations double-t-il ?

Couche limite laminaire
-----------------------

:download:`falkner_skan.py <../../examples/falkner_skan.py>` : profils de vitesse avec
gradient de pression, voir :doc:`boundary-layer/FR/gradient-pression`.

- Mettre ``betas = [0]`` et retrouver :math:`f''(0)` de la plaque plane.
- Mettre ``betas = [-0.1, -0.15, -0.19, -0.198]`` : que devient le frottement à la paroi ?

Couche limite turbulente
------------------------

:download:`turbulent_profile.py <../../examples/turbulent_profile.py>` : profil
:math:`u^+(y^+)` et loi log, voir :doc:`boundary-layer/FR/turbulente`.

- Changer ``a_plus`` : quelle constante de la loi log varie ?
- Lire sur la figure où le profil quitte :math:`u^+ = y^+`.

Plaque mise en mouvement
------------------------

:download:`stokes.py <../../examples/stokes.py>` : premier problème de Stokes, voir
:doc:`applications/stokes`.

- Remplacer l'eau par l'air, ``nu = 1.5e-5`` : pourquoi le calcul s'écarte-t-il de la
  solution exacte ? Augmenter ``height``.
- Passer ``diffusion_number`` à ``0.55``.

Écoulement entre deux tubes
---------------------------

:download:`poiseuille.py <../../examples/poiseuille.py>` : vitesse et contrainte entre deux
cylindres, voir :doc:`applications/poiseuille-annulaire`.

- Rapprocher ``r1`` de ``r2`` : où se place le maximum de vitesse ?
- Réduire ``r1`` : que devient la contrainte sur le tube intérieur ?
