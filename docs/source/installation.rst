Installation
============

Requirements
------------

- Python 3.8 or higher
- NumPy >= 1.20
- Matplotlib >= 3.5
- PySide6 >= 6.0

Installing from Source
----------------------

1. Clone the repository:

.. code-block:: bash

   git clone https://gitlab.com/gbegou/zefir.git
   cd zefir

2. Install in development mode:

.. code-block:: bash

   pip install -e .

This will install all dependencies automatically.

Verifying Installation
----------------------

Test that the GUI launches correctly:

.. code-block:: bash

   python -c "from zefir.potential import PotentialFlowGUI; print('Installation successful!')"

Or run the test script:

.. code-block:: bash

   python sandbox/test_gui.py