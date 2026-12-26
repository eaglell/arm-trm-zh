##### ​A1.4.5 Double-precision floating-point
format

##### A1.4.5 双精度浮点格式

双精度浮点格式由 IEEE 754 标准定义。

在 AArch64 状态中，SIMD 指令和浮点指令都支持双精度浮点；在 AArch32 状态中，只有浮点指令支持双精度浮点。

本描述包含该标准留作开放的 <span class="small">IMPLEMENTATION SPECIFIC</span> 细节，仅作为对这些格式及其可取值的一个介绍。完整细节（特别是关于无穷大、NaN 和带符号零的处理）参见 IEEE 754 标准。

双精度值是一个 64 位的双字，格式为：

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a003?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a003" />

</div>

双精度值以与单精度值类似的方式表示数、无穷大和 NaN，对格式的解释取决于指数的值：

0 \< exponent \< `0x7FF`  
该值是规格化数，等于：

(-1)<sup>S</sup> × 2<sup>(exponent-1023)</sup> × (1.fraction)

最小正规格化数是 2<sup>-1022</sup>，约为 2.225 × 10<sup>-308</sup>。

最大正规格化数是 (2 - 2<sup>-52</sup>) × 2<sup>1023</sup>，约为 1.798 × 10<sup>308</sup>。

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

(-1)<sup>S</sup> × 2<sup>-1022</sup> × (0.fraction)

最小正非规格化数是 2<sup>-1074</sup>，约为 4.941 × 10<sup>-324</sup>。

在浮点计算中，可以选择将非规格化数清零。详细信息参见<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-6-Flushing-denormalized-numbers-to-zero?lang=en#chdbdeij" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-6-Flushing-denormalized-numbers-to-zero?lang=en#chdbdeij">将非规格化数清零</a>。

exponent == `0x7FF`  
该值是无穷大或 NaN，取决于尾数位：

fraction == 0  
该值是无穷大。与单精度一样，存在两种无穷大：

+infinity  
当 S==0 时。

-infinity  
当 S==1 时。

fraction != 0  
该值是 NaN，且为*静默 NaN（quiet NaN）*或*发信号 NaN（signaling NaN）*。

这两种 NaN 通过双字的最高有效尾数位 bit\[51\] 来区分：

bit\[51\] == 0  
该 NaN 是发信号 NaN。符号位可取任意值，其余尾数位可取除全零之外的任意值。

bit\[51\] == 1  
该 NaN 是静默 NaN。符号位和其余尾数位可取任意值。

*默认 NaN（default NaN）*的详细信息，参见<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-7-NaN-handling-and-the-default-NaN?lang=en#babjcbbc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-7-NaN-handling-and-the-default-NaN?lang=en#babjcbbc">默认 NaN</a>。

> #### 注
>
> 符号位或尾数位不同的 NaN 是不同的 NaN，但这并不意味着软件可以使用浮点比较指令来区分它们。这是因为 IEEE 754 标准规定 NaN 与任何数（包括其自身）比较都是*无序（unordered）*的。
