##### ​B2.9.1 Arm 架构中字节序的
一般描述

##### B2.9.1 Arm 架构中字节序的一般描述

本节仅描述内存寻址以及字节序对最大为 128 位四字（quadword）的数据元素的影响。不过，该描述可以扩展应用于更大的数据元素。

对于地址 A，<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-9-Endian-support/-B2-9-1-General-description-of-endianness-in-the-Arm-architecture?lang=en#fig_chdebfeb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-9-Endian-support/-B2-9-1-General-description-of-endianness-in-the-Arm-architecture?lang=en#fig_chdebfeb">图 B2-2</a> 针对大端（big-endian）和小端（little-endian）内存系统展示了以下各项之间的关系：

- 地址 A 处的四字（quadword）。

- 地址 A 和 A+8 处的双字（doubleword）。

- 地址 A、A+4、A+8 和 A+12 处的字（word）。

- 地址 A、A+2、A+4、A+6、A+8、A+10、A+12 和 A+14 处的半字（halfword）。

- 地址 A、A+1、A+2、A+3、A+4、A+5、A+6、A+7、A+8、A+9、A+10、A+11、A+12、A+13、A+14 和 A+15 处的字节（byte）。

<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-9-Endian-support/-B2-9-1-General-description-of-endianness-in-the-Arm-architecture?lang=en#fig_chdebfeb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-9-Endian-support/-B2-9-1-General-description-of-endianness-in-the-Arm-architecture?lang=en#fig_chdebfeb">图 B2-2</a> 中的术语有以下定义：

B_A  
地址 A 处的字节。

HW_A  
地址 A 处的半字。

MSByte  
最高有效字节。

LSByte  
最低有效字节。

<div id="fig_chdebfeb" class="documents-fignone">

<div>

<span class="documents-figcap">图 B2-2 字节序关系</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89c5f?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89c5f" alt="Endianness relationships" />

</div>

大端和小端映射方案决定了四字、双字、字或半字的各字节按何种顺序解释。例如，从地址 `0x1000` 加载一个字（word），总是访问内存位置 `0x1000`、`0x1001`、`0x1002` 和 `0x1003` 处的字节。字节序映射方案决定了这 4 个字节的有效性次序。
