##### ​B2.3.2 内在依赖关系

##### B2.3.2 内在依赖关系

内在依赖（Intrinsic Dependency）如下：

内在数据依赖（Intrinsic Data Dependency）  
当且仅当以下所有条件均成立时，存在从效应 E<sub>1</sub> 到效应 E<sub>2</sub> 的*内在数据依赖*：

- E<sub>1</sub> 是一个内在分支效应（Intrinsic Branching Effect），这一情况不成立。

- E<sub>1</sub> 和 E<sub>2</sub> 由同一条指令 `I` 生成。

- 该指令 `I` 的指令语义表明，E<sub>1</sub> 产生的值被 E<sub>2</sub> 消费。

> #### 注
>
> 即使在内在数据依赖可能被认为是假依赖（false dependency）的情况下，此规则也适用。

内在控制依赖（Intrinsic Control Dependency）  
当且仅当以下所有条件均成立时，存在从效应 E<sub>1</sub> 到效应 E<sub>2</sub> 的*内在控制依赖*：

- E<sub>1</sub> 是一个内在分支效应。

- E<sub>1</sub> 和 E<sub>2</sub> 由同一条指令 `I` 生成。

- 该指令 `I` 的指令语义表明，E<sub>2</sub> 的生成是有条件的，并且基于 E<sub>1</sub> 的判定结果。

内在顺序依赖（Intrinsic Order Dependency）  
当且仅当以下所有条件均成立时，存在从效应 E<sub>1</sub> 到效应 E<sub>2</sub> 的*内在顺序依赖*：

- E<sub>1</sub> 是一个内存效应（Memory Effect）。

- E<sub>1</sub> 和 E<sub>2</sub> 由同一条指令 `I` 生成。

- 该指令 `I` 的指令语义表明，E<sub>1</sub> 在 E<sub>2</sub> 之前生成。

- 存在从 E<sub>1</sub> 到 E<sub>2</sub> 的内在数据依赖，这一情况不成立。

- 存在从 E<sub>1</sub> 到 E<sub>2</sub> 的内在控制依赖，这一情况不成立。

- E<sub>2</sub> 是一个内存效应。

下文列出了其内在依赖属于内存模型形式化过程中出现的特殊情形的指令。这并不排除未来出现其他特殊情形的可能性。

###### B2.3.2.1 条件选择指令

以下内容适用于由 `CSEL` X<sub>d</sub>,X<sub>n</sub>,X<sub>m</sub>, cond 生成的效应

当条件 `cond` 为真时，以下所有条件均成立：

- Dt<sub>1</sub>：存在从 `PSTATE.NZCV` 的寄存器读效应到与条件 `cond` 对应的内在分支效应的内在数据依赖。

- Ct<sub>1</sub>：存在从检查条件 `cond` 的内在分支效应到 X<sub>n</sub> 的寄存器读效应的内在控制依赖。

- Dt<sub>2</sub>：存在从 X<sub>n</sub> 的寄存器读效应到 X<sub>d</sub> 的寄存器写效应的内在数据依赖。

当条件 `cond` 为假时，以下所有条件均成立：

- Df<sub>1</sub>：存在从 `PSTATE.NZCV` 的寄存器读效应到与条件 `cond` 对应的内在分支效应的内在数据依赖。

- Cf<sub>1</sub>：存在从与条件 `cond` 对应的内在分支效应到 X<sub>m</sub> 的寄存器读效应的内在控制依赖。

- Df<sub>1</sub>：存在从 X<sub>m</sub> 的寄存器读效应到 X<sub>d</sub> 的寄存器写效应的内在数据依赖。

###### B2.3.2.2 比较并交换指令

以下内容适用于由 `CAS` X<sub>s</sub>,X<sub>t</sub>,\[X<sub>n</sub>\] 生成的效应：

当由 X<sub>n</sub> 寻址的内存位置 x 的值不等于 X<sub>s</sub> 的值时，以下条件之一成立：

- D<sub>1</sub>：存在从 X<sub>n</sub> 的寄存器读效应到由 X<sub>n</sub> 寻址的内存位置 x 的显式内存读效应的内在数据依赖。

- D<sub>2</sub>：存在从由 X<sub>n</sub> 寻址的内存位置 x 的显式内存读效应到检查内存位置 x 的内容是否等于寄存器 X<sub>s</sub> 的内容的内在分支效应的内在数据依赖。

- D<sub>3</sub>：存在从 X<sub>s</sub> 的寄存器读效应到检查内存位置 x 的内容是否等于寄存器 X<sub>s</sub> 的内容的内在分支效应的内在数据依赖。

- Df<sub>1</sub>：存在从由 X<sub>n</sub> 寻址的内存位置 x 的显式内存读效应到 X<sub>s</sub> 的寄存器写效应的内在数据依赖。

当由 X<sub>n</sub> 寻址的内存位置 x 的值等于 X<sub>s</sub> 的值时，以下条件之一成立：

- 以下所有条件均成立：

  - D<sub>1</sub>：存在从 X<sub>n</sub> 的寄存器读效应到由 X<sub>n</sub> 寻址的内存位置 x 的显式内存读效应的内在数据依赖。

  - D<sub>2</sub>：存在从由 X<sub>n</sub> 寻址的内存位置 x 的显式内存读效应到检查内存位置 x 的内容是否等于寄存器 X<sub>s</sub> 的内容的内在分支效应的内在数据依赖。

  - D<sub>3</sub>：存在从 X<sub>s</sub> 的寄存器读效应到检查内存位置 x 的内容是否等于寄存器 X<sub>s</sub> 的内容的内在分支效应的内在数据依赖。

  - Ds<sub>1</sub>：存在从 X<sub>n</sub> 的寄存器读效应到由 X<sub>n</sub> 寻址的内存位置 x 的显式内存写效应的内在数据依赖。

  - Ds<sub>2</sub>：存在从 X<sub>t</sub> 的寄存器读效应到由 X<sub>n</sub> 寻址的内存位置 x 的显式内存写效应的内在数据依赖。

  - Cs<sub>1</sub>：存在从检查内存位置 x 的内容是否等于寄存器 X<sub>s</sub> 的内容的内在分支效应到由 X<sub>n</sub> 寻址的内存位置 x 的显式内存写效应的内在控制依赖。

  - Ds<sub>31</sub>：存在从由 X<sub>n</sub> 寻址的内存位置 x 的显式内存读效应到 X<sub>s</sub> 的寄存器写效应的内在数据依赖。

- 以下所有条件均成立：

  - D<sub>1</sub>：存在从 X<sub>n</sub> 的寄存器读效应到由 X<sub>n</sub> 寻址的内存位置 x 的显式内存读效应的内在数据依赖。

  - D<sub>2</sub>：存在从由 X<sub>n</sub> 寻址的内存位置 x 的显式内存读效应到检查内存位置 x 的内容是否等于寄存器 X<sub>s</sub> 的内容的内在分支效应的内在数据依赖。

  - D<sub>3</sub>：存在从 X<sub>s</sub> 的寄存器读效应到检查内存位置 x 的内容是否等于寄存器 X<sub>s</sub> 的内容的内在分支效应的内在数据依赖。

  - Ds<sub>1</sub>：存在从 X<sub>n</sub> 的寄存器读效应到由 X<sub>n</sub> 寻址的内存位置 x 的显式内存写效应的内在数据依赖。

  - Ds<sub>2</sub>：存在从 X<sub>t</sub> 的寄存器读效应到由 X<sub>n</sub> 寻址的内存位置 x 的显式内存写效应的内在数据依赖。

  - Cs<sub>1</sub>：存在从检查内存位置 x 的内容是否等于寄存器 X<sub>s</sub> 的内容的内在分支效应到由 X<sub>n</sub> 寻址的内存位置 x 的显式内存写效应的内在控制依赖。

  - Ds<sub>3</sub>：存在从 X<sub>s</sub> 的寄存器读效应到 X<sub>s</sub> 的寄存器写效应的内在数据依赖。

  - Cs<sub>2</sub>：存在从检查内存位置 x 的内容是否等于寄存器 X<sub>s</sub> 的内容的内在分支效应到 X<sub>s</sub> 的寄存器写效应的内在控制依赖。

###### B2.3.2.3 交换指令

以下所有条件适用于由 `SWP` X<sub>s</sub>, X<sub>t</sub>,\[X<sub>n</sub>\] 指令生成的效应：

- D<sub>1</sub>：存在从 X<sub>n</sub> 的寄存器读效应到由 X<sub>n</sub> 寻址的内存位置 x 的显式内存读效应的内在数据依赖。

- D<sub>2</sub>：存在从 X<sub>n</sub> 的寄存器读效应到由 X<sub>n</sub> 寻址的内存位置 x 的显式内存写效应的内在数据依赖。

- O<sub>1</sub>：存在从由 X<sub>n</sub> 寻址的内存位置 x 的显式内存读效应到由 X<sub>n</sub> 寻址的内存位置 x 的显式内存写效应的内在顺序依赖。

- D<sub>3</sub>：存在从由 X<sub>n</sub> 寻址的内存位置 x 的显式内存读效应到 X<sub>t</sub> 的寄存器写效应的内在数据依赖。

- D<sub>4</sub>：存在从 X<sub>s</sub> 的寄存器读效应到由 X<sub>n</sub> 寻址的内存位置 x 的显式内存写效应的内在数据依赖。

###### B2.3.2.4 带链接分支到寄存器指令

以下所有条件适用于由 `BLR` X<sub>n</sub> 指令生成的效应：

- D<sub>1</sub>：存在从 X<sub>n</sub> 的寄存器读效应到该指令的分支效应（Branching Effect）的内在数据依赖。

###### B2.3.2.5 MTE 检查指令

如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2">FEAT_MTE2</a>，经检查的 `LDR` X<sub>t</sub>,\[X<sub>n</sub>\] 指令具有以下附加依赖：

当标签检查错误（Tag Check Fault）被配置为产生同步异常时，以下条件之一成立：

- 若逻辑地址标签（Logical Address Tag）等于分配标签（Allocation Tag），则以下所有条件均成立：

  - Dst<sub>1</sub>：存在从由 X<sub>n</sub> 寻址的内存位置 x 的标签位置 x 的隐式标签内存读效应到检查 x 的分配标签是否等于 X<sub>n</sub> 中的逻辑地址标签的内在分支效应的内在数据依赖。

  - Cst<sub>1</sub>：存在从检查 x 的分配标签是否等于 X<sub>n</sub> 中的逻辑地址标签的内在分支效应到由 X<sub>n</sub> 寻址的内存位置 x 的显式内存读效应的内在控制依赖。

- 若逻辑地址标签不等于分配标签，则以下所有条件均成立：

  - Dsf<sub>1</sub>：存在从由 X<sub>n</sub> 寻址的内存位置 x 的标签位置 x 的隐式标签内存读效应到检查 x 的分配标签是否等于 X<sub>n</sub> 中的逻辑地址标签的内在分支效应的内在数据依赖。

  - Csf<sub>1</sub>：存在从检查 x 的分配标签是否等于 X<sub>n</sub> 中的逻辑地址标签的内在分支效应到标签检查错误效应（TagCheck Fault Effect）的内在控制依赖。

当标签检查错误被配置为不产生同步异常时，以下条件之一成立：

- 若逻辑地址标签等于分配标签，则以下所有条件均成立：

  - Dat<sub>1</sub>：存在从由 X<sub>n</sub> 寻址的内存位置 x 的标签位置 x 的隐式标签内存读效应到检查 x 的分配标签是否等于 X<sub>n</sub> 中的逻辑地址标签的内在分支效应的内在数据依赖。

  - Cat<sub>1</sub>：存在从检查 x 的分配标签是否等于 X<sub>n</sub> 中的逻辑地址标签的内在分支效应到空效应（empty Effect）的内在控制依赖。

- 若逻辑地址标签不等于分配标签，则以下所有条件均成立：

  - Daf<sub>1</sub>：存在从由 X<sub>n</sub> 寻址的内存位置 x 的标签位置 x 的隐式标签内存读效应到检查 x 的分配标签是否等于 X<sub>n</sub> 中的逻辑地址标签的内在分支效应的内在数据依赖。

  - Caf<sub>1</sub>：存在从检查 x 的分配标签是否等于 X<sub>n</sub> 中的逻辑地址标签的内在分支效应到标签检查错误效应的内在控制依赖。
