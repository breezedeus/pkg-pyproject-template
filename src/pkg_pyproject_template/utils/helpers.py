"""
工具函数实现

包含各种辅助函数，如数据验证、格式化、性能监控等。
"""

import time
import json
import pickle
from typing import Any, Dict, List, Union, Optional, Callable, Tuple
from functools import wraps
import numpy as np
import pandas as pd
from pathlib import Path
import warnings


def validate_input(
    data: Any,
    expected_type: type,
    min_value: Optional[Union[int, float]] = None,
    max_value: Optional[Union[int, float]] = None,
    allow_none: bool = False
) -> bool:
    """
    验证输入数据的有效性
    
    Args:
        data: 要验证的数据
        expected_type: 期望的数据类型
        min_value: 最小值（如果适用）
        max_value: 最大值（如果适用）
        allow_none: 是否允许None值
        
    Returns:
        验证是否通过
        
    Raises:
        ValueError: 当验证失败时抛出
    """
    if data is None:
        if allow_none:
            return True
        else:
            raise ValueError("数据不能为None")
    
    if not isinstance(data, expected_type):
        raise ValueError(f"期望类型 {expected_type.__name__}，实际类型 {type(data).__name__}")
    
    # 数值类型的最小值/最大值检查
    if isinstance(data, (int, float)) and expected_type in (int, float):
        if min_value is not None and data < min_value:
            raise ValueError(f"值 {data} 小于最小值 {min_value}")
        if max_value is not None and data > max_value:
            raise ValueError(f"值 {data} 大于最大值 {max_value}")
    
    return True


def format_output(
    data: Any,
    format_type: str = "json",
    precision: int = 4,
    indent: int = 2
) -> str:
    """
    格式化输出数据
    
    Args:
        data: 要格式化的数据
        format_type: 输出格式（json, csv, table）
        precision: 数值精度
        indent: JSON缩进
        
    Returns:
        格式化后的字符串
    """
    if format_type == "json":
        # 处理numpy数组
        if isinstance(data, np.ndarray):
            data = data.tolist()
        elif isinstance(data, pd.DataFrame):
            data = data.to_dict()
        elif isinstance(data, pd.Series):
            data = data.to_dict()
        
        return json.dumps(data, indent=indent, ensure_ascii=False, default=str)
    
    elif format_type == "csv":
        if isinstance(data, pd.DataFrame):
            return data.to_csv(index=False)
        elif isinstance(data, list) and len(data) > 0:
            df = pd.DataFrame(data)
            return df.to_csv(index=False)
        else:
            raise ValueError("CSV格式需要DataFrame或字典列表")
    
    else:
        raise ValueError(f"不支持的格式类型: {format_type}")


def performance_timer(func: Callable) -> Callable:
    """
    性能计时装饰器
    
    Args:
        func: 要计时的函数
        
    Returns:
        装饰后的函数
    """
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        
        execution_time = end_time - start_time
        print(f"函数 {func.__name__} 执行时间: {execution_time:.4f} 秒")
        
        return result
    
    return wrapper


def data_loader(
    file_path: Union[str, Path],
    file_type: Optional[str] = None
) -> Union[pd.DataFrame, np.ndarray, Dict, List]:
    """
    通用数据加载器
    
    Args:
        file_path: 文件路径
        file_type: 文件类型（可选，会自动推断）
        
    Returns:
        加载的数据
    """
    file_path = Path(file_path)
    
    if not file_path.exists():
        raise FileNotFoundError(f"文件不存在: {file_path}")
    
    # 自动推断文件类型
    if file_type is None:
        file_type = file_path.suffix.lower()
    
    try:
        if file_type in ['.csv', 'csv']:
            return pd.read_csv(file_path)
        
        elif file_type in ['.json', 'json']:
            with open(file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        
        elif file_type in ['.pkl', '.pickle', 'pkl', 'pickle']:
            with open(file_path, 'rb') as f:
                return pickle.load(f)
        
        elif file_type in ['.npy', 'npy']:
            return np.load(file_path)
        
        else:
            raise ValueError(f"不支持的文件类型: {file_type}")
    
    except Exception as e:
        raise RuntimeError(f"加载文件 {file_path} 时出错: {str(e)}")


def result_saver(
    data: Any,
    file_path: Union[str, Path],
    file_type: Optional[str] = None,
    **kwargs
) -> None:
    """
    通用结果保存器
    
    Args:
        data: 要保存的数据
        file_path: 保存路径
        file_type: 文件类型（可选，会自动推断）
        **kwargs: 传递给保存函数的额外参数
    """
    file_path = Path(file_path)
    
    # 确保目录存在
    file_path.parent.mkdir(parents=True, exist_ok=True)
    
    # 自动推断文件类型
    if file_type is None:
        file_type = file_path.suffix.lower()
    
    try:
        if file_type in ['.csv', 'csv']:
            if isinstance(data, pd.DataFrame):
                data.to_csv(file_path, index=False, **kwargs)
            else:
                pd.DataFrame(data).to_csv(file_path, index=False, **kwargs)
        
        elif file_type in ['.json', 'json']:
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False, **kwargs)
        
        elif file_type in ['.pkl', '.pickle', 'pkl', 'pickle']:
            with open(file_path, 'wb') as f:
                pickle.dump(data, f, **kwargs)
        
        elif file_type in ['.npy', 'npy']:
            np.save(file_path, data, **kwargs)
        
        else:
            raise ValueError(f"不支持的文件类型: {file_type}")
        
        print(f"数据已保存到: {file_path}")
    
    except Exception as e:
        raise RuntimeError(f"保存文件 {file_path} 时出错: {str(e)}")


def create_sample_data(
    n_samples: int = 100,
    n_features: int = 3,
    random_state: int = 42
) -> Tuple[np.ndarray, np.ndarray]:
    """
    创建示例数据用于测试
    
    Args:
        n_samples: 样本数量
        n_features: 特征数量
        random_state: 随机种子
        
    Returns:
        特征矩阵和目标变量
    """
    np.random.seed(random_state)
    
    # 生成特征
    X = np.random.randn(n_samples, n_features)
    
    # 生成目标变量（线性关系 + 噪声）
    coefficients = np.random.randn(n_features)
    y = X @ coefficients + np.random.normal(0, 0.1, n_samples)
    
    return X, y


def print_summary_stats(data: Union[np.ndarray, pd.DataFrame, pd.Series]) -> None:
    """
    打印数据摘要统计信息
    
    Args:
        data: 要分析的数据
    """
    if isinstance(data, pd.DataFrame):
        print("数据摘要统计:")
        print(f"形状: {data.shape}")
        print(f"列名: {list(data.columns)}")
        print("\n数值列统计:")
        print(data.describe())
        print(f"\n缺失值统计:")
        print(data.isnull().sum())
    
    elif isinstance(data, pd.Series):
        print("数据摘要统计:")
        print(f"样本数量: {len(data)}")
        print(f"均值: {data.mean():.4f}")
        print(f"标准差: {data.std():.4f}")
        print(f"最小值: {data.min():.4f}")
        print(f"最大值: {data.max():.4f}")
        print(f"中位数: {data.median():.4f}")
        print(f"缺失值数量: {data.isnull().sum()}")
    
    else:  # numpy array
        data = np.array(data)
        print("数据摘要统计:")
        print(f"形状: {data.shape}")
        print(f"数据类型: {data.dtype}")
        print(f"均值: {np.mean(data):.4f}")
        print(f"标准差: {np.std(data):.4f}")
        print(f"最小值: {np.min(data):.4f}")
        print(f"最大值: {np.max(data):.4f}")
        print(f"中位数: {np.median(data):.4f}")
        print(f"缺失值数量: {np.isnan(data).sum()}") 