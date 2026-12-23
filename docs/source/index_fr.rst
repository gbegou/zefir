:orphan:

.. ZEFIR documentation master file

ZEFIR - Écoulements potentiels
==============================

**ZEFIR fournit aux élèves ingénieurs des ressources et des outils pour la mécanique des
fluides.**

ZEFIR rassemble des supports de cours, des scripts Python et des outils pour apprendre
et enseigner la mécanique des fluides et l'aérodynamique.

Il s'adresse aux élèves ingénieurs qui découvrent les notions fondamentales comme aux
enseignants qui préparent des démonstrations.

- :doc:`installation_fr`
- :doc:`courses/index`
- En anglais : :doc:`usage`, :doc:`examples`, :doc:`api`, :doc:`gui`

Présentation
============

Fonctionnalités
---------------

- **Ligne de commande** : ouverture des fenêtres avec ``python -m zefir <command>``
- **Fenêtre interactive** : création et visualisation d'écoulements potentiels, avec
  PySide6
- **Écoulements élémentaires** : écoulement uniforme, source, puits, doublet, tourbillon
  et loi de puissance
- **Modes d'affichage** : lignes de courant, équipotentielles, norme de la vitesse et
  coefficient de pression
- **Journal intégré** : messages en temps réel, filtrés par niveau (DEBUG à CRITICAL)
- **Usage pédagogique** : conçu pour les élèves ingénieurs et les enseignants
- **Architecture extensible** : ajout facile de nouveaux écoulements, fenêtres et
  affichages

Démarrage rapide
----------------

**Méthode 1 : en ligne de commande (recommandée)**

.. code-block:: bash

   # Launch the potential flow GUI
   python -m zefir potentialflow

   # With custom log level
   python -m zefir potentialflow --log-level DEBUG

   # In fullscreen mode
   python -m zefir potentialflow --fullscreen

**Méthode 2 : depuis Python**

.. code-block:: python

   from zefir.gui.potential import main
   main()

**Méthode 3 : création de la fenêtre dans un programme**

.. code-block:: python

   from zefir.gui.potential import PotentialFlowGUI
   import sys
   from PySide6.QtWidgets import QApplication

   app = QApplication(sys.argv)
   window = PotentialFlowGUI()
   window.show()
   sys.exit(app.exec())

Les pages ci-dessous donnent plus de détails.

Index et tables
===============

* :ref:`genindex`
* :ref:`modindex`
* :ref:`search`

