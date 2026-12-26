# Arm 架构参考手册（A-profile）中文翻译

本仓库包含 **Arm® Architecture Reference Manual for A-profile architecture**（ARM DDI 0487）的中文翻译。

- 原文版本：**N.a**（Arm 官方最新版，非机密）
- 原文来源：<https://developer.arm.com/documentation/ddi0487/latest>
- 译文目录：[`zh/`](zh/)（与 [`src/`](src/) 中的英文原文逐章对应）

## 目录结构

```
├── README.md          # 本文件
├── GLOSSARY.md        # 中英术语对照表（翻译时持续更新）
├── PROGRESS.md        # 翻译进度追踪
├── src/               # 英文原文（由 PDF 按章节自动切分）
│   └── <part>/<chapter>.md
├── zh/                # 中文译文（与 src/ 同构）
│   └── <part>/<chapter>.md
├── scripts/           # 提取与辅助脚本
└── downloads/         # 原始 PDF
```

## 翻译约定

1. **寄存器名、指令助记符、系统寄存器字段名保留英文原文**（如 `SCTLR_EL1`、`MRS`、`PSTATE.SP`）。
2. 首次出现的重要术语采用「中文（英文）」格式，例如：异常级别（Exception level, EL）。
3. 伪代码、代码块、内存映射表 **不翻译**，仅翻译其注释和说明文字。
4. 图表编号格式保留（Figure C1-2 → 图 C1-2），交叉引用保留原编号。
5. 长度单位、十六进制、位域表示法（如 `63:52`）保持原样。
6. 术语以 [GLOSSARY.md](GLOSSARY.md) 为准，未收录术语首次出现时加入。

## 免责声明

本翻译由社区驱动，仅供参考，不构成 Arm 官方文档。如与英文原文有任何出入，以 ARM 官方发布的英文原版为准。Arm®、Cortex® 为 Arm Limited（或其关联公司）的注册商标。原文版权归 Arm Limited 所有，原文许可以 ARM 官方发布条款为准。

## 贡献

- 翻译工具链与自动化：`scripts/`
- 如发现翻译错误，欢迎提 Issue 或 PR。
