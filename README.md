# Python Examples

这是一个 Python 示例项目，包含了各种 Python 特性的测试和示例。

## 测试配置

项目已配置好 pytest 测试框架，VSCode/Cursor 可以自动检测和运行测试。

### 测试文件命名规则
- 测试文件必须以 `test_` 开头
- 测试函数必须以 `test_` 开头
- 测试类必须以 `Test` 开头

### 运行测试

#### 在终端中运行
```bash
# 激活虚拟环境
source .venv/bin/activate

# 运行所有测试
python -m pytest

# 运行特定测试文件
python -m pytest test_args.py

# 运行特定测试函数
python -m pytest test_args.py::test_kwargs
```

#### 在 VSCode/Cursor 中运行
1. 打开测试文件
2. 在测试函数旁边会显示 "Run Test" 和 "Debug Test" 按钮
3. 点击按钮即可运行或调试测试
4. 也可以在测试资源管理器中查看所有测试

### 调试测试
1. 在 VSCode/Cursor 中按 `F5` 或使用调试面板
2. 选择 "Python: Debug Tests" 来调试当前文件的测试
3. 选择 "Python: Run All Tests" 来运行所有测试

## 项目结构
```
python-examples/
├── test_args.py          # 参数测试示例
├── test_optional.py      # 可选类型测试示例
├── class_and_obj/        # 类和对象相关测试
└── .vscode/             # VSCode/Cursor 配置
    ├── settings.json    # 测试发现配置
    └── launch.json      # 调试配置
```

## 依赖管理
项目使用 `uv` 进行依赖管理：
- `pyproject.toml` - 项目配置和依赖
- `requirements.txt` - 依赖列表
- `.venv/` - 虚拟环境
