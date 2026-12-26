##### ​A1.5.2 浮点标准与
术语

##### A1.5.2 浮点标准与术语

Arm 架构支持 ANSI/IEEE Std 754-2008《IEEE Standard for Binary Floating-Point Arithmetic》（IEEE 二进制浮点运算标准）的全部必需特性，该标准以下简称 IEEE 754-2008。但是，本手册中的某些术语基于该标准的 1985 年版本，即 IEEE 754-1985：

- Arm 浮点术语通常使用 IEEE 754-1985 的术语。本节总结了 IEEE 754-2008 对这些术语的变更。

- 未注明年份的 IEEE 754 引用适用于该标准的任一版本。

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-2-Floating-point-standards--and-terminology?lang=en#tbl_babfhhhd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-2-Floating-point-standards--and-terminology?lang=en#tbl_babfhhhd">表 A1-5</a> 展示了本手册中的术语与 IEEE 754-2008 所用术语的差异。

<div>

| 本手册 | IEEE 754-2008 |
|---|---|
| 规格化数（Normalized）<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-2-Floating-point-standards--and-terminology?lang=en#fn_tbl_babfhhhd_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-2-Floating-point-standards--and-terminology?lang=en#fn_tbl_babfhhhd_a"><sup>a</sup></a> | Normal |
| 非规格化数（Denormal，或 denormalized） | Subnormal |
| 向负无穷舍入（RM） | roundTowardsNegative |
| 向正无穷舍入（RP） | roundTowardsPositive |
| 向零舍入（RZ） | roundTowardZero |
| 就近舍入（RN） | roundTiesToEven |
| 就近舍入（平局时远离零） | roundTiesToAway |
| 舍入模式 | Rounding-direction attribute |

表 A1-5 浮点术语

<div>

<span id="fn_tbl_babfhhhd_a">a.</span> 本手册优先使用「规格化数（*Normalized number*）」而非「正规数（*normal number*）」，因为 *normal* 一词在本手册中还有其他特定用法。

</div>

</div>
