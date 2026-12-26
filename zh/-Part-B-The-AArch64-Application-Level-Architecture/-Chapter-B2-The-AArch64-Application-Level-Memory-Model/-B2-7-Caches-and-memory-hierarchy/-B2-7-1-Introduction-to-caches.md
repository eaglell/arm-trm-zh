##### ​B2.7.1 缓存简介

##### B2.7.1 缓存简介

缓存（cache）是一块高速存储器，其中包含若干条目（entry），每个条目由以下部分组成：

- 主存地址信息，通常称为*标签（tag）*。

- 相关联的数据。

缓存提高了内存访问的平均速度。缓存机制利用了两个局部性原理：

空间局部性（Spatial locality）  
对一个<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location">位置</a>（Location）的访问，很可能后跟对相邻<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location">位置</a>的访问。该原理的示例有：

- 顺序指令执行。

- 访问某个数据结构。

时间局部性（Temporal locality）  
对某一内存区域的访问，很可能在短时间内被重复。该原理的一个示例是软件循环的执行。

为了尽量减少所存储的控制信息量，空间局部性特性将若干个位置归并在同一标签之下。这种逻辑块通常称为*缓存行（cache line）*。当数据被加载到缓存中后，后续加载和存储的访问时间会缩短，从而带来整体性能上的收益。对缓存中已有信息的访问称为*缓存命中（cache hit）*，其他访问则称为*缓存缺失（cache miss）*。

通常，缓存是自我管理的，更新自动发生。每当 PE 访问一个可缓存的内存位置时，都会检查缓存。若该访问为缓存命中，则访问在缓存中进行。否则，访问直接作用于内存。通常，在进行这种访问时会分配一个缓存位置，并将缓存行从内存加载进来。Arm 架构允许不同的缓存拓扑和访问策略，只要它们符合本手册所述的内存一致性模型。

缓存带来了一些潜在的问题，主要因为：

- 内存访问可能发生在程序员预期之外的时间。

- 一个数据项可能保存在多个物理位置。
