"""
算法工程师Python包模板

这是一个专为算法工程师设计的Python包模板，
使用现代化的pyproject.toml构建系统。
"""

__version__ = "0.1.0"
__author__ = "Your Name"
__email__ = "your.email@example.com"

# 导入主要模块
from .core.algorithms import *
from .utils.helpers import *

# 定义包的公共API
__all__ = [
    # 从algorithms模块导入的函数
    "quick_sort",
    "binary_search",
    "k_means_clustering",
    "linear_regression",
    # 从helpers模块导入的函数
    "validate_input",
    "format_output",
    "performance_timer",
]

# 包级别的配置
PACKAGE_CONFIG = {
    "name": "pkg_pyproject_template",
    "version": __version__,
    "description": "算法工程师Python包模板",
    "python_requires": ">=3.8",
}
