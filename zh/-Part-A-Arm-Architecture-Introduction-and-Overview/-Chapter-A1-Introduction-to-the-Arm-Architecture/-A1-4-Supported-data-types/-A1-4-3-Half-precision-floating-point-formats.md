##### ​A1.4.3 Half-precision floating-point
formats

##### A1.4.3 半精度浮点格式

Arm 架构支持两种半精度浮点格式：

- IEEE 半精度，如 IEEE 754-2008 标准所述。

- Arm *替代半精度（alternative half-precision）*格式。

> #### 注
>
> BFloat16 不是半精度浮点格式，参见<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-6-BFloat16-floating-point-format?lang=en#babidcii" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-6-BFloat16-floating-point-format?lang=en#babidcii">BFloat16 浮点格式</a>。

这两种格式都可用于与其他浮点格式之间的转换。

<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a>.AHP 在 AArch64 状态中控制所用的格式，<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-55-FPSCR--Floating-Point-Status-and-Control-Register?lang=en#reg_aarch32_fpscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-55-FPSCR--Floating-Point-Status-and-Control-Register?lang=en#reg_aarch32_fpscr">FPSCR</a>.AHP 在 AArch32 状态中控制所用的格式。<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_fp16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_fp16">FEAT_FP16</a> 增加了半精度数据处理指令，这些指令始终使用 IEEE 格式。这些指令忽略相应 AHP 字段的值，其行为如同该字段的<a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">有效值（Effective value）</a>为 0。

所有 SVE 半精度数据处理指令（包括转换指令）都忽略 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a>.AHP 的值，其行为如同该字段的<a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">有效值</a>为 0。

关于 IEEE 半精度的描述包含了该标准留作开放的 Arm 特定细节，并且只是对这些格式及其可取值的一个介绍。更多信息（特别是关于无穷大、NaN 和带符号零的处理）参见 IEEE 754 标准。

对于两种半精度浮点格式，16 位格式的布局是相同的。该格式为：

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89c0e?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89c0e" />

</div>

对该格式的解释取决于指数字段 bits\[14:10\] 的值以及所使用的半精度格式。

0 \< exponent \< `0x1F`  
该值是规格化数（normalized number），等于：

(-1)<sup>S</sup> × 2<sup>(exponent-15)</sup> × (1.fraction)

最小正规格化数是 2<sup>-14</sup>，约为 6.104 × 10<sup>-5</sup>。

最大正规格化数是 (2 - 2<sup>-10</sup>) × 2<sup>15</sup>，即 65504。

当 exponent == `0x1F` 时，使用替代格式可以表示更大的规格化数。

exponent == 0  
该值是零或非规格化数（denormalized number），取决于尾数（fraction）位：

fraction == 0  
该值是零。存在两种不同的零：

+0  
当 S==0 时。

-0  
当 S==1 时。

fraction != 0  
该值是非规格化数，等于：

(-1)<sup>S</sup> × 2<sup>-14</sup> × (0.fraction)

最小正非规格化数是 2<sup>-24</sup>，约为 5.960 × 10<sup>-8</sup>。

半精度非规格化数默认不会被清零（flush to zero）。当实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_fp16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_fp16">FEAT_FP16</a> 时，<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a>.FZ16 位控制是否对半精度数据处理指令启用将非规格化数清零。详细信息参见<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-6-Flushing-denormalized-numbers-to-zero?lang=en#chdbdeij" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-6-Flushing-denormalized-numbers-to-zero?lang=en#chdbdeij">将非规格化数清零</a>。

exponent == `0x1F`  
该值取决于所使用的半精度格式：

IEEE 半精度  
该值是无穷大（infinity）或非数（Not a Number，NaN），取决于尾数位：

fraction == 0  
该值是无穷大。存在两种不同的无穷大：

+infinity（正无穷大）  
当 S==0 时。表示所有太大而无法准确表示为规格化数的正数。

-infinity（负无穷大）  
当 S==1 时。表示所有绝对值太大而无法准确表示为规格化数的负数。

fraction != 0  
该值是 NaN，且为*静默 NaN（quiet NaN）*或*发信号 NaN（signaling NaN）*。

这两种 NaN 通过其最高有效尾数位 bit\[9\] 来区分：

bit\[9\] == 0  
该 NaN 是发信号 NaN。符号位可取任意值，其余尾数位可取除全零之外的任意值。

bit\[9\] == 1  
该 NaN 是静默 NaN。符号位和其余尾数位可取任意值。

替代半精度  
该值是规格化数，等于：

-1<sup>S</sup> × 2<sup>16</sup> × (1.fraction)

最大正规格化数是 (2-2<sup>-10</sup>) × 2<sup>16</sup>，即 131008。
