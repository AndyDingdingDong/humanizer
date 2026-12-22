# humanizer

`humanizer` 是一个去 AI 味技能，处理三个场景：英文、简体中文和代码。它改的是已经写好的内容，目标是让文字或代码更接近作者自己会交出的样子，同时保住原意、事实和判断强度。

这个仓库是独立编写的技能，不是 [blader/humanizer](https://github.com/blader/humanizer) 的副本。英文场景参考了那个项目和 [pstack 的 unslop](https://github.com/cursor/plugins/blob/main/pstack/skills/unslop/SKILL.md)，中文场景参考了 [qu-ai-wei](https://github.com/LifelongLazyLearner/qu-ai-wei)。代码场景的规则来自本仓库作者自己的代码风格偏好。来源和许可见 [NOTICE.md](./NOTICE.md)。

## 三个场景

| 场景 | 处理什么 | 规则在哪里 |
|---|---|---|
| 英文 | 英文说明、邮件、发布说明和回复 | [references/english.md](./references/english.md) |
| 中文 | 简体中文稿件、通知、复盘和说明 | [references/chinese.md](./references/chinese.md) |
| 代码 | 注释、docstring、命名、冗余和中文绘图脚本 | [references/code.md](./references/code.md) |

技能会先判断场景。用户点名了场景，就按点名的来。繁体中文不在处理范围内。

## 共同约束

- 先检查疑似密码、密钥和 token。发现后停手，不继续改。
- 不改数字、引语、条件、否定和作者原来的判断强度。
- 不补原文没有的事实、经历或结论。
- 原文已经合适时，原样返回。
- 不把改写用于规避 AI 检测，也不协助去掉平台要求的 AI 标识。
- 代码场景只整理风格，不借机改变程序行为。

## 账号级安装

把技能放到用户目录后，本机上的对话都可以使用它。Agents Window 和 Terminal UI 都会读取 `~/.agents/skills/`：

```text
~/.agents/skills/humanizer/
```

只靠技能本身，不能保证每一轮结束前都会自动执行。要在主 agent 提交最终结果前自动审查，还需要用户级 `stop` hook。hook 不能改写已经发出的那条回复，它会再提交一轮，让 agent 按这个技能审查并润色刚才的回复和产物。

用户级 hook 放在：

```text
~/.cursor/hooks.json
~/.cursor/hooks/humanizer-stop.py
```

仓库里的 [hooks/hooks.json](./hooks/hooks.json) 和 [hooks/humanizer-stop.py](./hooks/humanizer-stop.py) 就是这份配置。`stop` hook 只在主 agent 正常完成时触发一次审查；审查那一轮结束后不会再次触发。

## 用法

```text
用 humanizer 把下面这段中文改自然些，保留原意和口吻，只给终稿。
```

```text
用 humanizer 改这段英文，只给终稿。
```

```text
用 humanizer 按我的代码风格整理这个文件。保持行为不变。
```

更多说法见 [examples.md](./examples.md)。执行规则以 [SKILL.md](./SKILL.md) 为准。

## 代码风格从哪里来

代码场景目前收录了这些偏好：

- 公开接口使用 NumPy 风格 docstring，写清功能、入参、返回值和约束。
- 长逻辑段使用中文块注释，说明原因和产出，不复述下一行代码。
- 每个函数只接受一种入参形态，并行序列必须等长同序。
- 命名使用完整单词或中文，去掉无注释缩写、一次性壳变量和未使用参数。
- 绘制中文图时配置 matplotlib 中文字体，并关闭 unicode minus。

如果以后补充新的个人偏好，应直接改 [references/code.md](./references/code.md)。

## 许可

本仓库使用 [MIT License](./LICENSE)。
