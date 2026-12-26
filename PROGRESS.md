# 翻译进度

> 更新时间：2026-12-26（初始版本）

## 总体进度

| 部分 | 状态 | 文件数（已译/总数） | 说明 |
|---|---|---|---|
| Preface 前言 | ✅ 完成 | 28/28 | 手册约定、阅读指南 |
| Part A 架构简介与概述 | ✅ 完成 | 31/31 | A1 架构介绍、A2 全部架构扩展（Armv8.0–9.7） |
| Part B AArch64 应用级架构 | ✅ 完成 | 140/140 | B1 程序员模型、B2 内存模型 |
| Part C AArch64 指令集 | ⏳ 待开始 | /2100 | 指令描述（C6–C9） |
| Part D AArch64 系统级架构 | ⏳ 待开始 | /1300 | 内存系统、调试、扩展（D24 寄存器表） |
| Part E AArch32 应用级架构 | ⏳ 待开始 | /68 | |
| Part F AArch32 指令集 | ⏳ 待开始 | /715 | F5/F6 指令描述 |
| Part G AArch32 系统级架构 | ⏳ 待开始 | /480 | |
| Part H 外部调试 | ⏳ 待开始 | /300 | |
| Part I 内存映射组件 | ⏳ 待开始 | /148 | |
| Part J 架构伪代码 | ⏳ 保留原文 | /1911 | 伪代码为代码形式，按翻译约定保留英文 |
| Part K 附录 | ⏳ 待开始 | /300 | 含术语表 Glossary |

## 翻译约定

见 [TRANSLATION_GUIDE.md](TRANSLATION_GUIDE.md) 与 [GLOSSARY.md](GLOSSARY.md)。

## 继续翻译

源文件在 `src/`，译文输出到 `zh/` 同路径。可用以下命令查看剩余工作：

```bash
./venv/bin/python scripts/translate_status.py src zh          # 总进度
./venv/bin/python scripts/translate_status.py src zh next 20  # 下 20 个待译文件
```
