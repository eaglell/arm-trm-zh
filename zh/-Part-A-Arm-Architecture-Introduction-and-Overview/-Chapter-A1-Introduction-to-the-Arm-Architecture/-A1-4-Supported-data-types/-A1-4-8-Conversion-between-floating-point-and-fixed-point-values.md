##### ​A1.4.8 Conversion between floating-point
and fixed-point values

##### A1.4.8 浮点值与定点值之间的转换

Arm 架构支持标量浮点值与通用寄存器中有符号或无符号定点值之间的相互转换。转换指令接受一个参数 \#fbits，用于指定定点数中尾数位的个数。也就是说，\#fbits 表示通用寄存器保存的是一个二进制小数点后有 fbits 位的定点数，对于 64 位通用寄存器，fbits 的范围是 1 到 64；对于 32 位通用寄存器，fbits 的范围是 1 到 32：

- 对于 64 位寄存器 X<sub>d</sub>：

  - 整数部分是 X<sub>d</sub>\[63:#fbits\]。

  - 小数部分是 X<sub>d</sub>\[(#fbits-1):0\]。

- 对于 32 位寄存器 W<sub>d</sub> 或 R<sub>d</sub>：

  - 整数部分是 W<sub>d</sub>\[31:#fbits\] 或 R<sub>d</sub>\[31:#fbits\]。

  - 小数部分是 W<sub>d</sub>\[(#fbits-1):0\] 或 R<sub>d</sub>\[(#fbits-1):0\]。

<!-- -->

这些指令可能引发以下浮点异常：

无效操作（Invalid Operation）  
当浮点输入是 NaN 或无穷大，或者数值无法在目标寄存器中表示时。

不精确（Inexact）  
当数值结果与输入值不同时。

输入非规格化（Input Denormal）  
当启用了将非规格化数清零且非规格化输入被替换为零时，参见<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-6-Flushing-denormalized-numbers-to-zero?lang=en#chdbdeij" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-6-Flushing-denormalized-numbers-to-zero?lang=en#chdbdeij">将非规格化数清零</a>和<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beibhibd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beibhibd">输入非规格化异常</a>。

> #### 注
>
> 超出范围的定点结果会饱和（saturate）到目标大小。

更多信息参见<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beijddag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beijddag">浮点异常与异常陷入</a>。
