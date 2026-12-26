##### ​A1.5.7 NaN 处理与
默认 NaN

##### A1.5.7 NaN 处理与默认 NaN

IEEE 754 标准将 NaN 定义为指数位全为 1 且尾数为非零值的数，并规定 NaN 的符号位没有意义。

Arm 架构还在 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-7-NaN-handling-and-the-default-NaN?lang=en#tbl_cacbahi2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-7-NaN-handling-and-the-default-NaN?lang=en#tbl_cacbahi2">表 A1-8</a> 中额外定义了以下内容：

- 一个符合 IEEE 754 标准的*默认 NaN（default NaN）*。

- 一个 BFloat16 NaN，其遵循 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-6-BFloat16-floating-point-format?lang=en#babidcii" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-6-BFloat16-floating-point-format?lang=en#babidcii">BFloat16 浮点格式</a>中的编码。

- OFP8 NaN，其遵循 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-7-FP8-floating-point-formats?lang=en#fp8_floatingpoint_formats" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-7-FP8-floating-point-formats?lang=en#fp8_floatingpoint_formats">FP8 浮点格式</a>中的编码。

<!-- -->

对于由发信号 NaN（signaling NaN）操作数得到的静默 NaN（quiet NaN）输出，其小数部分的最高有效位被置为 1。

禁止处理单元（PE）在浮点计算不涉及 NaN 输入的情况下，生成其值与非 NaN 输入值强相关的 NaN 作为该计算的推测性结果。

###### A1.5.7.1 默认 NaN

默认 NaN 按 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-7-NaN-handling-and-the-default-NaN?lang=en#tbl_cacbahi2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-7-NaN-handling-and-the-default-NaN?lang=en#tbl_cacbahi2">表 A1-8</a> 所述进行编码。

<div>

<table id="tbl_cacbahi2">
<caption>表 A1-8 默认 NaN 编码</caption>
<thead>
<tr class="header">
<th></th>
<th><p>半精度、</p>
<p>IEEE 格式</p></th>
<th>单精度</th>
<th>双精度</th>
<th>BFloat16</th>
<th>OFP8 E4M3</th>
<th>OFP8 E5M2</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a>.AH == 0 时的符号位</td>
<td>0</td>
<td>0</td>
<td>0</td>
<td>0</td>
<td>0</td>
<td>0</td>
</tr>
<tr class="even">
<td><a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a>.AH == 1 时的符号位</td>
<td>1</td>
<td>1</td>
<td>1</td>
<td>1</td>
<td>1</td>
<td>1</td>
</tr>
<tr class="odd">
<td>指数</td>
<td><code>0x1F</code></td>
<td><code>0xFF</code></td>
<td><code>0x7FF</code></td>
<td><code>0xFF</code></td>
<td><code>0xF</code></td>
<td><code>0x1F</code></td>
</tr>
<tr class="even">
<td>小数部分</td>
<td><p>Bit[9] == <code>'1'</code>,</p>
<p>bits[8:0] == 0</p></td>
<td><p>Bit[22] == <code>'1'</code>,</p>
<p>bits[21:0] == 0</p></td>
<td><p>Bit[51] == <code>'1'</code>,</p>
<p>bits[50:0] == 0</p></td>
<td><p>Bit[6] == <code>'1'</code>,</p>
<p>bits[5:0] == 0</p></td>
<td>Bits[2:0] == <code>'111'</code></td>
<td><p>Bit[1] == <code>'1'</code>,</p>
<p>bit[0] == <code>'0'</code></p></td>
</tr>
</tbody>
</table>

表 A1-8 默认 NaN 编码

</div>

当 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a>.DN == 1 时，若浮点运算的任一输入为 NaN，则输出为默认 NaN，除非该指令为以下指令之一：

- `FABS`、`FNEG`、`FMAX*`、`FMIN*`、`BFMAX*` 或 `BFMIN*`。对于这些指令，其默认 NaN 行为请参见各自的指令描述。

<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-2-Loads-and-stores/-C3-2-17-Atomic-instructions?lang=en#atomic_fp_mem_ops" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-2-Loads-and-stores/-C3-2-17-Atomic-instructions?lang=en#atomic_fp_mem_ops">原子浮点内存操作</a>中定义的原子浮点内存指令仅生成默认 NaN 值，如同 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a>.DN == 1。

因某个输入为 NaN 以外的原因而检测到无效操作（Invalid Operation）条件的浮点指令，产生默认 NaN 作为结果。

###### A1.5.7.2 NaN 处理

IEEE 754 标准未规定使用哪个输入 NaN 作为输出 NaN。因此，凡 Arm 架构规定了使用哪个输入 NaN 之处，均是对 IEEE 754 标准要求的补充。

视运算而定，派生的静默 NaN 输出的精确值与其源相比，可能符号和小数位均不同。详情参见各指令描述。

###### A1.5.7.3 NaN 传播

以下指令的 NaN 传播规则：

- 对于 BFDOT 和 BFMMLA，参见 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-11-BFloat16-behaviors-for-instructions-that-calculate-sum-of-products?lang=en#babjjeica4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-11-BFloat16-behaviors-for-instructions-that-calculate-sum-of-products?lang=en#babjjeica4">计算乘积和的指令的 BFloat16 行为</a>。

- 对于 FP8 指令，参见 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-5-Summary-of-FP8-instruction-behaviors?lang=en#fp8_instruction_behaviors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-5-Summary-of-FP8-instruction-behaviors?lang=en#fp8_instruction_behaviors">FP8 指令行为汇总</a>。

否则，行为如本节所述。

若输出 NaN 派生自某个操作数之一，则输入 NaN 如何传播到输出取决于指令和操作数数量。

若输出 NaN 派生自输入 NaN，且输出格式的大小与输入格式相同，则以下各项均适用：

- 若输入 NaN 为静默 NaN，则输出 NaN 由该输入 NaN 派生。

- 若输入 NaN 为发信号 NaN，则输出 NaN 按如下方式派生：

  - 若该指令对发信号 NaN 的处理检测到无效操作条件，则输出 NaN 由该输入 NaN 的静默化版本派生。

  - 若该指令对发信号 NaN 的处理未检测到无效操作条件，则输出 NaN 由该输入 NaN 派生。

若输出 NaN 派生自输入 NaN，且输出格式的大小大于输入格式，则以下各项均适用：

- 若输入 NaN 为静默 NaN，则输出 NaN 与该输入 NaN 相同，只是尾数在低位零扩展以适应输出格式，且指数字段置为全 1。

- 若输入 NaN 为发信号 NaN，则输出 NaN 为该输入 NaN 的静默化版本，只是尾数在低位零扩展，且指数字段置为全 1。

若输出 NaN 派生自输入 NaN，且输出格式的大小小于输入格式，则以下各项均适用：

- 若输入 NaN 为静默 NaN，则输出 NaN 与该输入 NaN 相同，只是尾数在低位截断以适应输出格式，且指数字段置为全 1。

- 若输入 NaN 为发信号 NaN，则输出 NaN 为该输入 NaN 的静默化版本，只是尾数在低位截断以适应输出格式，且指数字段置为全 1。

在以下描述中，术语「第一操作数」和「第二操作数」对应于描述该运算的伪代码函数的参数从左到右的顺序。

若 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a>.DN == 0，则对于执行浮点运算的指令，除 `FABS`、`FNEG`、`FMAX*` 和 `FMIN*` 之外，由 NaN 输入派生的 NaN 输出按如下规则派生：

- 若以下各项均成立，则指令输出由第一个发信号 NaN 操作数派生的静默 NaN：

  - <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a>.AH == 0。

  - 至少一个操作数为发信号 NaN。

  - 该指令未被陷入。

- 若以下各项均成立，则指令输出由第一个 NaN 操作数派生的静默 NaN：

  - <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a>.AH == 0。

  - 至少一个操作数为 NaN，但没有操作数为发信号 NaN。

  - 该指令未被陷入。

- 若以下各项均成立，则输出为由该 NaN 操作数派生的静默 NaN：

  - <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a>.AH == 1。

  - 该运算有两个浮点输入。

  - 该运算只有一个 NaN 操作数。

- 若以下各项均成立，则输出为由 `<Zn>`、`<Vn>`、`<Hn>`、`<Sn>` 或 `<Dn>` 寄存器派生的 NaN，但 SVE <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-279-FSUBR--vectors-?lang=en#isa_fsubr_z_p_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-279-FSUBR--vectors-?lang=en#isa_fsubr_z_p_zz">FSUBR（向量）</a> 和 SVE <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-188-FDIVR?lang=en#isa_fdivr_z_p_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-188-FDIVR?lang=en#isa_fdivr_z_p_zz">FDIVR</a> 除外，这两者的输出是由 `<Zm>` 寄存器派生的 NaN：

  - <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a>.AH == 1。

  - 该运算有两个浮点输入。

  - 该运算有两个 NaN 操作数。

- 若以下各项均成立，则输出为由 `<Zn>`、`<Vn>`、`<Hn>`、`<Sn>` 或 `<Dn>` 寄存器中持有的 NaN 派生的 NaN：

  - <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a>.AH == 1

  - 该指令为 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-7-NaN-handling-and-the-default-NaN?lang=en#tbl_nanpropagation" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-7-NaN-handling-and-the-default-NaN?lang=en#tbl_nanpropagation">表 A1-9</a> 中所示的指令之一。

  - 以下之一成立：

    - 该运算有三个 NaN 操作数。

    - 该运算有两个 NaN 操作数，且 `<Zn>`、`<Vn>`、`<Hn>`、`<Sn>` 或 `<Dn>` 寄存器持有 NaN。

- 若以下各项均成立，则输出为由 `<Zm>`、`<Vm>`、`<Hm>`、`<Sm>` 或 `<Dm>` 寄存器中持有的 NaN 派生的 NaN：

  - <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a>.AH == 1

  - 该指令为 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-7-NaN-handling-and-the-default-NaN?lang=en#tbl_nanpropagation" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-7-NaN-handling-and-the-default-NaN?lang=en#tbl_nanpropagation">表 A1-9</a> 中所示的指令之一。

  - 该运算有两个 NaN 操作数，且 `<Zn>`、`<Vn>`、`<Hn>`、`<Sn>` 或 `<Dn>` 寄存器不持有 NaN。

<div>

|                  |                                                                                                                                                                                    |
|------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Advanced SIMD&FP | `BFMLALB`, `BFMLALT`, `FCMLA`, `FMADD`, `FMLA`, `FMLAL`, `FMLAL2`, `FMLS`, `FMLSL`, `FMLSL2`, `FMSUB`, `FNMADD`, and `FNMSUB`.                                                     |
| SVE              | `BFMLA`, `BFMLALB`, `BFMLALT`, `BFMLS`, `BFMLSLB`, `BFMLSLT`, `FCMLA`, `FMAD`, `FMLA`, `FMLALB`, `FMLALT`, `FMLS`, `FMLSLB`, `FMLSLT`, `FMSB`, `FNMAD`, `FNMLA`, `FNMLS`, `FNMSB`. |

表 A1-9

</div>

- 当运算有四个或更多浮点输入时：

  - 若传递给 <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-331-FPDot?lang=en#asl_func_fpdot_7" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-331-FPDot?lang=en#asl_func_fpdot_7"><code>FPDot</code></a>`()` 的至少一个参数为发信号 NaN，则函数输出由第一个发信号 NaN 参数派生的静默 NaN。

  - 若传递给 <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-331-FPDot?lang=en#asl_func_fpdot_7" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-331-FPDot?lang=en#asl_func_fpdot_7"><code>FPDot</code></a>`()` 的至少一个参数为 NaN，但没有参数为发信号 NaN，则函数输出由第一个 NaN 参数派生的静默 NaN。

若 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a>.AH == 0，且输出 NaN 派生自输入 NaN，则伪代码函数 <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-313-FPAbs?lang=en#asl_func_fpabs_3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-313-FPAbs?lang=en#asl_func_fpabs_3"><code>FPAbs</code></a>`()`、<a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-351-FPNeg?lang=en#asl_func_fpneg_3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-351-FPNeg?lang=en#asl_func_fpneg_3"><code>FPNeg</code></a>`()`、<a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-286-BFNeg?lang=en#asl_func_bfneg_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-286-BFNeg?lang=en#asl_func_bfneg_1"><code>BFNeg</code></a>`()`、<a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-521-FPTrigMAdd?lang=en#asl_func_fptrigmadd_5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-521-FPTrigMAdd?lang=en#asl_func_fptrigmadd_5"><code>FPTrigMAdd</code></a>`()` 和 <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-524-FPTrigSSel?lang=en#asl_func_fptrigssel_3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-524-FPTrigSSel?lang=en#asl_func_fptrigssel_3"><code>FPTrigSSel</code></a>`()` 可以改变 NaN 的符号。

若 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a>.AH == 1，且输出 NaN 派生自输入 NaN，则在所有情况下，NaN 的符号位均不变。

对于 `FMAX*`、`FMIN*`、`BFMAX*`、`BFMIN*`、`FCLAMP` 和 `BFCLAMP`，其 NaN 处理在指令描述中说明。
