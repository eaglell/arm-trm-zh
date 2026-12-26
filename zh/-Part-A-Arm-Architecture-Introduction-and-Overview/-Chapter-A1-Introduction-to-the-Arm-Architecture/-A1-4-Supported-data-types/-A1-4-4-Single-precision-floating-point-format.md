##### ​A1.4.4 Single-precision floating-point
format

##### A1.4.4 单精度浮点格式

单精度浮点格式由 IEEE 754 标准定义。

本描述包含该标准留作开放的 Arm 特定细节，仅作为对这些格式及其可取值的一个介绍。完整细节（特别是关于无穷大、NaN 和带符号零的处理）参见 IEEE 754 标准。

单精度值是一个 32 位的字，格式为：

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a30b?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a30b" />

</div>

对该格式的解释取决于指数字段 bits\[30:23\] 的值：

0 \< exponent \< `0xFF`  
该值是规格化数，等于：

(-1)<sup>S</sup> × 2<sup>(exponent - 127)</sup> × (1.fraction)

最小正规格化数是 2<sup>-126</sup>，约为 1.175 × 10<sup>-38</sup>。

最大正规格化数是 (2 - 2<sup>-23</sup>) × 2<sup>127</sup>，约为 3.403 × 10<sup>38</sup>。

exponent == 0  
该值是零或非规格化数，取决于尾数位：

fraction == 0  
该值是零。存在两种不同的零：

+0  
当 S==0 时。

-0  
当 S==1 时。

这两种零通常行为完全相同。特别地，将 +0 和 -0 作为浮点数比较时，结果是*相等*。但在某些情况下二者会产生不同的结果。例如，除以零所产生的无穷大的符号取决于零的符号。通过对两个字进行整数比较，可以区分这两种零。

fraction != 0  
该值是非规格化数，等于：

(-1)<sup>S</sup> × 2<sup>-126</sup> × (0.fraction)

最小正非规格化数是 2<sup>-149</sup>，约为 1.401 × 10<sup>-45</sup>。

在 AArch32 状态的高级 SIMD 处理中，非规格化数总是被清零。在 AArch64 状态的浮点处理和高级 SIMD 处理中，可以选择将其清零。详细信息参见<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-6-Flushing-denormalized-numbers-to-zero?lang=en#chdbdeij" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-6-Flushing-denormalized-numbers-to-zero?lang=en#chdbdeij">将非规格化数清零</a>。

exponent == `0xFF`  
该值是*无穷大（infinity）*或*非数（Not a Number，NaN）*，取决于尾数位：

fraction == 0  
该值是无穷大。存在两种不同的无穷大：

+infinity  
当 S==0 时。表示所有太大而无法准确表示为规格化数的正数。

-infinity  
当 S==1 时。表示所有绝对值太大而无法准确表示为规格化数的负数。

fraction != 0  
该值是 NaN，且为*静默 NaN（quiet NaN）*或*发信号 NaN（signaling NaN）*。

这两种 NaN 通过其最高有效尾数位 bit\[22\] 来区分：

bit\[22\] == 0  
该 NaN 是发信号 NaN。符号位可取任意值，其余尾数位可取除全零之外的任意值。

bit\[22\] == 1  
该 NaN 是静默 NaN。符号位和其余尾数位可取任意值。

*默认 NaN（default NaN）*的详细信息，参见<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-7-NaN-handling-and-the-default-NaN?lang=en#babjcbbc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-7-NaN-handling-and-the-default-NaN?lang=en#babjcbbc">默认 NaN</a>。

> #### 注
>
> 符号位或尾数位不同的 NaN 是不同的 NaN，但这并不意味着软件可以使用浮点比较指令来区分它们。这是因为 IEEE 754 标准规定 NaN 与任何数（包括其自身）比较都是*无序（unordered）*的。
