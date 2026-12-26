##### ​B2.2.2 单拷贝原子访问的属性

##### B2.2.2 单拷贝原子访问的属性

一条具有单拷贝原子性的内存访问指令具有以下属性：

1.  对于一对重叠的单拷贝原子存储指令，其中一个存储产生的所有重叠写入都一致性后于（Coherence-after）另一个存储产生的相应重叠写入。

2.  对于与一个单拷贝原子存储指令 S<sub>2</sub> 重叠的单拷贝原子加载指令 L<sub>1</sub>，如果 L<sub>1</sub> 产生的某个重叠读取<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#chdfbjic" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#chdfbjic">读取自</a>（Reads-from）S<sub>2</sub> 产生的某个重叠写入，则 S<sub>2</sub> 产生的任何重叠写入都不一致性后于 L<sub>1</sub> 产生的相应重叠读取。

更多信息参见 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model?lang=en#beifddeh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model?lang=en#beifddeh">形式并发模型定义的排序要求</a>。
