##### ​A1.4.6 BFloat16 floating-point
format

##### A1.4.6 BFloat16 浮点格式

BFloat16 是一种 16 位浮点存储格式，其许多属性和行为继承自<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-4-Single-precision-floating-point-format?lang=en#bgbebhjf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-4-Single-precision-floating-point-format?lang=en#bgbebhjf">单精度浮点格式</a>中描述的 IEEE 754 单精度格式。

BFloat16 格式为：

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a031?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a031" />

</div>

0 \< exponent \< `0xFF`  
该值是规格化数，等于：

(-1)<sup>S</sup> × 2<sup>(exponent-127)</sup> × (1.fraction)

最小正规格化数是 2<sup>-126</sup>，约为 1.175 × 10<sup>-38</sup>。

最大正规格化数是 (2 - 2<sup>-7</sup>) × 2<sup>127</sup>，约为 3.390 × 10<sup>38</sup>。

exponent == 0  
该值是零或非规格化数，取决于尾数位：

fraction == 0  
该值是零。存在两种不同的零：

+0  
当 S==0 时。

-0  
当 S==1 时。

这两种零通常行为完全相同。但在某些情况下二者会产生不同的结果。例如，乘以零所产生的结果的符号取决于零的符号。通过对两个半字进行按位整数比较，可以区分这两种零。

fraction != 0  
该值是非规格化数，等于：

(-1)<sup>S</sup> × 2<sup>-126</sup> × (0.fraction)

最小正非规格化数是 2<sup>-133</sup>，约为 9.184 × 10<sup>-41</sup>。

在 AArch32 状态的高级 SIMD 处理中，非规格化数总是被清零。在 AArch64 状态的浮点处理和高级 SIMD 处理中，可以选择将其清零。详细信息参见<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-6-Flushing-denormalized-numbers-to-zero?lang=en#chdbdeij" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-6-Flushing-denormalized-numbers-to-zero?lang=en#chdbdeij">将非规格化数清零</a>。

exponent == `0xFF`  
该值是无穷大或非数（NaN），取决于尾数位：

fraction == 0  
该值是无穷大。存在两种不同的无穷大：

+infinity  
当 S==0 时。表示所有太大而无法准确表示为规格化数的正数。

-infinity  
当 S==1 时。表示所有绝对值太大而无法准确表示为规格化数的负数。

fraction != 0  
该值是 NaN，且为*静默 NaN（quiet NaN）*或*发信号 NaN（signaling NaN）*。

这两种 NaN 通过其最高有效尾数位 bit\[6\] 来区分：

bit\[6\] == 0  
该 NaN 是发信号 NaN。符号位可取任意值，其余尾数位可取除全零之外的任意值。

bit\[6\] == 1  
该 NaN 是静默 NaN。符号位和其余尾数位可取任意值。

BFloat16 值是 16 位半字，软件可以在其后追加 16 个零位，将其转换为单精度格式，从而可以使用单精度算术指令。单精度值可以通过以下方式之一转换为 BFloat16 值：

- 截断（truncating），即去掉最低有效的 16 位。

- 使用 BFloat16 转换指令，参见<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-8-Data-processing---SIMD-and-floating-point/-C3-8-4-Floating-point-conversion?lang=en#tbl_babggfeig4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-8-Data-processing---SIMD-and-floating-point/-C3-8-4-Floating-point-conversion?lang=en#tbl_babggfeig4">表 C3-112</a>。

另见：

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#babbigbhj6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#babbigbhj6">BFloat16 指令行为汇总</a>。
