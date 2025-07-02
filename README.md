# 算法工程师Python包模板

这是一个专为算法工程师设计的Python包模板，使用现代化的`pyproject.toml`构建系统。

## 🚀 特性

- ✅ 使用`pyproject.toml`作为单一配置文件
- ✅ 现代化的构建系统（hatchling）
- ✅ 完整的开发工具链配置
- ✅ 针对算法/数据科学的依赖管理
- ✅ 类型提示支持
- ✅ 自动化代码质量检查
- ✅ 完整的测试框架
- ✅ 文档生成支持

## 📦 项目结构

```
pkg-pyproject-template/
├── src/
│   └── pkg_pyproject_template/
│       ├── __init__.py
│       ├── core/
│       │   ├── __init__.py
│       │   └── algorithms.py
│       ├── utils/
│       │   ├── __init__.py
│       │   └── helpers.py
│       └── cli.py
├── tests/
│   ├── __init__.py
│   ├── test_algorithms.py
│   └── test_helpers.py
├── docs/
│   ├── conf.py
│   └── index.rst
├── examples/
│   ├── basic_usage.ipynb
│   └── advanced_examples.ipynb
├── pyproject.toml
├── README.md
├── LICENSE
├── .pre-commit-config.yaml
└── .gitignore
```

## 🛠️ 快速开始

### 1. 克隆模板

```bash
git clone https://github.com/yourusername/pkg-pyproject-template.git
cd pkg-pyproject-template
```

### 2. 安装开发环境

```bash
# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate  # Windows

# 安装包（开发模式）
pip install -e ".[dev]"

# 或者安装所有可选依赖
pip install -e ".[dev,docs,deep-learning,data-processing]"
```

### 3. 初始化pre-commit钩子

```bash
pre-commit install
```

### 4. 运行测试

```bash
pytest
```

### 5. 生成文档

```bash
# 使用脚本生成文档
./build_docs.sh

# 或者手动生成
cd docs
make html
```

生成的文档位于 `docs/_build/html/index.html`，可以在浏览器中打开查看。

## 📋 依赖管理

> 💡 **配置说明**：详细的 `pyproject.toml` 配置解释请查看 [配置详解文档](docs/pyproject_explanation.md)

### 核心依赖

- **numpy**: 数值计算
- **pandas**: 数据处理
- **scipy**: 科学计算
- **scikit-learn**: 机器学习
- **matplotlib**: 数据可视化
- **seaborn**: 统计图表
- **jupyter**: 交互式开发

### 可选依赖

#### 开发工具 (`dev`)
```bash
pip install -e ".[dev]"
```
包含：pytest, black, isort, flake8, mypy, pre-commit

#### 深度学习 (`deep-learning`)
```bash
pip install -e ".[deep-learning]"
```
包含：torch, tensorflow, transformers

#### 大数据处理 (`data-processing`)
```bash
pip install -e ".[data-processing]"
```
包含：dask, vaex, xarray

#### 文档生成 (`docs`)
```bash
pip install -e ".[docs]"
```
包含：sphinx, sphinx-rtd-theme, myst-parser

## 🔧 构建和发布

### 构建包

```bash
# 构建源码分发包
python -m build --sdist

# 构建wheel包
python -m build --wheel

# 同时构建两种格式
python -m build
```

### 发布到PyPI

```bash
# 发布到测试PyPI
python -m twine upload --repository testpypi dist/*

# 发布到正式PyPI
python -m twine upload dist/*
```

## 🧪 测试

### 运行所有测试
```bash
pytest
```

### 运行测试并生成覆盖率报告
```bash
pytest --cov=src/pkg_pyproject_template --cov-report=html
```

### 运行特定测试
```bash
pytest tests/test_algorithms.py -v
```

## 📝 代码质量

### 代码格式化
```bash
# 使用black格式化代码
black src/ tests/

# 使用isort整理导入
isort src/ tests/
```

### 代码检查
```bash
# 运行flake8检查
flake8 src/ tests/

# 运行mypy类型检查
mypy src/
```

### 自动化检查
项目配置了pre-commit钩子，会在每次提交时自动运行：
- 代码格式化（black, isort）
- 代码质量检查（flake8, mypy）
- 文件完整性检查

#### pre-commit 的作用

pre-commit 是一个强大的 Git 钩子管理工具，主要作用是**在代码提交前自动执行代码质量检查**，确保提交的代码符合项目规范。

**主要功能：**
- ✅ **自动化代码质量检查**：在每次 `git commit` 前自动运行
- ✅ **统一团队代码风格**：自动格式化代码，确保风格一致
- ✅ **错误预防**：在提交前发现潜在问题，避免污染代码库
- ✅ **团队协作**：减少代码审查中的格式问题

#### 项目配置

项目在 `.pre-commit-config.yaml` 中配置了以下检查：

```yaml
repos:
  - repo: https://github.com/psf/black
    rev: 24.3.0
    hooks:
      - id: black  # 代码格式化

  - repo: https://github.com/pre-commit/mirrors-isort
    rev: v5.12.0
    hooks:
      - id: isort  # 导入语句排序

  - repo: https://github.com/pycqa/flake8
    rev: 6.1.0
    hooks:
      - id: flake8  # 代码风格检查

  - repo: https://github.com/pre-commit/mirrors-mypy
    rev: v1.4.1
    hooks:
      - id: mypy  # 类型检查

  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v4.4.0
    hooks:
      - id: trailing-whitespace  # 删除行尾空格
      - id: end-of-file-fixer    # 文件末尾换行
      - id: check-yaml           # 检查YAML语法
      - id: check-added-large-files  # 检查大文件
```

#### 使用流程

**1. 安装 pre-commit**
```bash
pip install pre-commit
```

**2. 安装 Git 钩子**
```bash
pre-commit install
```

**3. 正常开发流程**
```bash
# 修改代码
git add .
git commit -m "feat: add new algorithm"  # 自动运行检查
```

#### 实际效果示例

**✅ 检查通过：**
```bash
$ git commit -m "add sorting algorithm"
black....................................................................Passed
isort....................................................................Passed
flake8...................................................................Passed
mypy.....................................................................Passed
trailing-whitespace.....................................................Passed
end-of-file-fixer.......................................................Passed
check-yaml.............................................................Passed
check-added-large-files...............................................Passed
[main abc1234] add sorting algorithm
```

**❌ 检查失败（自动修复）：**
```bash
$ git commit -m "add sorting algorithm"
black....................................................................Failed
- hook id: black
- files were modified by this hook

reformatted src/pkg_pyproject_template/core/algorithms.py
All done! ✨ 🍰 ✨
1 file reformatted.

isort....................................................................Passed
flake8...................................................................Passed
# ... 其他检查
```

**❌ 检查失败（需要手动修复）：**
```bash
$ git commit -m "add sorting algorithm"
flake8...................................................................Failed
- hook id: flake8
- exit code: 1

src/pkg_pyproject_template/core/algorithms.py:15:1: E302 expected 2 blank lines, found 1
src/pkg_pyproject_template/core/algorithms.py:25:80: E501 line too long (89 > 79 characters)
```

#### 手动运行检查

也可以手动运行所有检查：
```bash
pre-commit run --all-files  # 检查所有文件
pre-commit run black        # 只运行 black
pre-commit run flake8       # 只运行 flake8
```

#### 对算法工程师的价值

1. **代码质量保证**：确保算法实现符合 Python 最佳实践
2. **团队协作**：统一代码风格，减少代码审查中的格式问题
3. **自动化**：无需手动运行检查，专注于算法逻辑
4. **错误预防**：在提交前发现潜在问题，避免污染代码库

## 📚 文档

### 生成文档
```bash
cd docs
make html
```

### 查看文档
生成的文档位于 `docs/_build/html/index.html`

## 🎯 自定义配置

### 修改项目信息

编辑 `pyproject.toml` 中的 `[project]` 部分：

```toml
[project]
name = "your-package-name"
version = "0.1.0"
description = "你的包描述"
authors = [
    {name = "你的名字", email = "your.email@example.com"},
]
```

### 添加新的依赖

在 `pyproject.toml` 中添加：

```toml
[project]
dependencies = [
    "numpy>=1.21.0",
    "your-new-dependency>=1.0.0",
]

[project.optional-dependencies]
your-extra = [
    "extra-dependency>=1.0.0",
]
```

### 配置工具

项目预配置了多个开发工具：

- **Black**: 代码格式化
- **isort**: 导入排序
- **flake8**: 代码风格检查
- **mypy**: 类型检查
- **pytest**: 测试框架
- **pre-commit**: Git钩子

所有工具的配置都在 `pyproject.toml` 中，无需额外的配置文件。

## 🤝 贡献指南

1. Fork 项目
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开 Pull Request

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 🙏 致谢

- [Python Packaging Authority](https://packaging.python.org/) - 包管理最佳实践
- [Hatch](https://hatch.pypa.io/) - 现代化的Python项目管理器
- [Black](https://black.readthedocs.io/) - 代码格式化工具
- [pre-commit](https://pre-commit.com/) - Git钩子框架

## 📞 联系方式

- 项目主页: [https://github.com/yourusername/pkg-pyproject-template](https://github.com/yourusername/pkg-pyproject-template)
- 问题反馈: [https://github.com/yourusername/pkg-pyproject-template/issues](https://github.com/yourusername/pkg-pyproject-template/issues)
