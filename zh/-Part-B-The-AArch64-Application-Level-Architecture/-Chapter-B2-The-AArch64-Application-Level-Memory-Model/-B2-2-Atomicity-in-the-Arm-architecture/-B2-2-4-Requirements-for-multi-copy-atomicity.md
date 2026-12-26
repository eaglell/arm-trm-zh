##### ​B2.2.4 多拷贝原子性的要求

##### B2.2.4 多拷贝原子性的要求

对于 Normal 内存，不要求写入是多拷贝原子的。

对于 Device 内存，不要求写入是多拷贝原子的。

Arm 内存模型是<a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#bgbjdcjhi0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#bgbjdcjhi0">其他多拷贝原子（Other-multi-copy atomic）</a>的。更多信息参见 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-9-Definition-of-an-Architecturally-Allowed-Execution?lang=en#chdbcfgj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-9-Definition-of-an-Architecturally-Allowed-Execution?lang=en#chdbcfgj">外部可见性要求</a>。
