"""
工具函数测试

测试辅助函数的正确性。
"""

import pytest
import numpy as np
import pandas as pd
import tempfile
import os
from pathlib import Path
from pkg_pyproject_template.utils.helpers import (
    validate_input,
    format_output,
    performance_timer,
    data_loader,
    result_saver,
    create_sample_data,
    print_summary_stats,
)


class TestValidateInput:
    """测试输入验证函数"""
    
    def test_basic_validation(self):
        """测试基本验证"""
        # 测试类型验证
        assert validate_input(5, int) is True
        assert validate_input(3.14, float) is True
        assert validate_input("hello", str) is True
        
        # 测试类型错误
        with pytest.raises(ValueError):
            validate_input(5, str)
        
        with pytest.raises(ValueError):
            validate_input(3.14, int)
    
    def test_none_handling(self):
        """测试None值处理"""
        # 允许None
        assert validate_input(None, int, allow_none=True) is True
        
        # 不允许None
        with pytest.raises(ValueError):
            validate_input(None, int, allow_none=False)
    
    def test_range_validation(self):
        """测试范围验证"""
        # 测试最小值
        assert validate_input(5, int, min_value=0) is True
        with pytest.raises(ValueError):
            validate_input(-1, int, min_value=0)
        
        # 测试最大值
        assert validate_input(5, int, max_value=10) is True
        with pytest.raises(ValueError):
            validate_input(15, int, max_value=10)
        
        # 测试范围
        assert validate_input(5, int, min_value=0, max_value=10) is True
        with pytest.raises(ValueError):
            validate_input(15, int, min_value=0, max_value=10)


class TestFormatOutput:
    """测试输出格式化函数"""
    
    def test_json_format(self):
        """测试JSON格式"""
        data = {"name": "test", "value": 3.14}
        result = format_output(data, "json")
        assert "name" in result
        assert "test" in result
        assert "3.14" in result
        
        # 测试numpy数组
        arr = np.array([1, 2, 3])
        result = format_output(arr, "json")
        assert "[1, 2, 3]" in result
        
        # 测试DataFrame
        df = pd.DataFrame({"a": [1, 2], "b": [3, 4]})
        result = format_output(df, "json")
        assert "a" in result
        assert "b" in result
    
    def test_csv_format(self):
        """测试CSV格式"""
        df = pd.DataFrame({"a": [1, 2], "b": [3, 4]})
        result = format_output(df, "csv")
        assert "a,b" in result
        assert "1,3" in result
        assert "2,4" in result
        
        # 测试字典列表
        data = [{"a": 1, "b": 3}, {"a": 2, "b": 4}]
        result = format_output(data, "csv")
        assert "a,b" in result
    
    def test_invalid_format(self):
        """测试无效格式"""
        with pytest.raises(ValueError):
            format_output({"test": "data"}, "invalid_format")


class TestPerformanceTimer:
    """测试性能计时装饰器"""
    
    def test_timer_decorator(self):
        """测试计时装饰器"""
        @performance_timer
        def test_function():
            import time
            time.sleep(0.1)
            return "test"
        
        result = test_function()
        assert result == "test"


class TestDataLoader:
    """测试数据加载器"""
    
    def test_csv_loading(self):
        """测试CSV文件加载"""
        # 创建临时CSV文件
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            f.write("a,b,c\n1,2,3\n4,5,6")
            temp_file = f.name
        
        try:
            data = data_loader(temp_file)
            assert isinstance(data, pd.DataFrame)
            assert data.shape == (2, 3)
            assert list(data.columns) == ['a', 'b', 'c']
        finally:
            os.unlink(temp_file)
    
    def test_json_loading(self):
        """测试JSON文件加载"""
        # 创建临时JSON文件
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            f.write('{"name": "test", "value": 123}')
            temp_file = f.name
        
        try:
            data = data_loader(temp_file)
            assert isinstance(data, dict)
            assert data["name"] == "test"
            assert data["value"] == 123
        finally:
            os.unlink(temp_file)
    
    def test_npy_loading(self):
        """测试NPY文件加载"""
        # 创建临时NPY文件
        arr = np.array([[1, 2, 3], [4, 5, 6]])
        with tempfile.NamedTemporaryFile(suffix='.npy', delete=False) as f:
            np.save(f.name, arr)
            temp_file = f.name
        
        try:
            data = data_loader(temp_file)
            assert isinstance(data, np.ndarray)
            assert data.shape == (2, 3)
            assert np.array_equal(data, arr)
        finally:
            os.unlink(temp_file)
    
    def test_file_not_found(self):
        """测试文件不存在"""
        with pytest.raises(FileNotFoundError):
            data_loader("nonexistent_file.csv")
    
    def test_unsupported_format(self):
        """测试不支持的文件格式"""
        with tempfile.NamedTemporaryFile(suffix='.txt', delete=False) as f:
            f.write(b"test data")
            temp_file = f.name
        
        try:
            with pytest.raises(ValueError):
                data_loader(temp_file)
        finally:
            os.unlink(temp_file)


class TestResultSaver:
    """测试结果保存器"""
    
    def test_csv_saving(self):
        """测试CSV文件保存"""
        df = pd.DataFrame({"a": [1, 2], "b": [3, 4]})
        
        with tempfile.NamedTemporaryFile(suffix='.csv', delete=False) as f:
            temp_file = f.name
        
        try:
            result_saver(df, temp_file)
            # 验证文件被创建
            assert os.path.exists(temp_file)
            
            # 验证内容
            loaded_data = data_loader(temp_file)
            assert isinstance(loaded_data, pd.DataFrame)
            assert loaded_data.shape == (2, 2)
        finally:
            os.unlink(temp_file)
    
    def test_json_saving(self):
        """测试JSON文件保存"""
        data = {"name": "test", "values": [1, 2, 3]}
        
        with tempfile.NamedTemporaryFile(suffix='.json', delete=False) as f:
            temp_file = f.name
        
        try:
            result_saver(data, temp_file)
            # 验证文件被创建
            assert os.path.exists(temp_file)
            
            # 验证内容
            loaded_data = data_loader(temp_file)
            assert loaded_data["name"] == "test"
            assert loaded_data["values"] == [1, 2, 3]
        finally:
            os.unlink(temp_file)
    
    def test_npy_saving(self):
        """测试NPY文件保存"""
        arr = np.array([[1, 2, 3], [4, 5, 6]])
        
        with tempfile.NamedTemporaryFile(suffix='.npy', delete=False) as f:
            temp_file = f.name
        
        try:
            result_saver(arr, temp_file)
            # 验证文件被创建
            assert os.path.exists(temp_file)
            
            # 验证内容
            loaded_data = data_loader(temp_file)
            assert isinstance(loaded_data, np.ndarray)
            assert np.array_equal(loaded_data, arr)
        finally:
            os.unlink(temp_file)
    
    def test_directory_creation(self):
        """测试目录创建"""
        data = {"test": "data"}
        
        with tempfile.TemporaryDirectory() as temp_dir:
            nested_path = Path(temp_dir) / "nested" / "deep" / "file.json"
            result_saver(data, nested_path)
            
            # 验证目录和文件被创建
            assert nested_path.exists()
            assert nested_path.parent.exists()


class TestCreateSampleData:
    """测试示例数据生成"""
    
    def test_basic_data_creation(self):
        """测试基本数据生成"""
        X, y = create_sample_data(n_samples=50, n_features=3, random_state=42)
        
        assert isinstance(X, np.ndarray)
        assert isinstance(y, np.ndarray)
        assert X.shape == (50, 3)
        assert y.shape == (50,)
        
        # 测试随机种子的一致性
        X2, y2 = create_sample_data(n_samples=50, n_features=3, random_state=42)
        assert np.array_equal(X, X2)
        assert np.array_equal(y, y2)
    
    def test_different_parameters(self):
        """测试不同参数"""
        X, y = create_sample_data(n_samples=100, n_features=5, random_state=123)
        
        assert X.shape == (100, 5)
        assert y.shape == (100,)


class TestPrintSummaryStats:
    """测试统计摘要打印"""
    
    def test_dataframe_summary(self, capsys):
        """测试DataFrame摘要"""
        df = pd.DataFrame({
            "a": [1, 2, 3, 4, 5],
            "b": [1.1, 2.2, 3.3, 4.4, 5.5]
        })
        
        print_summary_stats(df)
        captured = capsys.readouterr()
        
        assert "数据摘要统计" in captured.out
        assert "形状: (5, 2)" in captured.out
        assert "列名: ['a', 'b']" in captured.out
    
    def test_series_summary(self, capsys):
        """测试Series摘要"""
        series = pd.Series([1, 2, 3, 4, 5])
        
        print_summary_stats(series)
        captured = capsys.readouterr()
        
        assert "数据摘要统计" in captured.out
        assert "样本数量: 5" in captured.out
        assert "均值: 3.0000" in captured.out
    
    def test_numpy_array_summary(self, capsys):
        """测试numpy数组摘要"""
        arr = np.array([1, 2, 3, 4, 5])
        
        print_summary_stats(arr)
        captured = capsys.readouterr()
        
        assert "数据摘要统计" in captured.out
        assert "形状: (5,)" in captured.out
        assert "均值: 3.0000" in captured.out 