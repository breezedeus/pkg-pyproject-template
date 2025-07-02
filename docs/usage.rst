使用指南
========

安装
----

.. code-block:: bash

   pip install -e .[dev]

基本用法
--------

.. code-block:: python

   from pkg_pyproject_template.core.algorithms import quick_sort
   arr = [3, 1, 4, 1, 5, 9, 2, 6]
   print(quick_sort(arr))

命令行工具
----------

.. code-block:: bash

   algorithm-cli sort --input "3,1,4,1,5,9,2,6"
