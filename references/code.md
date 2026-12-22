# 代码场景

只在 `SKILL.md` 选定代码场景后使用。这里的规则来自本仓库作者自己的代码风格偏好。整理代码时先守这些偏好，再去掉明显的 AI 腔注释和冗余。

代码场景不改变程序行为，不补功能，不重写架构。用户只要求整理风格时，也不要顺手做无关重构。

## 注释和 docstring

- 公开的模块、类和函数要有 docstring。首行用一句话说明做什么、产出什么。
- 多行 docstring 采用 NumPy 分段：Parameters、Returns，必要时再写 Notes 和 Examples。
- 参数说明要写清形状、键、顺序和单位。不要只把函数名换个说法再写一遍。
- 相对独立的长逻辑段，用中文块注释说明为什么这样做、这一段产出什么。
- 注释写原因和效果，不复述下一行代码。
- 非显然的取整、缩放、约束和近似，写在块注释顶部或 Notes 里。
- 重构时不要擅自删薄原有 docstring。
- 补全 type hints。口径以 docstring 和 Notes 为准，不要和注解重复堆砌同一段话。

内部函数 `_foo` 可以写短一些。多步算法仍应有摘要，以及 Parameters 和 Returns。

## 函数边界

- 每个函数只约定一种入参形态。格式写在 docstring 里，并与 type hints 一致。
- 调用方在边界处转换类型。被调函数不做多种类型的兜底。
- 并行序列必须等长、同序。长度不符时 `raise ValueError`，不要静默补默认值。
- 去掉只用一次的壳变量、未使用参数和无意义的中间名。
- 命名使用完整英文单词或中文。不留没有注释的缩写。领域短名在定义处加注释。

## matplotlib 中文图

绘制含中文标题、轴标签或图例的图时，在首次 `import matplotlib.pyplot` 之后立刻配置中文字体，并关闭 unicode minus，避免负号变成方框。

```python
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.sans-serif": ["Microsoft YaHei", "SimHei", "STHeiti", "Arial Unicode MS"],
    "axes.unicode_minus": False,
    "figure.dpi": 120,
})
```

- Windows 优先 `Microsoft YaHei`。
- 使用 seaborn 时，在 `import seaborn as sns` 之后再执行上述设置。
- 若出现 `Glyph ... missing from font(s) DejaVu Sans`，把本机已安装的中文字体放到 `font.sans-serif` 首位。

## 公式写法

如果整理的是会进入 Cursor 对话的说明，行内公式用 `\(...\)`，块级公式用 `\[...\]` 或 `$$...$$`。不要用单个 `$...$`，以免和金额冲突。

写入 `.md` 或 `.ipynb` 时，仍按该文件原来的公式写法处理。

## 代码里的 AI 腔

在不违反上面偏好的前提下，去掉这些痕迹：

- 注释重复代码已经说清的动作，例如 `# increment i by 1`。
- 每个小步骤前都加一段空泛说明，例如“This function is responsible for handling the data processing pipeline”。
- 为了显得完整而留下的无用包装函数、一次性中间变量和未使用参数。
- 与当前文件风格不一致的装饰性 emoji 注释。

保留解释约束、取舍、单位和“为什么不能改”的注释。用户明确要求保留的注释原样留下。

## 短例子

整理前：

```python
def f(x):
    # This function processes the input data and returns the result.
    tmp = x
    result = tmp * 2
    return result
```

整理后：

```python
def double_value(value):
    """返回输入值的两倍。

    Parameters
    ----------
    value : float
        需要放大的数值。

    Returns
    -------
    float
        `value` 乘以 2 的结果。
    """
    return value * 2
```

这个例子只示范注释、命名和冗余清理。真实改动仍须保持原函数的行为和对外接口；如果改名会影响调用方，就保留原名，只整理注释和函数内部。
