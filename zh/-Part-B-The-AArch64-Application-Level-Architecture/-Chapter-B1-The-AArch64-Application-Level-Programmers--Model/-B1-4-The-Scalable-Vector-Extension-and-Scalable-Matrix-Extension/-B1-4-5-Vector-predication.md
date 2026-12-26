##### ​B1.4.5 向量谓词化

##### B1.4.5 向量谓词化

<div class="documents-inline-definition-list">

R <sub>JFJZX</sub>  
<div id="jfjzx">

存在以下向量谓词化（vector predication）概念：

- 若实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sve" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sve">FEAT_SVE</a> 或 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme">FEAT_SME</a>，则包括掩码式谓词（Predicate-as-mask）。

- 若实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2">FEAT_SME2</a> 或 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_sve2p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_sve2p1">FEAT_SVE2p1</a>，则包括计数式谓词（Predicate-as-counter）。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HWRFM</sub>  
<div id="hwrfm">

谓词寄存器的汇编语法具有如下形式：

- 掩码式谓词使用 `Pg`。

- 计数式谓词使用 `PNg`。

`Pg` 和 `PNg` 指的是同一个 SVE 谓词寄存器。

</div>

</div>

本节的其余部分包含：

<div>

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-5-Vector-predication?lang=en#beigchhhe5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-5-Vector-predication?lang=en#beigchhhe5">掩码式谓词</a>

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-5-Vector-predication?lang=en#beifbhfcb3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-5-Vector-predication?lang=en#beifbhfcb3">计数式谓词</a>

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-5-Vector-predication?lang=en#beidahabc8" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-5-Vector-predication?lang=en#beidahabc8">SVE 谓词化指令</a>

</div>

###### B1.4.5.1 掩码式谓词（Predicate-as-mask）

<div class="documents-inline-definition-list">

I <sub>JHCTW</sub>  
<div id="jhctw">

大多数 SVE 指令将 SVE 谓词寄存器解释为掩码式谓词编码。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XMPLM</sub>  
<div id="xmplm">

掩码式谓词编码被划分为 1 位、2 位、4 位或 8 位的谓词元素（predicate element）。每个谓词元素对应 SVE 可伸缩向量寄存器中的一个向量元素。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XVRKX</sub>  
<div id="xvrkx">

除非指令描述另有说明，SVE 指令将 SVE 谓词寄存器视为包含一个或多个大小相同的谓词元素。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XCZQR</sub>  
<div id="xczqr">

当一条 SVE 指令将 SVE 谓词寄存器视为包含多个谓词元素时，元素大小编码在该指令的操作码中。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HRPMD</sub>  
<div id="hrpmd">

如果某个谓词元素编号最低的位为 0，则该谓词元素的值为 FALSE。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DNMFH</sub>  
<div id="dnmfh">

如果某个谓词元素编号最低的位为 1，则该谓词元素的值为 TRUE。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LTGQC</sub>  
<div id="ltgqc">

对于生成掩码式谓词编码的 SVE 指令，若以下条件全部为真，则除每个目标谓词元素编号最低的位之外的所有位都被置零：

- 该指令不用于移动和重排谓词元素。

- 该指令不是谓词逻辑运算。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HBMLS</sub>  
<div id="hbmls">

对于消费掩码式谓词编码的 SVE 指令，若以下条件全部为真，则读取时忽略除每个源谓词元素编号最低的位之外的所有位：

- 该指令不用于移动和重排谓词元素。

- 该指令不是谓词逻辑运算。

</div>

</div>

###### B1.4.5.2 计数式谓词（Predicate-as-counter）

<div class="documents-inline-definition-list">

R <sub>DSFKR</sub>  
<div id="dsfkr">

SME2 和 SVE2.1 的多向量指令将 SVE 谓词寄存器的 bits\[15:0\] 解释为计数式谓词编码（predicate-as-counter encoding）：

<div>

<table id="tbl_beigedeac7">
<caption>表 B1-4 计数式谓词编码</caption>
<thead>
<tr class="header">
<th><p>Bit[15]</p>
<p>反转（Invert）</p></th>
<th><p>Bits[14:(LSZ+1)]<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-5-Vector-predication?lang=en#fn_tbl_beigedeac7_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-5-Vector-predication?lang=en#fn_tbl_beigedeac7_a"><sup>a</sup></a></p>
<p>元素计数（Element count）<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-5-Vector-predication?lang=en#fn_tbl_beigedeac7_b" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-5-Vector-predication?lang=en#fn_tbl_beigedeac7_b"><sup>b</sup></a></p></th>
<th><p>Bits[LSZ:0]</p>
<p>元素大小（Element size）</p></th>
<th>含义</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><code>0bX</code></td>
<td><code>0bXXXXXXXXXXXXXX</code></td>
<td><code>0b1</code></td>
<td>字节大小（Byte-size）的元素</td>
</tr>
<tr class="even">
<td><code>0bX</code></td>
<td><code>0bXXXXXXXXXXXXX</code></td>
<td><code>0b10</code></td>
<td>半字大小（Halfword-size）的元素</td>
</tr>
<tr class="odd">
<td><code>0bX</code></td>
<td><code>0bXXXXXXXXXXXX</code></td>
<td><code>0b100</code></td>
<td>字大小（Word-size）的元素</td>
</tr>
<tr class="even">
<td><code>0bX</code></td>
<td><code>0bXXXXXXXXXXX</code></td>
<td><code>0b1000</code></td>
<td>双字大小（Doubleword-size）的元素</td>
</tr>
<tr class="odd">
<td><code>0bX</code></td>
<td><code>0bXXXXXXXXXXX</code></td>
<td><code>0b0000</code></td>
<td>任意大小（Any-size）的元素。全 FALSE 谓词。</td>
</tr>
</tbody>
</table>

表 B1-4 计数式谓词编码

<div>

<span id="fn_tbl_beigedeac7_a">a.</span> LSZ 是元素大小字段中末尾零（trailing zero）的个数。

<span id="fn_tbl_beigedeac7_b">b.</span> 4 个最高有效位为保留位。

</div>

</div>

元素大小，bits\[LSZ:0\]  
对于 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-5-Vector-predication?lang=en#tbl_beigedeac7" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-5-Vector-predication?lang=en#tbl_beigedeac7">表 B1-4</a> 中除 `0b0000` 以外的值：

- 末尾零的个数是 log<sub>2</sub>（以字节为单位的元素大小）。

  例如，2 个末尾零即 log<sub>2</sub>（4 字节）。这表示字大小的元素。

元素计数，bits\[14:(LSZ+1)\]  
一个无符号整数值：

- 从元素 0 开始的连续元素的个数，这些元素根据 bit\[15\] 为 TRUE 或 FALSE。

反转，bit\[15\]  
`0b0`  
\[14:(LSZ+1)\] 保存 TRUE 元素的个数。所有其他元素为 FALSE。

`0b1`  
\[14:(LSZ+1)\] 保存 FALSE 元素的个数。所有其他元素为 TRUE。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZPLKP</sub>  
<div id="zplkp">

计数式谓词编码能够计数的最大元素个数是四个字节元素向量，其中每个向量的长度是架构定义的最大长度 2048 位：

<div>

<table id="tbl_beiiabbbd8">
<caption>表 B1-5</caption>
<thead>
<tr class="header">
<th><p>Bit[15]</p>
<p>反转</p></th>
<th><p>Bits[14:(LSZ+1)]</p>
<p>元素计数</p></th>
<th><p>Bits[LSZ:0]</p>
<p>元素大小</p></th>
<th>总位数</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>1 位</td>
<td><p>4 个保留位。10 个计数位。</p>
<p>10 个计数位可计数 1024 个元素，即四个 2048 位长的向量中字节元素的个数。</p></td>
<td>1 位</td>
<td>16 位</td>
</tr>
</tbody>
</table>

表 B1-5

</div>

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>BJMYH</sub>  
<div id="bjmyh">

规范的全 FALSE 计数式谓词编码的元素计数为零，反转位为 0，元素大小字段为 `0b0000`。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>JGSYR</sub>  
<div id="jgsyr">

规范的全 TRUE 计数式谓词编码的元素计数为零，反转位为 1，元素大小字段为由生成该编码的指令决定的非零值。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YCRMW</sub>  
<div id="ycrmw">

如果有效 SVE 向量长度（Effective SVE vector length，VL）大于 128 位，则生成计数式谓词编码的指令会将第 16 位及更高的位置零。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SGVTC</sub>  
<div id="sgvtc">

如果 VL 大于 128 位，则消费计数式谓词编码的指令会忽略第 16 位及更高的位。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YSTVC</sub>  
<div id="ystvc">

消费计数式谓词编码的指令使用元素计数字段中计数 VL 乘以四的字节数所需的最低有效位。该指令忽略元素计数字段中更高的有效位。<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-5-Vector-predication?lang=en#tbl_beigabjba3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-5-Vector-predication?lang=en#tbl_beigabjba3">表 B1-6</a> 给出了 VL = 512 位、字节大小元素情形下的一个示例：

<div>

<table id="tbl_beigabjba3">
<caption>表 B1-6</caption>
<thead>
<tr class="header">
<th><p>Bit[15]</p>
<p>反转</p></th>
<th><p>Bits[14:(LSZ+1)]</p>
<p>元素计数</p></th>
<th><p>Bits[LSZ:0]</p>
<p>元素大小</p></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>1 位</td>
<td><p>4 个保留位，bits[14:11]。指令忽略这些位。</p>
<p>2 个位，bits[10:9]。指令忽略这些位。</p>
<p>8 个计数位，bits[8:1]。指令使用这些位。</p>
<p>8 个计数位可计数 256 个元素，即四个 512 位长的向量中字节元素的个数。</p></td>
<td>1 位</td>
</tr>
</tbody>
</table>

表 B1-6

</div>

</div>

</div>

另见：

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-2-Registers-in-AArch64-Execution-state?lang=en#beicccdhg2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-2-Registers-in-AArch64-Execution-state?lang=en#beicccdhg2">P0-P15</a>。

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-2-Configurable-SVE-vector-lengths?lang=en#beijgdghi3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-2-Configurable-SVE-vector-lengths?lang=en#beijgdghi3">可配置的 SVE 向量长度</a>。

###### B1.4.5.3 SVE 谓词化指令

<div class="documents-inline-definition-list">

I <sub>VKHDR</sub>  
<div id="vkhdr">

如果一条指令支持谓词化，则称其为谓词化指令（predicated instruction）。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FNFRN</sub>  
<div id="fnfrn">

用于确定谓词化指令的活动元素（Active element）的谓词操作数称为控制谓词（Governing predicate）。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>SVYXB</sub>  
<div id="svyxb">

没有控制谓词操作数、且隐式地将所有其他向量和谓词元素视为活动元素的指令称为非谓词化指令（unpredicated instruction）。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KNKBN</sub>  
<div id="knkbn">

许多谓词化指令只能使用 P0-P7 作为控制谓词。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LZVFJ</sub>  
<div id="lzvfj">

当某个控制谓词元素为 TRUE 时，其他向量或谓词操作数中对应的元素是活动元素。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CNFLG</sub>  
<div id="cnflg">

当某个控制谓词元素为 FALSE 时，其他向量或谓词操作数中对应的元素是非活动元素（Inactive element）。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CBYJH</sub>  
<div id="cbyjh">

谓词化指令处理活动元素。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LDXSF</sub>  
<div id="ldxsf">

谓词化指令不处理非活动元素。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GJLPZ</sub>  
<div id="gjlpz">

非谓词化指令处理其向量或谓词操作数中的所有元素。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WLQBD</sub>  
<div id="wlqbd">

当一条谓词化指令写入向量目标寄存器或谓词目标寄存器时，会发生以下情况之一：

- 目标寄存器中的非活动元素被置零。

- 目标寄存器中的非活动元素保持其先前的值。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QBHRN</sub>  
<div id="qbhrn">

当目标寄存器中的非活动元素被置零时，执行的是清零式谓词化（Zeroing predication）。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YPYRF</sub>  
<div id="ypyrf">

当目标寄存器中的非活动元素保持其先前的值时，执行的是合并式谓词化（Merging predication）。

</div>

</div>
