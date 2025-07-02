# pyproject.toml 配置详解

本文档详细解释了 `pyproject.toml` 文件中各个配置项的含义和作用，帮助初学者理解现代 Python 项目的配置方式。

## 文件结构概览

```toml
[build-system]          # 构建系统配置
[project]               # 项目基本信息
[project.optional-dependencies]  # 可选依赖分组
[project.scripts]       # 命令行工具入口点
[tool.hatch.build]      # 构建工具配置
[tool.black]            # 代码格式化工具配置
[tool.isort]            # 导入排序工具配置
[tool.mypy]             # 类型检查工具配置
[tool.pytest.ini_options]  # 测试框架配置
[tool.coverage]         # 代码覆盖率配置
[tool.pre-commit]       # Git 钩子配置
```

## 详细配置说明

### 1. 构建系统配置

```toml
[build-system]
requires = ["hatchling"]        # 构建工具依赖
build-backend = "hatchling.build"  # 构建后端
```

**作用：** 告诉 Python 包管理器使用哪个工具来构建这个项目。

### 2. 项目基本信息

```toml
[project]
name = "pkg-pyproject-template"  # 包名（用于 pip install）
version = "0.1.0"               # 版本号
description = "算法工程师Python包模板 - 使用pyproject.toml构建系统"
readme = "README.md"            # 项目说明文件
license = {text = "MIT"}        # 开源许可证
authors = [                     # 作者信息
    {name = "Breezedeus", email = "breezedeus@gmail.com"},
]
keywords = ["algorithm", "machine-learning", "data-science", "template"]
classifiers = [                 # PyPI 分类标签
    "Development Status :: 3 - Alpha",
    "Intended Audience :: Developers",
    # ... 更多分类
]
requires-python = ">=3.8"       # Python 版本要求
dependencies = [                # 核心依赖包
    "numpy>=1.21.0",
    "pandas>=1.3.0",
    # ... 更多依赖
]
```

**作用：** 定义项目的基本信息、依赖关系和发布信息。

### 3. 可选依赖分组

```toml
[project.optional-dependencies]
dev = [                         # 开发工具依赖
    "pytest>=6.0.0",
    "black>=22.0.0",
    # ...
]
docs = [                        # 文档生成依赖
    "sphinx>=4.0.0",
    "sphinx-rtd-theme>=1.0.0",
    # ...
]
deep-learning = [               # 深度学习依赖
    "torch>=1.12.0",
    "tensorflow>=2.8.0",
    # ...
]
```

**作用：** 将依赖按用途分组，可以按需安装：
- `pip install -e ".[dev]"` - 安装开发工具
- `pip install -e ".[docs]"` - 安装文档工具
- `pip install -e ".[dev,docs]"` - 同时安装多个分组

### 4. 命令行工具入口点

```toml
[project.scripts]
algorithm-cli = "pkg_pyproject_template.cli:main"
```

**作用：** 安装包后，可以直接在命令行使用 `algorithm-cli` 命令。

### 5. 构建工具配置

```toml
[tool.hatch.build.targets.wheel]
packages = ["src/pkg_pyproject_template"]  # 指定要打包的目录

[tool.hatch.build.targets.sdist]
include = [                     # 源码分发包包含的文件
    "/src",
    "/tests",
    "/docs",
    # ...
]
```

**作用：** 配置如何构建分发包（wheel 和 sdist）。

### 6. 代码格式化工具配置

```toml
[tool.black]
line-length = 88                # 每行最大字符数
target-version = ['py38']       # 目标 Python 版本
include = '\.pyi?$'             # 处理的文件类型
extend-exclude = '''            # 排除的目录
/(
  \.eggs
  | \.git
  | build
  | dist
)/
'''
```

**作用：** 配置 Black 代码格式化工具的行为。

### 7. 导入排序工具配置

```toml
[tool.isort]
profile = "black"               # 使用 black 兼容的配置
multi_line_output = 3           # 多行导入的格式
line_length = 88                # 行长度限制
known_first_party = ["pkg_pyproject_template"]  # 本地包名
```

**作用：** 配置 isort 自动整理 Python 导入语句。

### 8. 类型检查工具配置

```toml
[tool.mypy]
python_version = "3.8"          # Python 版本
warn_return_any = true          # 警告返回 Any 类型
disallow_untyped_defs = true    # 禁止未类型化的函数定义
disallow_incomplete_defs = true # 禁止不完整的类型定义
# ... 更多类型检查规则

[[tool.mypy.overrides]]         # 特定模块的覆盖配置
module = [
    "numpy.*",
    "pandas.*",
    # ...
]
ignore_missing_imports = true   # 忽略缺失的导入
```

**作用：** 配置 MyPy 静态类型检查工具。

### 9. 测试框架配置

```toml
[tool.pytest.ini_options]
minversion = "6.0"              # 最低 pytest 版本
addopts = "-ra -q --strict-markers --strict-config"  # 默认选项
testpaths = ["tests"]           # 测试文件目录
python_files = ["test_*.py", "*_test.py"]  # 测试文件模式
python_classes = ["Test*"]      # 测试类模式
python_functions = ["test_*"]   # 测试函数模式
```

**作用：** 配置 pytest 测试框架的行为。

### 10. 代码覆盖率配置

```toml
[tool.coverage.run]
source = ["src"]                # 覆盖率统计的源码目录
omit = [                        # 排除的文件
    "*/tests/*",
    "*/test_*",
    "*/__pycache__/*",
]

[tool.coverage.report]
exclude_lines = [               # 排除的行
    "pragma: no cover",
    "def __repr__",
    # ...
]
```

**作用：** 配置代码覆盖率统计工具。

### 11. Git 钩子配置

```toml
[tool.pre-commit.ci]
autofix_commit_msg = "style: auto fixes from pre-commit hooks"
autoupdate_commit_msg = "ci: pre-commit autoupdate"

[[tool.pre-commit.hooks]]       # 预提交钩子配置
id = "trailing-whitespace"      # 钩子 ID
args = ["--markdown-linebreak-ext=md"]  # 钩子参数
```

**作用：** 配置 pre-commit 在代码提交前自动运行的检查。

## 常用命令

```bash
# 安装项目（开发模式）
pip install -e .

# 安装特定依赖分组
pip install -e ".[dev]"
pip install -e ".[dev,docs]"

# 构建分发包
python -m build

# 运行代码格式化
black src/ tests/

# 运行导入排序
isort src/ tests/

# 运行类型检查
mypy src/

# 运行测试
pytest

# 运行测试并生成覆盖率报告
pytest --cov=src/pkg_pyproject_template --cov-report=html
```

## 最佳实践

1. **版本管理**：使用语义化版本号（如 0.1.0）
2. **依赖版本**：指定最低版本要求，避免过于严格的版本锁定
3. **分组管理**：将依赖按用途分组，便于按需安装
4. **工具配置**：为每个开发工具提供合理的默认配置
5. **文档化**：在 README 中说明如何安装和使用

## 参考资源

- [PEP 518](https://peps.python.org/pep-0518/) - 构建系统要求
- [PEP 621](https://peps.python.org/pep-0621/) - 项目元数据
- [TOML 规范](https://toml.io/en/) - TOML 格式说明
- [Hatch 文档](https://hatch.pypa.io/) - 构建工具文档
