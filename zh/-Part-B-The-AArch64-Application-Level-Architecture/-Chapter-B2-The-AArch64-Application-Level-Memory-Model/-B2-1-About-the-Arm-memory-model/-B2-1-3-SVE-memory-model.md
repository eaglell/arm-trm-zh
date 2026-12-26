##### ​B2.1.3 SVE 内存模型

##### B2.1.3 SVE 内存模型

<div class="documents-inline-definition-list">

I <sub>CZFSY</sub>  
<div id="czfsy">

SVE 带谓词（predicated）的内存操作具有一个向量元素大小（vector element size）和一个内存元素访问大小（memory element access size）。向量元素大小指定从向量读取以及写入向量的数据。内存元素访问大小指定从内存读取以及写入内存的数据量。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TJQJF</sub>  
<div id="tjqjf">

向量元素大小与内存元素访问大小不需要具有相同的值。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LGGHH</sub>  
<div id="lgghh">

每个内存元素都有一个与之关联的元素地址。

</div>

</div>

SVE 还在以下方面影响行为：

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-2-Atomicity-in-the-Arm-architecture/-B2-2-1-Requirements-for-single-copy-atomicity?lang=en#chddcbcc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-2-Atomicity-in-the-Arm-architecture/-B2-2-1-Requirements-for-single-copy-atomicity?lang=en#chddcbcc">单拷贝原子性的要求</a>。

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-4-Additional-ordering-requirements-outside-of-the-scope-of-the-formal-concurrency-model/-B2-4-6-SVE-memory-ordering-relaxations?lang=en#chdfefihg3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-4-Additional-ordering-requirements-outside-of-the-scope-of-the-formal-concurrency-model/-B2-4-6-SVE-memory-ordering-relaxations?lang=en#chdfefihg3">SVE 内存排序松弛</a>。

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-8-Alignment-support/-B2-8-2-Alignment-of-data-accesses?lang=en#chdedcajg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-8-Alignment-support/-B2-8-2-Alignment-of-data-accesses?lang=en#chdedcajg9">单寄存器或多寄存器的加载或存储</a>。

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-9-Endian-support/-B2-9-3-Data-endianness?lang=en#chdddjeac6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-9-Endian-support/-B2-9-3-Data-endianness?lang=en#chdddjeac6">SVE 操作中的字节序</a>。

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-2-Device-memory?lang=en#chdhjfdeh6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-2-Device-memory?lang=en#chdhjfdeh6">访问 Device 内存的 SVE 加载与存储</a>。
