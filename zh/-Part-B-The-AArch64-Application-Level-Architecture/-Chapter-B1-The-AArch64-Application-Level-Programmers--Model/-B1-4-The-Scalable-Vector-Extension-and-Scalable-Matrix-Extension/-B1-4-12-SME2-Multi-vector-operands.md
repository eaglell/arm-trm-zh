##### ​B1.4.12 SME2 多向量操作数

##### B1.4.12 SME2 多向量操作数

<div class="documents-inline-definition-list">

R <sub>KLRKJ</sub>  
<div id="klrkj">

多向量操作数（multi-vector operand）允许某些 SME2 指令将以下对象作为源操作数和目标操作数访问：

- 由 2 个或 4 个 SVE *Z* 向量寄存器组成的组。

- 由 2 个或 4 个 *ZA* tile 切片组成的组。

- 由 2、4、8 或 16 个 *ZA* 数组向量组成的组。

</div>

</div>

###### B1.4.12.1 Z 多向量操作数

<div class="documents-inline-definition-list">

D <sub>PSTFY</sub>  
<div id="pstfy">

由 2 个或 4 个 SVE *Z* 向量寄存器组成的多向量操作数称为 *Z* 多向量操作数（*Z* multi-vector operand）。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VCXBQ</sub>  
<div id="vcxbq">

一个 *Z* 多向量操作数可以占用：

- 编号连续的 *Z* 寄存器。

- 编号跨步（strided）的 *Z* 寄存器。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>NYNRZ</sub>  
<div id="nynrz">

占用 2 个编号连续 *Z* 向量的 *Z* 多向量操作数由 Z*n+0* 和 Z*n+1* 组成，其中（*n+x* 模 32）是范围 0 到 31（含）内的寄存器编号。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>DZDBM</sub>  
<div id="dzdbm">

占用 4 个编号连续 *Z* 向量的 *Z* 多向量操作数由 Z*n+0* 到 Z*n+3* 组成，其中（*n+x* 模 32）是范围 0 到 31（含）内的寄存器编号。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>VYKCM</sub>  
<div id="vykcm">

对于由编号连续的 *Z* 向量构成的 *Z* 多向量操作数，其首选反汇编形式是使用连字符分隔的寄存器范围，例如 { Z0.S-Z1.S } 或 { Z30.B-Z1.B }。工具链还必须支持使用逗号分隔列表记法的汇编源代码，例如 { Z0.S, Z1.S } 或 { Z30.B, Z31.B, Z0.B, Z1.B}，并且反汇编器可以提供一个选项，用于在连字符分隔范围与逗号分隔列表两种记法之间进行选择。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>PCYZS</sub>  
<div id="pcyzs">

占用两个寄存器编号跨步的 *Z* 向量的 *Z* 多向量操作数由一个范围 Z0-Z7 或 Z16-Z23 内的第一寄存器和一个编号比第一寄存器高 8 的第二寄存器组成。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>RZTTV</sub>  
<div id="rzttv">

占用四个寄存器编号跨步的 *Z* 向量的 *Z* 多向量操作数由一个范围 Z0-Z3 或 Z16-Z19 内的第一寄存器和后续三个寄存器组成，每个寄存器的编号比上一个高 4。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>DMTSL</sub>  
<div id="dmtsl">

对于由寄存器编号跨步的 *Z* 向量构成的 *Z* 多向量操作数，其首选反汇编形式是逗号分隔的寄存器列表，例如 { Z0.D, Z8.D } 或 { Z0.H, Z4.H, Z8.H, Z12.H }。

</div>

</div>

###### B1.4.12.2 ZA 多切片操作数

<div class="documents-inline-definition-list">

D <sub>JMCTK</sub>  
<div id="jmctk">

由两个或四个 *ZA* tile 切片组成的多向量操作数称为 *ZA* 多切片操作数（*ZA* multi-slice operand）。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SCHNH</sub>  
<div id="schnh">

一个 *ZA* 多切片操作数可以占用：

- 编号连续的水平 *ZA* tile 切片。

- 编号连续的垂直 *ZA* tile 切片。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>VXMGC</sub>  
<div id="vxmgc">

在由以下切片构成的 *ZA* 多切片操作数中：

- 两个 *ZA* tile 切片，编号最低的切片是 2 的倍数。

- 四个 *ZA* tile 切片，编号最低的切片是 4 的倍数。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>JFDSB</sub>  
<div id="jfdsb">

在对 *ZA* 多切片操作数进行操作的指令中，编号最低的切片按如下方式选择：将一个 32 位通用寄存器（切片索引寄存器 W*s*）与一个偏移（切片索引偏移 *offs*）之和向下取整到 ZA 多切片操作数中切片个数的最近较低倍数，再对所指定 tile 中的切片数取模。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XMMKZ</sub>  
<div id="xmmkz">

对以下 *ZA* 多切片操作数进行操作的指令被视为 <span class="small">UNDEFINED</span>：

- SVL 为 128 位时，64 位元素 tile 中的四切片操作数。

- SVL 为 128 位时，128 位元素 tile 中的双切片操作数。

- SVL 为 128 位或 256 位时，128 位元素 tile 中的四切片操作数。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>GJTMX</sub>  
<div id="gjtmx">

*ZA* 多切片操作数的首选反汇编形式如下：

- ZA*t*H.*T*\[W*s*, *offs1*:*offs2*\]，用于水平 *ZA* 双切片操作数，其中 *offs2* = *offs1* + 1。

- ZA*t*H.*T*\[W*s*, *offs1*:*offs4*\]，用于水平 *ZA* 四切片操作数，其中 *offs4* = *offs1* + 3。

- ZA*t*V.*T*\[W*s*, *offs1*:*offs2*\]，用于垂直 *ZA* 双切片操作数，其中 *offs2* = *offs1* + 1。

- ZA*t*V.*T*\[W*s*, *offs1*:*offs4*\]，用于垂直 *ZA* 四切片操作数，其中 *offs4* = *offs1* + 3。

</div>

</div>

###### B1.4.12.3 ZA 多向量操作数

<div class="documents-inline-definition-list">

D <sub>RGXBK</sub>  
<div id="rgxbk">

由两个、四个、八个或十六个 *ZA* 数组向量组成的多向量操作数称为 *ZA* 多向量操作数（*ZA* multi-vector operand）。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>TGDRF</sub>  
<div id="tgdrf">

一个 *ZA* 数组向量称为 *ZA* 单向量组（*ZA* single-vector group）。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>FCYGL</sub>  
<div id="fcygl">

*ZA* 数组中两个编号连续的向量称为 *ZA* 双向量组（*ZA* double-vector group）。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>GCTYB</sub>  
<div id="gctyb">

*ZA* 数组中四个编号连续的向量称为 *ZA* 四向量组（*ZA* quad-vector group）。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PMQRQ</sub>  
<div id="pmqrq">

*ZA* 多向量操作数由一个、两个或四个向量组构成，其中向量组是以下之一：

- *ZA* 单向量组。

- *ZA* 双向量组。

- *ZA* 四向量组。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KLBYZ</sub>  
<div id="klbyz">

SME2 架构包含一些多向量指令，它们访问的 *ZA* 多向量操作数所含向量组的个数与每个 *Z* 多向量操作数所含向量的个数相同。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HPKZM</sub>  
<div id="hpkzm">

对于由两个或四个向量组构成的 *ZA* 多向量操作数（在声明 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-12-SME2-Multi-vector-operands?lang=en#kqzyz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-12-SME2-Multi-vector-operands?lang=en#kqzyz">D<sub>KQZYZ</sub></a>、<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-12-SME2-Multi-vector-operands?lang=en#jwrsn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-12-SME2-Multi-vector-operands?lang=en#jwrsn">D<sub>JWRSN</sub></a> 和 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-12-SME2-Multi-vector-operands?lang=en#ttngh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-12-SME2-Multi-vector-operands?lang=en#ttngh">D<sub>TTNGH</sub></a> 中定义），其首选反汇编形式分别包含符号 `VGx2` 或 `VGx4`。如果能从其他操作数推断出来，汇编源代码中可以选择省略符号 `VGx2` 或 `VGx4`。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>CLJBX</sub>  
<div id="cljbx">

在访问 *ZA* 多向量操作数的指令中，编号最低的向量由一个 32 位通用寄存器（向量选择寄存器 W*v*）与一个偏移（向量选择偏移 *offs*）之和对以下值之一取模来选择：

- 操作数由一个 *ZA* 向量组构成时，取 SVL<sub>B</sub>。

- 操作数由两个 *ZA* 向量组构成时，取 SVL<sub>B</sub>/2。

- 操作数由四个 *ZA* 向量组构成时，取 SVL<sub>B</sub>/4。

</div>

</div>

**B1.4.12.3.1 由单向量组构成的 ZA 多向量操作数**

<div class="documents-inline-definition-list">

D <sub>QFPHH</sub>  
<div id="qfphh">

在 *ZA* 多向量操作数由两个单向量组构成的指令中，每个向量组保存在 *ZA* 数组的不同一半中：ZA\[*n+0*\] 和 ZA\[SVL<sub>B</sub>/2 + *n+0*\]，其中 *n* 的范围是 0 到（SVL<sub>B</sub>/2 - 1）（含）。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>TTHGQ</sub>  
<div id="tthgq">

在 *ZA* 多向量操作数由四个单向量组构成的指令中，每个向量组保存在 *ZA* 数组的不同四分之一中：ZA\[*n+0*\]、ZA\[SVL<sub>B</sub>/4 + *n+0*\]、ZA\[SVL<sub>B</sub>/2 + *n+0*\] 和 ZA\[SVL<sub>B</sub>\*3/4 + *n+0*\]，其中 *n* 的范围是 0 到（SVL<sub>B</sub>/4 - 1）（含）。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>KQZYZ</sub>  
<div id="kqzyz">

由单向量组构成的 *ZA* 多向量操作数的首选反汇编形式为：

- ZA.*T*\[W*v*, *offs*, VGx2\]，当操作数由两个单向量组构成时。

- ZA.*T*\[W*v*, *offs*, VGx4\]，当操作数由四个单向量组构成时。

其中 *offs* 的范围是 0 到 7（含），*T* 是 B、H、S 或 D 之一。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BYBQL</sub>  
<div id="bybql">

下图说明了 SVL 为 256 位时，由单向量组构成的 *ZA* 多向量操作数与 32 位元素 *ZA* tile 切片之间的映射：

<div class="documents-fignone">

<div>

<span class="documents-figcap">图 B1-15 单向量组的 ZA 数组向量视图与 32 位元素 ZA tile 切片视图</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89dc6?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89dc6" alt="ZA array vector view and 32-bit element ZA tile slice view for single-vector groups" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MLNNG</sub>  
<div id="mlnng">

下图说明了 SVL 为 256 位时，由单向量组构成的 *ZA* 多向量操作数与 64 位元素 *ZA* tile 切片之间的映射：

<div class="documents-fignone">

<div>

<span class="documents-figcap">图 B1-16 单向量组的 ZA 数组向量视图与 64 位元素 ZA tile 切片视图</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed897de?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed897de" alt="ZA array vector view and 64-bit element ZA tile slice view for single-vector groups" />

</div>

</div>

</div>

**B1.4.12.3.2 由双向量组构成的 ZA 多向量操作数**

<div class="documents-inline-definition-list">

D <sub>RBSQJ</sub>  
<div id="rbsqj">

在 *ZA* 多向量操作数由一个双向量组构成的指令中，该向量组保存在 *ZA* 数组向量 ZA\[*n+0*\] 到 ZA\[*n+1*\] 中，其中 *n* 是 2 的倍数，范围是 0 到（SVL<sub>B</sub> - 2）（含）。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>KKVVG</sub>  
<div id="kkvvg">

在 *ZA* 多向量操作数由两个双向量组构成的指令中，每个向量组保存在 *ZA* 数组的不同一半中：ZA\[*n+0*\] 到 ZA\[*n+1*\]，以及 ZA\[SVL<sub>B</sub>/2 + *n+0*\] 到 ZA\[SVL<sub>B</sub>/2 + *n+1*\]，其中 *n* 是 2 的倍数，范围是 0 到（SVL<sub>B</sub>/2 - 2）（含）。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>VMYGN</sub>  
<div id="vmygn">

在 *ZA* 多向量操作数由四个双向量组构成的指令中，每个向量组保存在 *ZA* 数组的不同四分之一中：ZA\[*n+0*\] 到 ZA\[*n+1*\]、ZA\[SVL<sub>B</sub>/4 + *n+0*\] 到 ZA\[SVL<sub>B</sub>/4 + *n+1*\]、ZA\[SVL<sub>B</sub>/2 + *n+0*\] 到 ZA\[SVL<sub>B</sub>/2 + *n+1*\]，以及 ZA\[SVL<sub>B</sub>\*3/4 + *n+0*\] 到 ZA\[SVL<sub>B</sub>\*3/4 + *n+1*\]，其中 *n* 是 2 的倍数，范围是 0 到（SVL<sub>B</sub>/4 - 2）（含）。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>JWRSN</sub>  
<div id="jwrsn">

由双向量组构成的 *ZA* 多向量操作数的首选反汇编形式为：

- ZA.*T*\[W*v*, *offs1*:*offs2*\]，其中 *offs1* 是 2 的倍数，范围是 0 到 14（含），当操作数由一个双向量组构成时。

- ZA.*T*\[W*v*, *offs1*:*offs2*, VGx2\]，其中 *offs1* 是 2 的倍数，范围是 0 到 6（含），当操作数由两个双向量组构成时。

- ZA.*T*\[W*v*, *offs1*:*offs2*, VGx4\]，其中 *offs1* 是 2 的倍数，范围是 0 到 6（含），当操作数由四个双向量组构成时。

其中 *offs2* = *offs1* + 1，*T* 是 B、H、S 或 D 之一。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LZRTK</sub>  
<div id="lzrtk">

下图说明了 SVL 为 256 位时，由双向量组构成的 *ZA* 多向量操作数与 32 位元素 *ZA* tile 切片之间的映射：

<div class="documents-fignone">

<div>

<span class="documents-figcap">图 B1-17 双向量组的 ZA 数组向量视图与 32 位元素 ZA tile 切片视图</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b4e?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b4e" alt="ZA array vector view and 32-bit element ZA tile slice view for double-vector groups" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JYQTB</sub>  
<div id="jyqtb">

下图说明了 SVL 为 256 位时，由双向量组构成的 *ZA* 多向量操作数与 64 位元素 *ZA* tile 切片之间的映射：

<div class="documents-fignone">

<div>

<span class="documents-figcap">图 B1-18 双向量组的 ZA 数组向量视图与 64 位元素 ZA tile 切片视图</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b226?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b226" alt="ZA array vector view and 64-bit element ZA tile slice view for double-vector groups" />

</div>

</div>

</div>

**B1.4.12.3.3 由四向量组构成的 ZA 多向量操作数**

<div class="documents-inline-definition-list">

D <sub>WSTWB</sub>  
<div id="wstwb">

在 *ZA* 多向量操作数由一个四向量组构成的指令中，该向量组保存在 *ZA* 数组向量 ZA\[*n+0*\] 到 ZA\[*n+3*\] 中，其中 *n* 是 4 的倍数，范围是 0 到（SVL<sub>B</sub> - 4）（含）。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>QJXHS</sub>  
<div id="qjxhs">

在 *ZA* 多向量操作数由两个四向量组构成的指令中，每个向量组保存在 *ZA* 数组的不同一半中：ZA\[*n+0*\] 到 ZA\[*n+3*\]，以及 ZA\[SVL<sub>B</sub>/2 + *n+0*\] 到 ZA\[SVL<sub>B</sub>/2 + *n+3*\]，其中 *n* 是 4 的倍数，范围是 0 到（SVL<sub>B</sub>/2 - 4）（含）。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>BQWJD</sub>  
<div id="bqwjd">

在 *ZA* 多向量操作数由四个四向量组构成的指令中，每个向量组保存在 *ZA* 数组的不同四分之一中：ZA\[*n+0*\] 到 ZA\[*n+3*\]、ZA\[SVL<sub>B</sub>/4 + *n+0*\] 到 ZA\[SVL<sub>B</sub>/4 + *n+3*\]、ZA\[SVL<sub>B</sub>/2 + *n+0*\] 到 ZA\[SVL<sub>B</sub>/2 + *n+3*\]，以及 ZA\[SVL<sub>B</sub>\*3/4 + *n+0*\] 到 ZA\[SVL<sub>B</sub>\*3/4 + *n+3*\]，其中 *n* 是 4 的倍数，范围是 0 到（SVL<sub>B</sub>/4 - 4）（含）。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>TTNGH</sub>  
<div id="ttngh">

由四向量组构成的 *ZA* 多向量操作数的首选反汇编形式为：

- ZA.*T*\[W*v*, *offs1*:*offs4*\]，其中 *offs1* 是 4 的倍数，范围是 0 到 12（含），当操作数由一个四向量组构成时。

- ZA.*T*\[W*v*, *offs1*:*offs4*, VGx2\]，其中 *offs1* 为 0 或 4，当操作数由两个四向量组构成时。

- ZA.*T*\[W*v*, *offs1*:*offs4*, VGx4\]，其中 *offs1* 为 0 或 4，当操作数由四个四向量组构成时。

其中 *offs4* = *offs1* + 3，*T* 是 B、H、S 或 D 之一。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZNSGW</sub>  
<div id="znsgw">

下图说明了 SVL 为 256 位时，由四向量组构成的 *ZA* 多向量操作数与 32 位元素 *ZA* tile 切片之间的映射：

<div class="documents-fignone">

<div>

<span class="documents-figcap">图 B1-19 四向量组的 ZA 数组向量视图与 32 位元素 ZA tile 切片视图</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aaf6?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aaf6" alt="ZA array vector view and 32-bit element ZA tile slice view for quad-vector groups" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KBMLX</sub>  
<div id="kbmlx">

下图说明了 SVL 为 256 位时，由四向量组构成的 *ZA* 多向量操作数与 64 位元素 *ZA* tile 切片之间的映射：

<div class="documents-fignone">

<div>

<span class="documents-figcap">图 B1-20 四向量组的 ZA 数组向量视图与 64 位元素 ZA tile 切片视图</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aef9?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aef9" alt="ZA array vector view and 64-bit element ZA tile slice view for quad-vector groups" />

</div>

</div>

</div>
