##### ​A1.4.2 SVE vector formats

##### A1.4.2 SVE 向量格式

在实现了 AArch64 SVE 指令的实现中，一个 SVE 寄存器可以保存一个或多个打包或未打包的元素，所有元素大小和类型都相同。寄存器与元素大小的组合描述一个由元素组成的向量。向量被视为一个一维数组，其元素为指令中指定的数据类型。向量中元素的数量由数据元素的大小和寄存器的*有效 SVE 向量长度（Effective SVE vector length）*隐含确定。

向量元素索引的范围是 0 到（元素数量 - 1）。索引 0 指向向量的第 0 位到第（元素大小 - 1）位。

有效 SVE 向量长度的定义，参见<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-2-Configurable-SVE-vector-lengths?lang=en#beijgdghi3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-2-Configurable-SVE-vector-lengths?lang=en#beijgdghi3">可配置的 SVE 向量长度</a>。

###### A1.4.2.1 AArch64 状态中的可伸缩向量格式

在 AArch64 状态中，SVE 可伸缩向量寄存器可以表示为 Z*n*，其中 *n* 是 0 到 31 之间的值。

SVE 可伸缩向量寄存器为加载、存储和数据处理操作支持以下数据格式：

- 高级 SIMD 数据格式。每个 Z*n* 寄存器的 bits\[127:0\] 保存编号相同的 V*n* SIMD&FP 寄存器。

- 由字节、半字、字、双字或四字元素组成的长度可配置的向量。参见<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-2-SVE-vector-formats?lang=en#fig_babdefcga4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-2-SVE-vector-formats?lang=en#fig_babdefcga4">图 A1-5</a>。另见<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-2-Registers-in-AArch64-Execution-state?lang=en#beifadjbg4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-2-Registers-in-AArch64-Execution-state?lang=en#beifadjbg4">Z0-Z31</a>（见<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model?lang=en#beibjcgi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model?lang=en#beibjcgi">AArch64 应用级程序员模型</a>）。

元素大小在<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-2-SVE-vector-formats?lang=en#tbl_caceiaeff3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-2-SVE-vector-formats?lang=en#tbl_caceiaeff3">表 A1-3</a>中定义，向量格式描述为：

- Zn.{Q, D, S, H, B}。

| 助记符 | 元素大小 |
|----------|--------------|
| `B`      | 8 位       |
| `H`      | 16 位      |
| `S`      | 32 位      |
| `D`      | 64 位      |
| `Q`      | 128 位     |

表 A1-3 AArch64 状态中的 SVE 元素

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-2-SVE-vector-formats?lang=en#fig_babdefcga4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-2-SVE-vector-formats?lang=en#fig_babdefcga4">图 A1-5</a>展示了 SVE 可伸缩向量寄存器的向量格式，其中包含：

- 一个长度可配置的向量，其*有效 SVE 向量长度*为 256 位。

- 一个固定长度的 128 位高级 SIMD 向量。

<div id="fig_babdefcga4" class="documents-fignone">

<div>

<span class="documents-figcap">图 A1-5 SVE 可伸缩向量寄存器中的 SVE 向量与高级 SIMD 向量</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a5d7?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a5d7" alt="SVE vectors, and Advanced SIMD vectors, in an SVE scalable vector register" />

</div>
