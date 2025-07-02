"""
命令行接口模块

提供命令行工具来使用算法包的功能。
"""

import argparse
import sys
from pathlib import Path
from typing import Optional

from .core.algorithms import (
    quick_sort,
    binary_search,
    k_means_clustering,
    linear_regression,
    fibonacci,
)
from .utils.helpers import (
    validate_input,
    format_output,
    data_loader,
    result_saver,
    create_sample_data,
    print_summary_stats,
)


def main() -> None:
    """主命令行入口函数"""
    parser = argparse.ArgumentParser(
        description="算法工程师Python包模板 - 命令行工具",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例用法:
  # 快速排序
  algorithm-cli sort --input "3,1,4,1,5,9,2,6"
  
  # 二分搜索
  algorithm-cli search --input "1,2,3,4,5,6,7,8,9" --target 5
  
  # K-means聚类
  algorithm-cli cluster --samples 100 --features 2 --clusters 3
  
  # 线性回归
  algorithm-cli regression --samples 50 --features 3
  
  # 斐波那契数列
  algorithm-cli fibonacci --n 20
        """,
    )
    
    subparsers = parser.add_subparsers(dest="command", help="可用命令")
    
    # 排序命令
    sort_parser = subparsers.add_parser("sort", help="排序算法")
    sort_parser.add_argument("--input", required=True, help="输入数组（逗号分隔）")
    sort_parser.add_argument("--algorithm", choices=["quick", "bubble", "merge"], 
                           default="quick", help="排序算法")
    sort_parser.add_argument("--output", help="输出文件路径")
    
    # 搜索命令
    search_parser = subparsers.add_parser("search", help="搜索算法")
    search_parser.add_argument("--input", required=True, help="已排序数组（逗号分隔）")
    search_parser.add_argument("--target", required=True, type=float, help="搜索目标")
    search_parser.add_argument("--output", help="输出文件路径")
    
    # 聚类命令
    cluster_parser = subparsers.add_parser("cluster", help="K-means聚类")
    cluster_parser.add_argument("--samples", type=int, default=100, help="样本数量")
    cluster_parser.add_argument("--features", type=int, default=2, help="特征数量")
    cluster_parser.add_argument("--clusters", type=int, default=3, help="聚类数量")
    cluster_parser.add_argument("--output", help="输出文件路径")
    
    # 回归命令
    regression_parser = subparsers.add_parser("regression", help="线性回归")
    regression_parser.add_argument("--samples", type=int, default=100, help="样本数量")
    regression_parser.add_argument("--features", type=int, default=3, help="特征数量")
    regression_parser.add_argument("--output", help="输出文件路径")
    
    # 斐波那契命令
    fib_parser = subparsers.add_parser("fibonacci", help="斐波那契数列")
    fib_parser.add_argument("--n", type=int, required=True, help="计算第n项")
    fib_parser.add_argument("--output", help="输出文件路径")
    
    # 数据生成命令
    data_parser = subparsers.add_parser("data", help="生成示例数据")
    data_parser.add_argument("--samples", type=int, default=100, help="样本数量")
    data_parser.add_argument("--features", type=int, default=3, help="特征数量")
    data_parser.add_argument("--output", required=True, help="输出文件路径")
    data_parser.add_argument("--format", choices=["csv", "json"], default="csv", help="输出格式")
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    try:
        if args.command == "sort":
            handle_sort(args)
        elif args.command == "search":
            handle_search(args)
        elif args.command == "cluster":
            handle_cluster(args)
        elif args.command == "regression":
            handle_regression(args)
        elif args.command == "fibonacci":
            handle_fibonacci(args)
        elif args.command == "data":
            handle_data_generation(args)
        else:
            print(f"未知命令: {args.command}")
            sys.exit(1)
    
    except Exception as e:
        print(f"错误: {e}", file=sys.stderr)
        sys.exit(1)


def handle_sort(args: argparse.Namespace) -> None:
    """处理排序命令"""
    # 解析输入数组
    try:
        arr = [float(x.strip()) for x in args.input.split(",")]
    except ValueError:
        print("错误: 输入数组格式不正确，请使用逗号分隔的数字")
        sys.exit(1)
    
    print(f"原始数组: {arr}")
    
    # 执行排序
    if args.algorithm == "quick":
        result = quick_sort(arr)
        print(f"快速排序结果: {result}")
    elif args.algorithm == "bubble":
        from .core.algorithms import bubble_sort
        result = bubble_sort(arr)
        print(f"冒泡排序结果: {result}")
    elif args.algorithm == "merge":
        from .core.algorithms import merge_sort
        result = merge_sort(arr)
        print(f"归并排序结果: {result}")
    
    # 保存结果
    if args.output:
        result_saver(result, args.output, "json")


def handle_search(args: argparse.Namespace) -> None:
    """处理搜索命令"""
    # 解析输入数组
    try:
        arr = [float(x.strip()) for x in args.input.split(",")]
    except ValueError:
        print("错误: 输入数组格式不正确，请使用逗号分隔的数字")
        sys.exit(1)
    
    print(f"搜索数组: {arr}")
    print(f"搜索目标: {args.target}")
    
    # 执行搜索
    result = binary_search(arr, args.target)
    
    if result is not None:
        print(f"找到目标值，索引: {result}")
    else:
        print("未找到目标值")
    
    # 保存结果
    if args.output:
        result_data = {
            "array": arr,
            "target": args.target,
            "found_index": result,
            "found": result is not None
        }
        result_saver(result_data, args.output, "json")


def handle_cluster(args: argparse.Namespace) -> None:
    """处理聚类命令"""
    print(f"生成 {args.samples} 个样本，{args.features} 个特征")
    print(f"聚类数量: {args.clusters}")
    
    # 生成示例数据
    X, _ = create_sample_data(args.samples, args.features)
    
    # 执行聚类
    labels, model = k_means_clustering(X, args.clusters)
    
    print(f"聚类完成，标签分布: {dict(zip(*np.unique(labels, return_counts=True)))}")
    
    # 保存结果
    if args.output:
        result_data = {
            "data": X.tolist(),
            "labels": labels.tolist(),
            "cluster_centers": model.cluster_centers_.tolist(),
            "n_clusters": args.clusters
        }
        result_saver(result_data, args.output, "json")


def handle_regression(args: argparse.Namespace) -> None:
    """处理回归命令"""
    print(f"生成 {args.samples} 个样本，{args.features} 个特征")
    
    # 生成示例数据
    X, y = create_sample_data(args.samples, args.features)
    
    # 执行回归
    model, metrics = linear_regression(X, y)
    
    print("线性回归结果:")
    print(f"  R² 分数: {metrics['r2_score']:.4f}")
    print(f"  MSE: {metrics['mse']:.4f}")
    print(f"  RMSE: {metrics['rmse']:.4f}")
    print(f"  系数: {metrics['coefficients']}")
    print(f"  截距: {metrics['intercept']:.4f}")
    
    # 保存结果
    if args.output:
        result_data = {
            "X": X.tolist(),
            "y": y.tolist(),
            "metrics": metrics,
            "coefficients": metrics['coefficients'].tolist(),
            "intercept": float(metrics['intercept'])
        }
        result_saver(result_data, args.output, "json")


def handle_fibonacci(args: argparse.Namespace) -> None:
    """处理斐波那契命令"""
    if args.n < 0:
        print("错误: n必须是非负整数")
        sys.exit(1)
    
    result = fibonacci(args.n)
    print(f"斐波那契数列第 {args.n} 项: {result}")
    
    # 保存结果
    if args.output:
        result_data = {
            "n": args.n,
            "fibonacci_number": result
        }
        result_saver(result_data, args.output, "json")


def handle_data_generation(args: argparse.Namespace) -> None:
    """处理数据生成命令"""
    print(f"生成 {args.samples} 个样本，{args.features} 个特征")
    
    # 生成示例数据
    X, y = create_sample_data(args.samples, args.features)
    
    # 创建DataFrame
    import pandas as pd
    feature_names = [f"feature_{i}" for i in range(args.features)]
    df = pd.DataFrame(X, columns=feature_names)
    df['target'] = y
    
    print("数据摘要:")
    print_summary_stats(df)
    
    # 保存结果
    result_saver(df, args.output, args.format)


if __name__ == "__main__":
    main() 