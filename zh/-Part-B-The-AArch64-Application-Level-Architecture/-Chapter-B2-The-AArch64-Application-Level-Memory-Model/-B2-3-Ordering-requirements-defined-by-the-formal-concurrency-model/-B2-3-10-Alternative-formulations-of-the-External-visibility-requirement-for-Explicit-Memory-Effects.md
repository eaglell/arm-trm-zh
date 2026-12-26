##### ​B2.3.10 显式内存效应外部可见性
要求的替代表述

##### B2.3.10 显式内存效应外部可见性要求的替代表述

###### B2.3.10.1 附加排序关系

Single-copy-atomic-ordered-before（单副本原子有序先于）  
若以下所有条件均成立，则内存读效应 E<sub>1</sub> *single-copy-atomic-ordered-before*（单副本原子有序先于）另一个内存读效应 E<sub>2</sub>：

- E<sub>1</sub> 与 E<sub>2</sub> 属于同一单副本原子（single-copy-atomic）分组。

- E<sub>1</sub> 从内存读取（Reads-from-memory）一个内存写效应 E<sub>3</sub>。

- E<sub>1</sub> 和 E<sub>3</sub> 来自不同的处理单元（Processing Element）。

- E<sub>2</sub> 从内存读取一个内存写效应 E<sub>4</sub>。

- E<sub>2</sub> 和 E<sub>4</sub> 来自同一处理单元。

###### B2.3.10.2 显式内存效应的外部完成要求

*显式内存效应的外部完成要求*（External completion requirement for Explicit Memory Effects）是在仅涉及显式内存效应的语境下，对外部可见性要求的一种替代表述方式。

Completes-before（完成先于）顺序是一个全序，对应于内存效应在系统内完成的顺序。若以下条件之一成立，则效应 E<sub>1</sub> 和 E<sub>2</sub> 在 Completes-before 顺序中构成单个条目：

- 以下所有条件均成立：

  - E<sub>1</sub> 是一个内存写效应。

  - E<sub>2</sub> 是一个内存写效应。

  - E<sub>1</sub> 与 E<sub>2</sub> 属于同一单副本原子分组。

- 以下所有条件均成立：

  - E<sub>1</sub> 是一个内存读效应。

  - E<sub>2</sub> 是一个内存读效应。

  - E<sub>1</sub> 与 E<sub>2</sub> 属于同一单副本原子分组。

  - E<sub>1</sub> 从内存读取一个内存写效应 E<sub>3</sub>。

  - E<sub>1</sub> 和 E<sub>3</sub> 来自不同的处理单元。

  - E<sub>2</sub> 从内存读取一个内存写效应 E<sub>4</sub>。

  - E<sub>2</sub> 和 E<sub>4</sub> 来自不同的处理单元。

- 以下所有条件均成立：

  - E<sub>1</sub> 是一个内存读效应。

  - E<sub>2</sub> 是一个内存读效应。

  - E<sub>1</sub> 与 E<sub>2</sub> 属于同一单副本原子分组。

  - E<sub>1</sub> 从内存读取一个内存写效应 E<sub>3</sub>。

  - E<sub>1</sub> 和 E<sub>3</sub> 来自同一处理单元。

  - E<sub>2</sub> 从内存读取一个内存写效应 E<sub>4</sub>。

  - E<sub>2</sub> 和 E<sub>4</sub> 来自同一处理单元。

  - E<sub>3</sub> 与 E<sub>4</sub> 属于同一单副本原子分组。

所有其他内存读效应在 Completes-before 顺序中构成各自独立的条目。

Completes-before（完成先于）  
若内存读或写效应 E<sub>1</sub> 在 *Completes-before* 顺序中出现在 E<sub>2</sub> 之前，则 E<sub>1</sub> completes-before（完成先于）内存读或写效应 E<sub>2</sub>。

从 Completes-before 顺序推导 Reads-from-memory 和一致性顺序  
Reads-from-memory 关系可以通过指定每个内存读效应从哪个内存写效应获得其值，而从 Completes-before 顺序推导出来。具体而言，对于一个内存读效应 E<sub>1</sub>，以下条件之一必须成立：

- 若以下所有条件均成立：

  - 存在一个内存写效应 E<sub>2</sub>。

  - E<sub>1</sub> 是 E<sub>2</sub> 的局部内存读后继（Local memory read successor）。

  - E<sub>1</sub> Completes-before E<sub>2</sub>。

  - 在 Completes-before 顺序中，E<sub>2</sub> 与一个在程序顺序上位于 E<sub>1</sub> 之前的、对同一位置（Same Location）的显式内存读效应 E<sub>4</sub> 之间，不存在对同一位置的内存写效应 E<sub>3</sub>。

  则必然有 E<sub>1</sub> Reads-from-memory E<sub>2</sub>。

- 若以下所有条件均成立：

  - 存在一个内存写效应 E<sub>2</sub>（可能表示向该位置写入初始值）。

  - E<sub>2</sub> 和 E<sub>1</sub> 针对同一位置。

  - E<sub>2</sub> Completes-before E<sub>1</sub>。

  - E<sub>2</sub> Completes-before 某个内存写效应 E<sub>3</sub> 且 E<sub>1</sub> 是 E<sub>3</sub> 的局部内存读后继，这一情况不成立。

  - 在 Completes-before 顺序中，E<sub>2</sub> 与 E<sub>1</sub> 之间不存在对同一位置的内存写效应 E<sub>4</sub>。

  - 在 Completes-before 顺序中，E<sub>2</sub> 与一个在程序顺序上位于 E<sub>1</sub> 之前的、对同一位置的内存读效应 E<sub>6</sub> 之间，不存在对同一位置的内存写效应 E<sub>5</sub>。

  则必然有 E<sub>1</sub> Reads-from-memory E<sub>2</sub>。

一致性顺序（Coherence order）可以通过令对一个内存位置的各内存写效应的一致性顺序为这些内存写效应在 Completes-before 顺序中出现的顺序，而从 Completes-before 顺序推导出来。因此，每个内存位置的最终值由 Completes-before 顺序中对每个位置的最后一个内存写效应决定。如果某个位置不存在这样的内存写效应，则最终值为该位置的初始值。

显式内存效应的外部完成要求  
显式内存效应的外部完成要求规定：若以下陈述之一为真，则内存效应 E<sub>1</sub> 必须 Completes-before 内存效应 E<sub>2</sub>：

- E<sub>1</sub> 局部硬件要求有序先于（Locally-hardware-required-ordered-before）E<sub>2</sub>。

- E<sub>1</sub> 是一个内存读效应，E<sub>2</sub> 是一个内存读效应，且 E<sub>1</sub> single-copy-atomic-ordered-before E<sub>2</sub>。

###### B2.3.10.3 显式内存效应的外部全局完成要求

*显式内存效应的外部全局完成要求*（External global completion requirement for Explicit Memory Effects）是在仅涉及显式内存效应的语境下，对外部可见性要求的一种替代表述方式。

Globally-completes-before（全局完成先于）顺序是一个全序，对应于内存效应在系统内完成的顺序。若以下条件之一成立，则效应 E<sub>1</sub> 和 E<sub>2</sub> 在 Globally-completes-before 顺序中构成单个条目：

- 以下所有条件均成立：

  - E<sub>1</sub> 是一个内存写效应。

  - E<sub>2</sub> 是一个内存写效应。

  - E<sub>1</sub> 与 E<sub>2</sub> 属于同一单副本原子分组。

- 以下所有条件均成立：

  - E<sub>1</sub> 是一个内存读效应。

  - E<sub>2</sub> 是一个内存读效应。

  - E<sub>1</sub> 与 E<sub>2</sub> 属于同一单副本原子分组。

  - E<sub>1</sub> 从内存读取一个内存写效应 E<sub>3</sub>。

  - E<sub>1</sub> 和 E<sub>3</sub> 来自不同的处理单元。

  - E<sub>2</sub> 从内存读取一个内存写效应 E<sub>4</sub>。

  - E<sub>2</sub> 和 E<sub>4</sub> 来自不同的处理单元。

- 以下所有条件均成立：

  - E<sub>1</sub> 是一个内存读效应。

  - E<sub>2</sub> 是一个内存读效应。

  - E<sub>1</sub> 与 E<sub>2</sub> 属于同一单副本原子分组。

  - E<sub>1</sub> 从内存读取一个内存写效应 E<sub>3</sub>。

  - E<sub>1</sub> 和 E<sub>3</sub> 来自同一处理单元。

  - E<sub>2</sub> 从内存读取一个内存写效应 E<sub>4</sub>。

  - E<sub>2</sub> 和 E<sub>4</sub> 来自同一处理单元。

  - E<sub>3</sub> 与 E<sub>4</sub> 属于同一单副本原子分组。

所有其他内存读效应在 Globally-completes-before 顺序中构成各自独立的条目。

Globally-completes-before（全局完成先于）  
若内存读或写效应 E<sub>1</sub> 在 Globally-completes-before 顺序中出现在 E<sub>2</sub> 之前，则 E<sub>1</sub> *Globally-completes-before*（全局完成先于）内存读或写效应 E<sub>2</sub>。

从 Globally-completes-before 顺序推导 Reads-from-memory 和一致性顺序  
Reads-from-memory 关系可以通过指定每个内存读效应从哪个内存写效应获得其值，而从 Globally-completes-before 顺序推导出来。具体而言，对于一个内存读效应 E<sub>1</sub>，若以下所有条件均成立，则必然有：

- 存在一个内存写效应 E<sub>2</sub>（可能表示向该位置写入初始值）。

- E<sub>2</sub> Globally-completes-before E<sub>1</sub>。

- E<sub>1</sub> 和 E<sub>2</sub> 针对同一位置。

- 在 Globally-completes-before 顺序中，E<sub>2</sub> 与 E<sub>1</sub> 之间不存在对同一位置的内存写效应 E<sub>3</sub>。

- 在 Globally-completes-before 顺序中，E<sub>2</sub> 与一个在程序顺序上位于 E<sub>1</sub> 之前的、对同一位置的显式内存读效应 E<sub>5</sub> 之间，不存在对同一位置的内存写效应 E<sub>4</sub>。

则必然有 E<sub>1</sub> Reads-from-memory E<sub>2</sub>。

一致性顺序可以通过令对一个内存位置的各内存写效应的一致性顺序为这些内存写效应在 Globally-completes-before 顺序中出现的顺序，而从 Globally-completes-before 顺序推导出来。因此，每个内存位置的最终值由 Globally-completes-before 顺序中对每个位置的最后一个内存写效应决定。如果某个位置不存在这样的内存写效应，则最终值为该位置的初始值。

外部全局完成要求  
外部全局完成要求规定：若以下陈述之一为真，则内存效应 E<sub>1</sub> 必须 Globally-completes-before 内存效应 E<sub>2</sub>：

- E<sub>1</sub> 局部硬件要求有序先于 E<sub>2</sub>，且以下条件之一成立：

  - E<sub>1</sub> 是一个内存写效应。

  - E<sub>1</sub> 是一个内存读效应，且以下条件之一成立：

    - E<sub>1</sub> 从内存读取一个内存写效应 E<sub>3</sub>，且 E<sub>1</sub> 和 E<sub>3</sub> 来自不同的处理单元，或者。

    - E<sub>1</sub> 从内存读取一个内存写效应 E<sub>3</sub>，E<sub>1</sub> 和 E<sub>3</sub> 来自同一处理单元，且 E<sub>3</sub> 局部硬件要求有序先于 E<sub>2</sub>。

- E<sub>1</sub> 是一个内存读效应，E<sub>2</sub> 是一个内存读效应，且 E<sub>1</sub> single-copy-atomic-ordered-before E<sub>2</sub>。
