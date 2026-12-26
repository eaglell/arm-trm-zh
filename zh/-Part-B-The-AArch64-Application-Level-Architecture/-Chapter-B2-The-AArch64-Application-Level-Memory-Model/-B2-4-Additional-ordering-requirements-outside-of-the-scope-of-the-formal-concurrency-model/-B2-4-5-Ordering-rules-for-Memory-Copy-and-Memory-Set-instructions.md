##### ​B2.4.5 Memory Copy 与 Memory Set 指令的排序规则

##### B2.4.5 Memory Copy 与 Memory Set 指令的排序规则

对于由 Memory Copy 与 Memory Set 指令产生的显式内存效应（Explicit Memory Effects），Arm 内存模型并未放宽。

以下适用于由一条 Memory Copy 指令产生的显式内存效应：

- 从由 Xs 寻址的虚拟地址（VA）的显式内存读取效应 E<sub>1</sub>，到由 Xd 寻址的 VA 的显式内存写入效应 E<sub>2</sub>，存在内在顺序依赖（Intrinsic Order Dependency）。

> #### 注
>
> 架构未规定以下两者之间的内在顺序：由 Xs 寻址的虚拟地址（VA）转换而来的位置（L）的显式内存读取效应 E<sub>1</sub>，以及由 Xd 寻址的 VA 以外的虚拟地址转换而来的 L 的显式内存写入效应 E<sub>2</sub>。
