##### ​A1.4.7
FP8 floating-point formats

##### A1.4.7 FP8 浮点格式

Arm 架构支持两种 8 位浮点（FP8）格式：

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-7-FP8-floating-point-formats?lang=en#ofp8_e4m3_format" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-7-FP8-floating-point-formats?lang=en#ofp8_e4m3_format">OFP8 E4M3 格式</a>。

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-7-FP8-floating-point-formats?lang=en#ofp8_e5m2_format" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-7-FP8-floating-point-formats?lang=en#ofp8_e5m2_format">OFP8 E5M2 格式</a>。

这些格式由 FP8 指令使用。FP8 指令是指其输入或输出元素采用 FP8 浮点格式的指令。<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr">FPMR</a>.F8S1 控制名为*第一 FP8 输入数据流（First FP8 input data stream）*的输入所用的格式，<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr">FPMR</a>.F8S2 控制名为*第二 FP8 输入数据流（Second FP8 input data stream）*的输入所用的格式。FP8 指令的 FP8 输出的格式由 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr">FPMR</a>.F8D 字段决定。

更多信息参见 *OCP 8-bit Floating Point Specification (OFP8)*。

###### A1.4.7.1 OFP8 E4M3 格式

OFP8 E4M3 格式为：

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ada0?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ada0" />

</div>

(0 \< exponent \< `0xF`) \|\| (exponent == `0xF` && fraction \< `0x7`)  
该值是规格化数，等于：

(-1)<sup>S</sup> × 2<sup>(exponent-7)</sup> × (1.fraction)

最小正规格化数是 2<sup>-6</sup>。

最大正规格化数是 (2 - 2<sup>-2</sup>) × 2<sup>8</sup>。

exponent == 0  
该值是零或非规格化数，取决于尾数位：

fraction == 0  
该值是零。存在两种不同的零，其行为方式与单精度的两种零相同：

+0  
当 S==0 时。

-0  
当 S==1 时。

fraction != 0  
该值是非规格化数，等于：

(-1)<sup>S</sup> × 2<sup>-6</sup> × (0.fraction)

最小正非规格化数是 2<sup>-9</sup>。

FP8 非规格化数绝不会被清零。

exponent == `0xF` && fraction == `0x7`  
该值是*发信号 NaN（signaling NaN）*。

不支持无穷大。

###### A1.4.7.2 OFP8 E5M2 格式

OFP8 E5M2 格式为：

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a85f?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a85f" />

</div>

0 \< exponent \< `0x1F`  
该值是规格化数，等于：

(-1)<sup>S</sup> × 2<sup>(exponent-15)</sup> × (1.fraction)

最小正规格化数是 2<sup>-14</sup>。

最大正规格化数是 (2 - 2<sup>-2</sup>) × 2<sup>15</sup>。

exponent == 0  
该值是零或非规格化数，取决于尾数位：

fraction == 0  
该值是零。存在两种不同的零，其行为方式与单精度的两种零相同：

+0  
当 S==0 时。

-0  
当 S==1 时。

fraction != 0  
该值是非规格化数，等于：

(-1)<sup>S</sup> × 2<sup>-14</sup> × (0.fraction)

最小正非规格化数是 2<sup>-16</sup>。

FP8 非规格化数绝不会被清零。

exponent == `0x1F`  
该值是无穷大或 NaN，取决于尾数位：

fraction == 0  
该值是无穷大。存在两种不同的无穷大：

+infinity  
当 S==0 时。表示所有太大而无法准确表示为规格化数的正数。

-infinity  
当 S==1 时。表示所有绝对值太大而无法准确表示为规格化数的负数。

fraction != 0  
该值是 NaN，且为*静默 NaN（quiet NaN）*或*发信号 NaN（signaling NaN）*。

这两种 NaN 通过其最高有效尾数位 bit\[1\] 来区分：

bit\[1\] == 0  
该 NaN 是发信号 NaN。符号位可取任意值，且 bit\[0\] 为 1。

bit\[1\] == 1  
该 NaN 是静默 NaN。符号位和 bit\[0\] 可取任意值。
