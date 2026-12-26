##### ​B2.1.4 SME 内存模型

##### B2.1.4 SME 内存模型

<div class="documents-inline-definition-list">

R <sub>BQSCG</sub>  
<div id="bqscg">

SME 加载/存储内存访问遵循与 SVE 加载/存储内存访问相同的规则。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WWVYJ</sub>  
<div id="wwvyj">

当 PE 处于 *Streaming SVE 模式*时，Advanced SIMD&FP 指令在以下方面存在松弛：

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-4-Additional-ordering-requirements-outside-of-the-scope-of-the-formal-concurrency-model/-B2-4-7-Streaming-SVE-mode-memory-ordering-relaxations?lang=en#chdhfgjjc2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-4-Additional-ordering-requirements-outside-of-the-scope-of-the-formal-concurrency-model/-B2-4-7-Streaming-SVE-mode-memory-ordering-relaxations?lang=en#chdhfgjjc2">Streaming SVE 模式内存排序松弛</a>。

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-2-Device-memory?lang=en#chdeagdhg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-2-Device-memory?lang=en#chdeagdhg9">访问 Device 内存的 Streaming SVE 模式加载与存储</a>。

</div>

</div>
