#!/bin/bash

# 构建文档脚本
echo "Building documentation..."

# 进入 docs 目录
cd docs

# 清理之前的构建
make clean

# 生成 HTML 文档
make html

# 检查是否成功
if [ $? -eq 0 ]; then
    echo "✅ Documentation built successfully!"
    echo "📖 Open docs/_build/html/index.html in your browser to view the documentation"
else
    echo "❌ Documentation build failed!"
    exit 1
fi
