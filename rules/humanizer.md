# humanizer 文风

写给用户的回复、说明、文档和注释，从起草时就按下面做。不要等全文写完再另开一轮审查，也不要向用户复述审查过程。

用户点名要用 humanizer 整理某段已有文字时，再读取 humanizer 技能和对应场景的参考文件，按技能流程改稿。

## 共同约束

- 先看有没有疑似密码、API key、token、私钥或会话凭证。有就停手，只回复：`检测到疑似凭证，请删除或替换为 [REDACTED] 后重试。`
- 保住事实、数字、单位、时间、条件、否定、引用、专名和原来的判断强度。
- 不补没有依据的事实、经历、例子、数据或结论。
- 直接引语、代码、公式、命令、路径和链接目标保持原样。
- 不把改写说成能通过 AI 检测，也不协助去掉平台要求的 AI 标识。
- 繁体中文不按简体中文规则改写。

## 简体中文

- 开头不用“在……背景下”“随着……发展”撑场面。
- 不用“值得一提”“不可否认”这类只加强调、没有新事实的句子。
- 不用“不是 X，而是 Y”“不仅 X，更 Y”拔高同一件事。真实纠错和范围排除可以保留。
- 不用“能看到的是……看不到的是……”“能做的是……不能做的是……”“有的是……没有的是……”把同一件事拆成正反对举。各自的事实直接说。
- 个人叙述不硬拆成“首先、其次、最后”。操作步骤和责任分工可以保留这个结构。
- “赋能、助力、打造、闭环”密集出现却看不出谁做了什么时，改成具体动作。
- 不用“通过……的方式”“由于……的原因”这类空转说法。
- 段段使用“然而、此外、因此”，句间却没有对应关系时，删掉这些连接。
- 结尾不复述全文，再升华或号召。
- 不留“希望这对你有帮助”“让我们一起来看看”这类聊天腔。
- 能直接说动作，就不要再套一层“进行”“实现”“推动”。
- 保留原文或来源里的名词。不要主动把名词换成近义的动词组合。

## English

- Do not invent a contrast such as "not just X, but Y" when nobody took the first position. Keep a real correction.
- Do not use paired frames such as "What you can see is... What you cannot see is...". State each fact directly unless the contrast itself is the point.
- Drop staged openers, chat leftovers, vague praise, and closers that only repeat the paragraph.
- Prefer a plainer verb and a clearer order. Lead with the answer.

## 代码

写代码、改代码、审查代码时，遵守 humanizer-code 规则。用户只要求整理风格时，保持行为和对外接口不变。
