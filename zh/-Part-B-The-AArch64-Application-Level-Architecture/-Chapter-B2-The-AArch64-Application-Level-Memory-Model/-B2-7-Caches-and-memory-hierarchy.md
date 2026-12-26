#### ​B2.7 缓存与内存层次结构

#### B2.7 缓存与内存层次结构

内存系统的实现在很大程度上依赖于微架构，因此内存系统的许多细节都是 <span class="small">IMPLEMENTATION DEFINED</span>。Arm 架构定义了到内存系统的应用级接口，其中包括具有多级缓存（cache）的层次化内存系统。本节描述该系统的应用级视图。本节包含以下小节：

<div>

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-7-Caches-and-memory-hierarchy/-B2-7-1-Introduction-to-caches?lang=en#chdbhdee" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-7-Caches-and-memory-hierarchy/-B2-7-1-Introduction-to-caches?lang=en#chdbhdee">缓存简介</a>

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-7-Caches-and-memory-hierarchy/-B2-7-2-Memory-hierarchy?lang=en#chdfijci" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-7-Caches-and-memory-hierarchy/-B2-7-2-Memory-hierarchy?lang=en#chdfijci">内存层次结构</a>

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-7-Caches-and-memory-hierarchy/-B2-7-3-Application-level-access-to-functionality-related-to-caches?lang=en#chdgbcai" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-7-Caches-and-memory-hierarchy/-B2-7-3-Application-level-access-to-functionality-related-to-caches?lang=en#chdgbcai">对缓存相关功能的应用级访问</a>

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-7-Caches-and-memory-hierarchy/-B2-7-4-Implication-of-caches-for-the-application-programmer?lang=en#chddafcd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-7-Caches-and-memory-hierarchy/-B2-7-4-Implication-of-caches-for-the-application-programmer?lang=en#chddafcd">缓存对应用程序员的含义</a>

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-7-Caches-and-memory-hierarchy/-B2-7-5-Prefetching-into-cache?lang=en#chdhjeab" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-7-Caches-and-memory-hierarchy/-B2-7-5-Prefetching-into-cache?lang=en#chdhjeab">预取到缓存</a>

</div>
