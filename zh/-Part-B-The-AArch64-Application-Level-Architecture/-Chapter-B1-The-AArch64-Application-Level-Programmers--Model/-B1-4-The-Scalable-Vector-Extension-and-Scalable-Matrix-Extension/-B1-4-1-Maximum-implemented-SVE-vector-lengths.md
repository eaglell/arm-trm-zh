##### ​B1.4.1 已实现的最大 SVE 向量长度

##### B1.4.1 已实现的最大 SVE 向量长度

<div class="documents-inline-definition-list">

R <sub>QSVCQ</sub>  
<div id="qsvcq">

对于 SVE 可伸缩向量寄存器 Z0-Z31，存在以下 <span class="small">IMPLEMENTATION DEFINED</span> 向量长度：

- 已实现的最大流式 SVE 向量长度（Maximum implemented Streaming SVE vector length）。

- 已实现的最大非流式 SVE 向量长度（Maximum implemented Non-streaming SVE vector length）。

对于每个 <span class="small">IMPLEMENTATION DEFINED</span> 向量长度，以下条件全部适用：

- 架构定义的最小最大长度为 128 位。

- 架构定义的最大最大长度为 2048 位。

- 该长度是 2 的幂。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GZRPL</sub>  
<div id="gzrpl">

架构不要求已实现的最大流式 SVE 向量长度大于或等于已实现的最大非流式 SVE 向量长度。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>SGCVT</sub>  
<div id="sgcvt">

在本架构规范使用术语已实现的最大 SVE 向量长度（Maximum implemented SVE vector length）时，其含义为：

- 当 PE 处于流式 SVE 模式（Streaming SVE mode）时，指已实现的最大流式 SVE 向量长度。

- 否则，指已实现的最大非流式 SVE 向量长度。

</div>

</div>

另见：

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-2-Registers-in-AArch64-Execution-state?lang=en#beifadjbg4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-2-Registers-in-AArch64-Execution-state?lang=en#beifadjbg4">Z0-Z31</a>。

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-2-Configurable-SVE-vector-lengths?lang=en#beijgdghi3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-2-Configurable-SVE-vector-lengths?lang=en#beijgdghi3">可配置的 SVE 向量长度</a>。
