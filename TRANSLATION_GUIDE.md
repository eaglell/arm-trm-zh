# 翻译规范（供翻译执行者使用）

## 基本要求

1. **目标**：将 `src/` 下的英文 Markdown 章节翻译为中文，输出到 `zh/` 相同路径。
2. **忠实原文**：不遗漏、不增删技术内容。翻译不确定时保留英文原词并加括号注释。
3. **格式**：保留 Markdown 结构（标题层级、表格、代码块、列表）。

## 术语规则

- 优先查阅仓库根目录 `GLOSSARY.md` 的对照表。
- 寄存器名、指令助记符、系统寄存器字段名、信号名、伪代码 **保留英文原样**（如 `SCTLR_EL1`、`MRS`、`PSTATE.SP`、`LD1RW`、`CLKIN`）。
- 架构术语 IMPLEMENTATION DEFINED / UNDEFINED / UNPREDICTABLE / CONSTRAINED UNPREDICTABLE / MUST / SHOULD / MAY **保留英文**（业界惯例）。
- 首次出现的重要概念用「中文（English）」格式，之后只用中文。
- 示例：异常级别（Exception level, EL）、转换表（translation table）、全局旁视缓冲（TLB）。

## 常见译法参考

| English | 中文 |
|---|---|
| PE (Processing element) | 处理单元（PE） |
| Execution state | 执行状态 |
| Exception level | 异常级别 |
| System register | 系统寄存器 |
| Memory model | 内存模型 |
| Shareability domain | 可共享域 |
| Observability | 可观察性 |
| Translation regime | 转换机制 |
| Granule Protection Table | 粒度保护表（GPT） |
| Self-hosted debug | 自托管调试 |
| External debug | 外部调试 |
| Halting debug event | 停机调试事件 |
| Watchpoint / Breakpoint | 观察点 / 断点 |
| Trace source/sink | 跟踪源/汇 |
| Barrier | 屏障 |
| Bitfield | 位域 |
| Encoding | 编码 |
| Decoding | 解码 |
| Operand | 操作数 |
| Pseudocode | 伪代码 |
| Instruction set | 指令集 |

## 格式细节

- 表格中的 `0b1101`、`0x1F`、`63:52`、`RES0`、`RES1` 等保持原样。
- 交叉引用（如 "See D8.17"）保留原编号："另见 D8.17"。
- 图注 "Figure D8-2" 译为 "图 D8-2"。
- 代码块（pseudocode、ASL）**整块不翻译**。
- HTML 中残留的 `<img src="https://documentation-service.arm.com/static/...">` 图片链接保留原样。

## 输出

- 文件写到 `zh/` 下与 `src/` 相同的相对路径（目录要创建）。
- 文件开头的第一行标题 `# N.N 英文原名` 译为 `# N.N 中文译名`，保留节号。
