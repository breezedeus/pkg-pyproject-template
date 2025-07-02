"""
核心算法实现

包含各种常用的算法实现，如排序、搜索、机器学习算法等。
"""

from typing import List, Tuple, Optional, Union, Any
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import warnings


def quick_sort(arr: List[Union[int, float]]) -> List[Union[int, float]]:
    """
    快速排序算法实现
    
    Args:
        arr: 待排序的数组
        
    Returns:
        排序后的数组
        
    Example:
        >>> quick_sort([3, 1, 4, 1, 5, 9, 2, 6])
        [1, 1, 2, 3, 4, 5, 6, 9]
    """
    if len(arr) <= 1:
        return arr
    
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    
    return quick_sort(left) + middle + quick_sort(right)


def binary_search(arr: List[Union[int, float]], target: Union[int, float]) -> Optional[int]:
    """
    二分搜索算法实现
    
    Args:
        arr: 已排序的数组
        target: 要搜索的目标值
        
    Returns:
        目标值的索引，如果未找到则返回None
        
    Example:
        >>> arr = [1, 2, 3, 4, 5, 6, 7, 8, 9]
        >>> binary_search(arr, 5)
        4
        >>> binary_search(arr, 10)
        None
    """
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return None


def k_means_clustering(
    data: Union[np.ndarray, pd.DataFrame],
    n_clusters: int = 3,
    random_state: int = 42,
    max_iter: int = 300
) -> Tuple[np.ndarray, KMeans]:
    """
    K-means聚类算法
    
    Args:
        data: 输入数据，可以是numpy数组或pandas DataFrame
        n_clusters: 聚类数量
        random_state: 随机种子
        max_iter: 最大迭代次数
        
    Returns:
        聚类标签和训练好的KMeans模型
        
    Example:
        >>> import numpy as np
        >>> data = np.random.rand(100, 2)
        >>> labels, model = k_means_clustering(data, n_clusters=3)
        >>> print(f"聚类数量: {len(np.unique(labels))}")
        聚类数量: 3
    """
    if isinstance(data, pd.DataFrame):
        data = data.values
    
    if data.ndim == 1:
        data = data.reshape(-1, 1)
    
    kmeans = KMeans(
        n_clusters=n_clusters,
        random_state=random_state,
        max_iter=max_iter,
        n_init=10
    )
    
    labels = kmeans.fit_predict(data)
    
    return labels, kmeans


def linear_regression(
    X: Union[np.ndarray, pd.DataFrame],
    y: Union[np.ndarray, pd.Series],
    test_size: float = 0.2,
    random_state: int = 42
) -> Tuple[LinearRegression, dict]:
    """
    线性回归算法
    
    Args:
        X: 特征矩阵
        y: 目标变量
        test_size: 测试集比例
        random_state: 随机种子
        
    Returns:
        训练好的线性回归模型和评估指标
        
    Example:
        >>> import numpy as np
        >>> X = np.random.rand(100, 2)
        >>> y = 2 * X[:, 0] + 3 * X[:, 1] + np.random.normal(0, 0.1, 100)
        >>> model, metrics = linear_regression(X, y)
        >>> print(f"R² 分数: {metrics['r2_score']:.4f}")
        R² 分数: 0.9999
    """
    from sklearn.model_selection import train_test_split
    
    if isinstance(X, pd.DataFrame):
        X = X.values
    if isinstance(y, pd.Series):
        y = y.values
    
    # 分割训练集和测试集
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state
    )
    
    # 训练模型
    model = LinearRegression()
    model.fit(X_train, y_train)
    
    # 预测
    y_pred = model.predict(X_test)
    
    # 计算评估指标
    mse = mean_squared_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)
    
    metrics = {
        "mse": mse,
        "rmse": np.sqrt(mse),
        "r2_score": r2,
        "coefficients": model.coef_,
        "intercept": model.intercept_,
    }
    
    return model, metrics


def fibonacci(n: int) -> int:
    """
    计算斐波那契数列的第n项
    
    Args:
        n: 要计算的项数（从0开始）
        
    Returns:
        斐波那契数列的第n项
        
    Example:
        >>> fibonacci(10)
        55
        >>> fibonacci(20)
        6765
    """
    if n < 0:
        raise ValueError("n必须是非负整数")
    if n <= 1:
        return n
    
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    
    return b


def bubble_sort(arr: List[Union[int, float]]) -> List[Union[int, float]]:
    """
    冒泡排序算法实现
    
    Args:
        arr: 待排序的数组
        
    Returns:
        排序后的数组
        
    Example:
        >>> bubble_sort([64, 34, 25, 12, 22, 11, 90])
        [11, 12, 22, 25, 34, 64, 90]
    """
    arr = arr.copy()
    n = len(arr)
    
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        
        if not swapped:
            break
    
    return arr


def merge_sort(arr: List[Union[int, float]]) -> List[Union[int, float]]:
    """
    归并排序算法实现
    
    Args:
        arr: 待排序的数组
        
    Returns:
        排序后的数组
        
    Example:
        >>> merge_sort([38, 27, 43, 3, 9, 82, 10])
        [3, 9, 10, 27, 38, 43, 82]
    """
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    return _merge(left, right)


def _merge(left: List[Union[int, float]], right: List[Union[int, float]]) -> List[Union[int, float]]:
    """归并排序的合并函数"""
    result = []
    i = j = 0
    
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    result.extend(left[i:])
    result.extend(right[j:])
    
    return result 