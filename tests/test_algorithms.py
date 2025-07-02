"""
算法模块测试

测试核心算法实现的正确性。
"""

import pytest
import numpy as np
import pandas as pd
from pkg_pyproject_template.core.algorithms import (
    quick_sort,
    binary_search,
    k_means_clustering,
    linear_regression,
    fibonacci,
    bubble_sort,
    merge_sort,
)


class TestSortingAlgorithms:
    """测试排序算法"""
    
    def test_quick_sort(self):
        """测试快速排序"""
        # 测试基本排序
        arr = [3, 1, 4, 1, 5, 9, 2, 6]
        result = quick_sort(arr)
        assert result == [1, 1, 2, 3, 4, 5, 6, 9]
        
        # 测试空数组
        assert quick_sort([]) == []
        
        # 测试单元素数组
        assert quick_sort([5]) == [5]
        
        # 测试浮点数
        arr = [3.14, 1.41, 2.71, 0.58]
        result = quick_sort(arr)
        assert result == [0.58, 1.41, 2.71, 3.14]
    
    def test_bubble_sort(self):
        """测试冒泡排序"""
        arr = [64, 34, 25, 12, 22, 11, 90]
        result = bubble_sort(arr)
        assert result == [11, 12, 22, 25, 34, 64, 90]
        
        # 测试空数组
        assert bubble_sort([]) == []
        
        # 测试已排序数组
        arr = [1, 2, 3, 4, 5]
        assert bubble_sort(arr) == [1, 2, 3, 4, 5]
    
    def test_merge_sort(self):
        """测试归并排序"""
        arr = [38, 27, 43, 3, 9, 82, 10]
        result = merge_sort(arr)
        assert result == [3, 9, 10, 27, 38, 43, 82]
        
        # 测试空数组
        assert merge_sort([]) == []
        
        # 测试单元素数组
        assert merge_sort([5]) == [5]


class TestSearchAlgorithms:
    """测试搜索算法"""
    
    def test_binary_search(self):
        """测试二分搜索"""
        arr = [1, 2, 3, 4, 5, 6, 7, 8, 9]
        
        # 测试找到目标
        assert binary_search(arr, 5) == 4
        assert binary_search(arr, 1) == 0
        assert binary_search(arr, 9) == 8
        
        # 测试未找到目标
        assert binary_search(arr, 10) is None
        assert binary_search(arr, 0) is None
        
        # 测试空数组
        assert binary_search([], 5) is None
        
        # 测试浮点数
        arr = [1.1, 2.2, 3.3, 4.4, 5.5]
        assert binary_search(arr, 3.3) == 2


class TestMachineLearningAlgorithms:
    """测试机器学习算法"""
    
    def test_k_means_clustering(self):
        """测试K-means聚类"""
        # 生成测试数据
        np.random.seed(42)
        X = np.random.randn(100, 2)
        
        # 测试聚类
        labels, model = k_means_clustering(X, n_clusters=3)
        
        # 验证结果
        assert len(labels) == 100
        assert len(np.unique(labels)) == 3
        assert model.n_clusters == 3
        assert model.cluster_centers_.shape == (3, 2)
        
        # 测试DataFrame输入
        df = pd.DataFrame(X, columns=['x', 'y'])
        labels_df, model_df = k_means_clustering(df, n_clusters=2)
        assert len(labels_df) == 100
        assert len(np.unique(labels_df)) == 2
    
    def test_linear_regression(self):
        """测试线性回归"""
        # 生成测试数据
        np.random.seed(42)
        X = np.random.randn(100, 3)
        y = 2 * X[:, 0] + 3 * X[:, 1] - 1 * X[:, 2] + np.random.normal(0, 0.1, 100)
        
        # 测试回归
        model, metrics = linear_regression(X, y)
        
        # 验证结果
        assert hasattr(model, 'coef_')
        assert hasattr(model, 'intercept_')
        assert len(model.coef_) == 3
        assert 'r2_score' in metrics
        assert 'mse' in metrics
        assert 'rmse' in metrics
        assert metrics['r2_score'] > 0.9  # 应该有很好的拟合
        
        # 测试DataFrame输入
        df_X = pd.DataFrame(X, columns=['x1', 'x2', 'x3'])
        df_y = pd.Series(y)
        model_df, metrics_df = linear_regression(df_X, df_y)
        assert len(model_df.coef_) == 3


class TestMathematicalAlgorithms:
    """测试数学算法"""
    
    def test_fibonacci(self):
        """测试斐波那契数列"""
        # 测试基本值
        assert fibonacci(0) == 0
        assert fibonacci(1) == 1
        assert fibonacci(2) == 1
        assert fibonacci(3) == 2
        assert fibonacci(4) == 3
        assert fibonacci(5) == 5
        assert fibonacci(6) == 8
        assert fibonacci(10) == 55
        
        # 测试较大值
        assert fibonacci(20) == 6765
        
        # 测试负数
        with pytest.raises(ValueError):
            fibonacci(-1)


class TestEdgeCases:
    """测试边界情况"""
    
    def test_empty_arrays(self):
        """测试空数组"""
        assert quick_sort([]) == []
        assert bubble_sort([]) == []
        assert merge_sort([]) == []
        assert binary_search([], 5) is None
    
    def test_single_element(self):
        """测试单元素数组"""
        assert quick_sort([5]) == [5]
        assert bubble_sort([5]) == [5]
        assert merge_sort([5]) == [5]
        assert binary_search([5], 5) == 0
        assert binary_search([5], 3) is None
    
    def test_duplicate_elements(self):
        """测试重复元素"""
        arr = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]
        sorted_arr = quick_sort(arr)
        assert sorted_arr == [1, 1, 2, 3, 3, 4, 5, 5, 5, 6, 9]
        
        # 测试二分搜索中的重复元素
        arr = [1, 2, 2, 2, 3, 4, 5]
        result = binary_search(arr, 2)
        assert result is not None  # 应该找到其中一个2
        assert arr[result] == 2


class TestPerformance:
    """测试性能"""
    
    def test_sorting_performance(self):
        """测试排序性能"""
        # 生成大数据集
        np.random.seed(42)
        large_arr = np.random.randint(0, 1000, 1000).tolist()
        
        # 测试快速排序
        result_quick = quick_sort(large_arr)
        assert len(result_quick) == 1000
        assert result_quick == sorted(large_arr)
        
        # 测试归并排序
        result_merge = merge_sort(large_arr)
        assert len(result_merge) == 1000
        assert result_merge == sorted(large_arr)
    
    def test_search_performance(self):
        """测试搜索性能"""
        # 生成大数组
        large_arr = list(range(10000))
        
        # 测试二分搜索
        assert binary_search(large_arr, 5000) == 5000
        assert binary_search(large_arr, 9999) == 9999
        assert binary_search(large_arr, 0) == 0
        assert binary_search(large_arr, 10000) is None 