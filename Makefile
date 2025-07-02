# Makefile for Python Package Management
# 使用说明: make <target>
# 例如: make install-dev, make test, make build, make publish

.PHONY: help install install-dev install-docs install-all clean test test-cov lint format type-check docs build publish publish-testpypi clean-build clean-pyc clean-test clean-docs clean-all

# 默认目标：显示帮助信息
help:
	@echo "Python 包管理 Makefile"
	@echo "======================"
	@echo ""
	@echo "安装相关:"
	@echo "  install        - 安装包（开发模式）"
	@echo "  install-dev    - 安装开发依赖"
	@echo "  install-docs   - 安装文档生成依赖"
	@echo "  install-all    - 安装所有依赖（包括可选依赖）"
	@echo ""
	@echo "代码质量:"
	@echo "  lint           - 运行代码检查 (flake8)"
	@echo "  format         - 格式化代码 (black + isort)"
	@echo "  type-check     - 运行类型检查 (mypy)"
	@echo ""
	@echo "测试相关:"
	@echo "  test           - 运行测试"
	@echo "  test-cov       - 运行测试并生成覆盖率报告"
	@echo ""
	@echo "文档相关:"
	@echo "  docs           - 生成文档"
	@echo "  docs-serve     - 启动文档服务器"
	@echo ""
	@echo "构建发布:"
	@echo "  build          - 构建分发包"
	@echo "  publish        - 发布到 PyPI"
	@echo "  publish-test   - 发布到测试 PyPI"
	@echo ""
	@echo "清理相关:"
	@echo "  clean          - 清理构建文件"
	@echo "  clean-build    - 清理构建目录"
	@echo "  clean-pyc      - 清理 Python 缓存"
	@echo "  clean-test     - 清理测试缓存"
	@echo "  clean-docs     - 清理文档构建"
	@echo "  clean-all      - 清理所有临时文件"
	@echo ""
	@echo "其他:"
	@echo "  pre-commit     - 运行 pre-commit 检查"
	@echo "  update-deps    - 更新依赖版本"

# 变量定义
PYTHON := python
PIP := pip
PACKAGE_NAME := pkg-pyproject-template
PYTHON_VERSION := $(shell python -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')")

# 安装相关命令
install:
	@echo "安装包（开发模式）..."
	$(PIP) install -e .

install-dev:
	@echo "安装开发依赖..."
	$(PIP) install -e ".[dev]"

install-docs:
	@echo "安装文档生成依赖..."
	$(PIP) install -e ".[docs]"

install-all:
	@echo "安装所有依赖..."
	$(PIP) install -e ".[dev,docs,deep-learning,data-processing]"

# 代码质量检查
lint:
	@echo "运行代码检查..."
	flake8 src/ tests/ --max-line-length=88 --extend-ignore=E203,W503

format:
	@echo "格式化代码..."
	black src/ tests/
	isort src/ tests/

type-check:
	@echo "运行类型检查..."
	mypy src/

# 测试相关
test:
	@echo "运行测试..."
	pytest tests/ -v

test-cov:
	@echo "运行测试并生成覆盖率报告..."
	pytest tests/ --cov=src/$(PACKAGE_NAME) --cov-report=html --cov-report=term-missing -v
	@echo "覆盖率报告已生成，打开 htmlcov/index.html 查看详细报告"

# 文档相关
docs:
	@echo "生成文档..."
	./build_docs.sh

docs-serve:
	@echo "启动文档服务器..."
	cd docs/_build/html && python -m http.server 8000
	@echo "文档服务器已启动，访问 http://localhost:8000"

# 构建相关
build:
	@echo "构建分发包..."
	$(PIP) install build
	$(PYTHON) -m build
	@echo "构建完成！分发包位于 dist/ 目录"

# 发布相关
publish: build
	@echo "发布到 PyPI..."
	@echo "请确保已配置 PyPI 认证信息"
	$(PIP) install twine
	# ⚠️ 公司内部项目，需要发布到公司内部仓库，不要发布到 PyPI
	# $(PYTHON) -m twine upload dist/*

publish-test: build
	@echo "发布到测试 PyPI..."
	@echo "请确保已配置测试 PyPI 认证信息"
	$(PIP) install twine
	# ⚠️ 公司内部项目，需要发布到公司内部仓库，不要发布到 PyPI
	# $(PYTHON) -m twine upload --repository testpypi dist/*

# 清理相关
clean: clean-build clean-pyc clean-test clean-docs

clean-build:
	@echo "清理构建目录..."
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info/

clean-pyc:
	@echo "清理 Python 缓存..."
	find . -type f -name "*.py[co]" -delete
	find . -type d -name "__pycache__" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
	find . -type d -name ".mypy_cache" -exec rm -rf {} +

clean-test:
	@echo "清理测试缓存..."
	rm -rf .pytest_cache/
	rm -rf .coverage
	rm -rf htmlcov/
	rm -rf .tox/
	rm -rf .nox/

clean-docs:
	@echo "清理文档构建..."
	rm -rf docs/_build/

clean-all: clean
	@echo "清理所有临时文件..."
	rm -rf .venv/
	rm -rf venv/
	rm -rf env/

# 其他工具
pre-commit:
	@echo "运行 pre-commit 检查..."
	pre-commit run --all-files

pre-commit-install:
	@echo "安装 pre-commit 钩子..."
	pre-commit install

update-deps:
	@echo "更新依赖版本..."
	$(PIP) install --upgrade pip
	$(PIP) install --upgrade -e ".[dev,docs]"

# 开发环境设置
setup-dev: pre-commit-install install-dev
	@echo "开发环境设置完成！"
	@echo "已安装开发依赖和 pre-commit 钩子"

# 检查环境
check-env:
	@echo "检查 Python 环境..."
	@echo "Python 版本: $(PYTHON_VERSION)"
	@echo "当前目录: $(PWD)"
	@echo "包名: $(PACKAGE_NAME)"
	@$(PYTHON) -c "import sys; print('Python 路径:', sys.executable)"

# 版本管理
version:
	@echo "当前版本:"
	@$(PYTHON) -c "import re; print(re.search(r'version = \"([^\"]+)\"', open('pyproject.toml').read()).group(1))"

# 安全检查
security-check:
	@echo "运行安全检查..."
	$(PIP) install safety
	safety check

# 依赖分析
deps-tree:
	@echo "显示依赖树..."
	$(PIP) install pipdeptree
	pipdeptree

# 包信息
package-info:
	@echo "包信息:"
	@$(PYTHON) -c "import re; content = open('pyproject.toml').read(); name = re.search(r'name = \"([^\"]+)\"', content).group(1); version = re.search(r'version = \"([^\"]+)\"', content).group(1); desc = re.search(r'description = \"([^\"]+)\"', content).group(1); print(f'名称: {name}'); print(f'版本: {version}'); print(f'描述: {desc}')"

# 快速开发循环
dev: format lint test
	@echo "开发循环完成：格式化 -> 检查 -> 测试"

# 发布前检查
pre-publish: clean-all install-all format lint type-check test-cov build
	@echo "发布前检查完成！"
	@echo "所有检查通过，可以安全发布"

# 显示项目状态
status:
	@echo "项目状态:"
	@echo "=========="
	@make version
	@echo ""
	@echo "已安装的包:"
	@$(PIP) list | grep -E "(pkg-pyproject-template|pytest|black|isort|mypy|sphinx)"
	@echo ""
	@echo "Git 状态:"
	@git status --short || echo "不是 Git 仓库"
