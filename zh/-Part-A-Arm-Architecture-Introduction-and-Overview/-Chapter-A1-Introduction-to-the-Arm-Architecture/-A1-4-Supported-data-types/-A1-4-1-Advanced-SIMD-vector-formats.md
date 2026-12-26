##### ​A1.4.1 Advanced SIMD vector
formats

##### A1.4.1 高级 SIMD 向量格式

在实现了对 SIMD&FP 寄存器堆进行操作的高级 SIMD 指令的实现中，一个寄存器可以保存一个或多个打包（packed）元素，所有元素大小和类型都相同。在 AArch32 状态中，寄存器与数据类型的组合描述一个由元素组成的向量，向量中元素的数量由数据类型的大小和寄存器的大小隐含确定。在 AArch64 状态中，由寄存器、元素数量和元素大小的显式组合描述一个由元素组成的向量。向量被视为一个一维数组，其元素为指令中指定的数据类型。

向量索引的范围是 0 到（元素数量 - 1）。索引 0 指向向量中最低有效位上的元素。

关于 AArch32 状态中高级 SIMD 和浮点寄存器的更多信息，参见<a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-3-Advanced-SIMD-and-floating-point-instructions/-E1-3-1-The-SIMD-and-floating-point-register-file?lang=en#cfiebfgi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-3-Advanced-SIMD-and-floating-point-instructions/-E1-3-1-The-SIMD-and-floating-point-register-file?lang=en#cfiebfgi">SIMD 与浮点寄存器堆</a>。

###### A1.4.1.1 AArch64 状态中的高级 SIMD 向量格式

在 AArch64 状态中，SIMD&FP 寄存器可以表示为 V*n*，其中 *n* 是 0 到 31 之间的值。

SIMD&FP 寄存器为加载、存储和数据处理操作支持以下数据格式：

- 寄存器最低有效位中的单个标量元素。参见<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-2-Registers-in-AArch64-Execution-state?lang=en#beidccbc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-2-Registers-in-AArch64-Execution-state?lang=en#beidccbc">AArch64 执行状态中的寄存器</a>。

- 由字节、半字、字或双字元素组成的 128 位向量。参见<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-1-Advanced-SIMD-vector-formats?lang=en#fig_babhigai" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-1-Advanced-SIMD-vector-formats?lang=en#fig_babhigai">图 A1-1</a>。

- 由字节、半字、字或双字元素组成的 64 位向量。参见<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-1-Advanced-SIMD-vector-formats?lang=en#fig_babhigai" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-1-Advanced-SIMD-vector-formats?lang=en#fig_babhigai">图 A1-1</a>。

对于向量，元素大小在<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-1-Advanced-SIMD-vector-formats?lang=en#tbl_cachajae" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-1-Advanced-SIMD-vector-formats?lang=en#tbl_cachajae">表 A1-1</a>中定义，向量格式描述为：

- 128 位向量：Vn.{2D, 4S, 8H, 16B}。

- 64 位向量：Vn.{1D, 2S, 4H, 8B}。

| 助记符 | 大小    |
|----------|---------|
| `B`      | 8 位  |
| `H`      | 16 位 |
| `S`      | 32 位 |
| `D`      | 64 位 |

表 A1-1 AArch64 状态中的 SIMD 元素

<div id="fig_babhigai" class="documents-fignone">

<div>

<span class="documents-figcap">图 A1-1 AArch64 状态中的 SIMD 向量</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f90?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f90" alt="SIMD vectors in AArch64 state" />

</div>

###### A1.4.1.2 AArch32 状态中的高级 SIMD 向量格式

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-1-Advanced-SIMD-vector-formats?lang=en#tbl_babdgaej" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-1-Advanced-SIMD-vector-formats?lang=en#tbl_babdgaej">表 A1-2</a>给出了可用的格式。每条指令的描述都规定了该指令支持的数据类型。

| 数据类型说明符 | 含义                                             |
|---------------------|-----------------------------------------------------|
| `.<size>`           | 任意 `<size>` 位的元素                        |
| `.F<size>`          | `<size>` 位的浮点数              |
| `.I<size>`          | `<size>` 位的有符号或无符号整数         |
| `.P<size>`          | 次数小于 `<size>` 的 {0, 1} 上的多项式 |
| `.S<size>`          | `<size>` 位的有符号整数                     |
| `.U<size>`          | `<size>` 位的无符号整数                   |

表 A1-2 AArch32 状态中的高级 SIMD 数据类型

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-9-Polynomial-arithmetic-over--0--1-?lang=en#babdgbic" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-9-Polynomial-arithmetic-over--0--1-?lang=en#babdgbic">{0, 1} 上的多项式算术</a>描述了多项式数据类型。

`.F16` 数据类型是由 <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-55-FPSCR--Floating-Point-Status-and-Control-Register?lang=en#reg_aarch32_fpscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-55-FPSCR--Floating-Point-Status-and-Control-Register?lang=en#reg_aarch32_fpscr">FPSCR</a>.AHP 位选择的半精度数据类型，参见<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-3-Half-precision-floating-point-formats?lang=en#bhbcbhfd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-3-Half-precision-floating-point-formats?lang=en#bhbcbhfd">半精度浮点格式</a>。

`.F32` 数据类型是 Arm 标准单精度浮点数据类型，参见<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-4-Single-precision-floating-point-format?lang=en#bgbebhjf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-4-Single-precision-floating-point-format?lang=en#bgbebhjf">单精度浮点格式</a>。

指令定义使用数据类型说明符来定义适用于该操作的数据类型。<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-1-Advanced-SIMD-vector-formats?lang=en#fig_babbcchd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-1-Advanced-SIMD-vector-formats?lang=en#fig_babbcchd">图 A1-2</a>展示了高级 SIMD 数据类型的层次结构。

<div id="fig_babbcchd" class="documents-fignone">

<div>

<span class="documents-figcap">图 A1-2 AArch32 状态中的高级 SIMD 数据类型层次结构</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a837?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a837" alt="Advanced SIMD data type hierarchy in AArch32 state" />

</div>

例如，乘法指令必须区分整数和浮点数据类型。

生成双倍宽度（long，长）结果的整数乘法指令必须将输入数据类型指定为有符号或无符号。但是，某些整数乘法指令使用模运算，因此不必区分有符号和无符号输入。

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-1-Advanced-SIMD-vector-formats?lang=en#fig_babbaeei" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-1-Advanced-SIMD-vector-formats?lang=en#fig_babbaeei">图 A1-3</a>展示了 AArch32 状态中的高级 SIMD 向量。

> #### 注
>
> 在 AArch32 状态中，一对偶数编号和紧随其后的奇数编号的双字寄存器可以拼接起来，当作单个四字寄存器使用。

<div id="fig_babbaeei" class="documents-fignone">

<div>

<span class="documents-figcap">图 A1-3 AArch32 状态中的高级 SIMD 向量</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a803?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a803" alt="Advanced SIMD vectors in AArch32 state" />

</div>

AArch32 通用寄存器支持向量格式，供基础指令集中的 SIMD 指令使用。<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-1-Advanced-SIMD-vector-formats?lang=en#fig_babbejcf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-1-Advanced-SIMD-vector-formats?lang=en#fig_babbejcf">图 A1-4</a>展示了这些格式，也就是说，一个通用寄存器既可以按 2 个半字处理，也可以按 4 个字节处理。

<div id="fig_babbejcf" class="documents-fignone">

<div>

<span class="documents-figcap">图 A1-4 AArch32 状态中的向量格式化</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa61?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa61" alt="Vector formatting in AArch32 state" />

</div>
