##### ​A1.5.3 Arm 标准浮点输入
和输出值

##### A1.5.3 Arm 标准浮点输入和输出值

Arm 架构提供完整的 IEEE 754 浮点运算支持。在 AArch32 状态下，使用 Advanced SIMD 指令执行的浮点运算仅限于 *Arm 标准浮点运算（Arm standard floating-point operation）*，而无论 <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-55-FPSCR--Floating-Point-Status-and-Control-Register?lang=en#reg_aarch32_fpscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-55-FPSCR--Floating-Point-Status-and-Control-Register?lang=en#reg_aarch32_fpscr">FPSCR</a> 中选择的舍入模式如何。

Arm 标准浮点运算支持以下由 IEEE 754 浮点标准定义的输入格式：

- 零。

- 规格化数。

- 非规格化数在浮点运算之前被清零，参见 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-6-Flushing-denormalized-numbers-to-zero?lang=en#chdbdeij" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-6-Flushing-denormalized-numbers-to-zero?lang=en#chdbdeij">将非规格化数清零</a>。

- NaN。

- 无穷大。

Arm 标准浮点运算支持 IEEE 754 标准定义的就近舍入（roundTiesToEven）舍入模式。

Arm 标准浮点运算支持以下由 IEEE 754 标准定义的输出结果格式：

- 零。

- 规格化数。

- 绝对值小于最小规格化数的结果被清零，参见 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-6-Flushing-denormalized-numbers-to-zero?lang=en#chdbdeij" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-6-Flushing-denormalized-numbers-to-zero?lang=en#chdbdeij">将非规格化数清零</a>。

- 浮点运算中产生的 NaN 始终为默认 NaN，参见 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-7-NaN-handling-and-the-default-NaN?lang=en#babjcbbc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-7-NaN-handling-and-the-default-NaN?lang=en#babjcbbc">默认 NaN</a>。

- 无穷大。

> #### 注
>
> AArch64 Advanced SIMD 浮点运算使用由 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a> 选择的舍入模式来执行。
