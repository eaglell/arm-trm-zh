##### ​B2.3.6 依赖关系

##### B2.3.6 依赖关系

<span id="mm_dependency_through_registers_and_memory">通过寄存器和内存的依赖（Dependency through registers and memory）</span>  
若以下条件之一成立，则存在从效应（Effect）E<sub>1</sub> 到效应 E<sub>2</sub> 的*通过寄存器和内存的依赖*：

- 以下所有条件均成立：

  - E<sub>1</sub> 并非由 Store-Exclusive 指令作为成功的 Load-Exclusive/Store-Exclusive 对的一部分而生成，这一情况不成立。

  - E<sub>2</sub> 是 E<sub>1</sub> 的局部寄存器读后继（Local register read successor）。

- E<sub>2</sub> 是 E<sub>1</sub> 的局部内存读后继（Local memory read successor）。

- 存在从 E<sub>1</sub> 到 E<sub>2</sub> 的内在数据依赖（Intrinsic Data Dependency）。

- 以下所有条件均成立：

  - 存在从 E<sub>1</sub> 到 E<sub>3</sub> 的通过寄存器和内存的依赖。

  - 存在从 E<sub>3</sub> 到 E<sub>2</sub> 的通过寄存器和内存的依赖。

<span id="mm_data_dependency">数据依赖（Data dependency）</span>  
若以下所有条件均成立，则存在从效应 E<sub>1</sub> 到效应 E<sub>2</sub> 的*数据依赖*：

- E<sub>1</sub> 是一个显式内存读效应（Explicit Memory Read Effect）。

- 存在从 E<sub>1</sub> 到 E<sub>3</sub> 的通过寄存器和内存的依赖。

- E<sub>1</sub> 在程序顺序（program order）上位于 E<sub>3</sub> 之前。

- E<sub>3</sub> 是一个寄存器读效应（Register Read Effect）。

- 存在从 E<sub>3</sub> 到 E<sub>2</sub> 的内在数据依赖。

- 生成 E<sub>3</sub> 和 E<sub>2</sub> 的指令的语义表明，E<sub>3</sub> 产生的值被用于 E<sub>2</sub> 所写数据值的计算。

- E<sub>2</sub> 是一个显式内存写效应（Explicit Memory Write Effect）。

<span id="mm_address_dependency">地址依赖（Address dependency）</span>  
若以下所有条件均成立，则存在从效应 E<sub>1</sub> 到效应 E<sub>2</sub> 的*地址依赖*：

- E<sub>1</sub> 是一个显式内存读效应。

- 存在从 E<sub>1</sub> 到 E<sub>3</sub> 的通过寄存器和内存的依赖。

- E<sub>1</sub> 在程序顺序上位于 E<sub>3</sub> 之前。

- E<sub>3</sub> 是一个寄存器读效应。

- 存在从 E<sub>3</sub> 到 E<sub>2</sub> 的内在数据依赖。

- 生成 E<sub>3</sub> 和 E<sub>2</sub> 的指令的语义表明，E<sub>3</sub> 产生的值被用于 E<sub>2</sub> 的位置（Location）地址的计算。

- 以下条件之一成立：

  - E<sub>2</sub> 是一个显式内存效应（Explicit Memory Effect）。

  - E<sub>2</sub> 是一个隐式标签内存读效应（Implicit Tag Memory Read Effect）。

  - E<sub>2</sub> 是一个隐式 TTD 内存效应（Implicit TTD Memory Effect）。

  - E<sub>2</sub> 是一个 TLBI 效应（TLBI Effect）。

  - E<sub>2</sub> 是一个 DC CVAU 效应（DC CVAU Effect）。

  - E<sub>2</sub> 是一个 IC IVAU 效应（IC IVAU Effect）。

<span id="mm_control_dependency">控制依赖（Control dependency）</span>  
若以下所有条件均成立，则存在从效应 E<sub>1</sub> 到效应 E<sub>2</sub> 的*控制依赖*：

- E<sub>1</sub> 是一个显式内存读效应。

- 存在从 E<sub>1</sub> 到 E<sub>3</sub> 的通过寄存器和内存的依赖。

- E<sub>1</sub> 在程序顺序上位于 E<sub>3</sub> 之前。

- E<sub>3</sub> 是一个寄存器读效应。

- 存在从 E<sub>3</sub> 到 E<sub>4</sub> 的内在数据依赖。

- E<sub>4</sub> 是一个条件分支效应（Conditional Branching Effect）。

- E<sub>4</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

<span id="mm_pick_dependency_through_registers_and_memory">通过寄存器和内存的 Pick 依赖（Pick dependency through registers and memory）</span>  
若以下条件之一成立，则存在从效应 E<sub>1</sub> 到效应 E<sub>2</sub> 的*通过寄存器和内存的 Pick 依赖*：

- 存在从 E<sub>1</sub> 到 E<sub>2</sub> 的通过寄存器和内存的依赖。

- 存在从 E<sub>1</sub> 到 E<sub>2</sub> 的内在控制依赖（Intrinsic Control Dependency）。

- 以下所有条件均成立：

  - 存在从 E<sub>1</sub> 到 E<sub>3</sub> 的通过寄存器和内存的 Pick 依赖。

  - 存在从 E<sub>3</sub> 到 E<sub>2</sub> 的通过寄存器和内存的 Pick 依赖。

<span id="mm_pick_basic_dependency">Pick 基本依赖（Pick Basic dependency）</span>  
若以下所有条件均成立，则存在从效应 E<sub>1</sub> 到效应 E<sub>2</sub> 的*Pick 基本依赖*：

- E<sub>1</sub> 是一个显式内存读效应。

- 存在从 E<sub>1</sub> 到 E<sub>2</sub> 的通过寄存器和内存的 Pick 依赖。

<span id="mm_pick_data_dependency">Pick 数据依赖（Pick Data dependency）</span>  
若以下所有条件均成立，则存在从效应 E<sub>1</sub> 到效应 E<sub>2</sub> 的*Pick 数据依赖*：

- E<sub>1</sub> 是一个显式内存读效应。

- 存在从 E<sub>1</sub> 到 E<sub>3</sub> 的通过寄存器和内存的 Pick 依赖。

- E<sub>1</sub> 在程序顺序上位于 E<sub>3</sub> 之前。

- E<sub>3</sub> 是一个寄存器读效应。

- 以下条件之一成立：

  - 存在从 E<sub>3</sub> 到 E<sub>2</sub> 的内在数据依赖。

  - 以下所有条件均成立：

    - 存在从 E<sub>3</sub> 到 E<sub>4</sub> 的内在数据依赖。

    - 存在从 E<sub>4</sub> 到 E<sub>2</sub> 的内在控制依赖。

- 生成 E<sub>3</sub> 和 E<sub>2</sub> 的指令的语义表明，E<sub>3</sub> 产生的值被用于 E<sub>2</sub> 所写数据值的计算。

- E<sub>2</sub> 是一个显式内存写效应。

<span id="mm_pick_address_dependency">Pick 地址依赖（Pick Address dependency）</span>  
若以下所有条件均成立，则存在从效应 E<sub>1</sub> 到效应 E<sub>2</sub> 的*Pick 地址依赖*：

- E<sub>1</sub> 是一个显式内存读效应。

- 存在从 E<sub>1</sub> 到 E<sub>3</sub> 的通过寄存器和内存的 Pick 依赖。

- E<sub>1</sub> 在程序顺序上位于 E<sub>3</sub> 之前。

- E<sub>3</sub> 是一个寄存器读效应。

- 存在从 E<sub>3</sub> 到 E<sub>2</sub> 的内在数据依赖。

- 生成 E<sub>3</sub> 和 E<sub>2</sub> 的指令的语义表明，E<sub>3</sub> 产生的值被用于 E<sub>2</sub> 的位置地址的计算。

- 以下条件之一成立：

  - E<sub>2</sub> 是一个显式内存效应。

  - E<sub>2</sub> 是一个隐式标签内存读效应。

  - E<sub>2</sub> 是一个隐式 TTD 内存效应。

  - E<sub>2</sub> 是一个 TLBI 效应。

  - E<sub>2</sub> 是一个 DC CVAU 效应。

  - E<sub>2</sub> 是一个 IC IVAU 效应。

<span id="mm_pick_control_dependency">Pick 控制依赖（Pick Control dependency）</span>  
若以下所有条件均成立，则存在从效应 E<sub>1</sub> 到效应 E<sub>2</sub> 的*Pick 控制依赖*：

- E<sub>1</sub> 是一个显式内存读效应。

- 存在从 E<sub>1</sub> 到 E<sub>3</sub> 的通过寄存器和内存的 Pick 依赖。

- E<sub>1</sub> 在程序顺序上位于 E<sub>3</sub> 之前。

- E<sub>3</sub> 是一个寄存器读效应。

- 存在从 E<sub>3</sub> 到 E<sub>4</sub> 的内在数据依赖。

- E<sub>4</sub> 是一个条件分支效应。

- E<sub>4</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

<span id="mm_pick_dependency">Pick 依赖（Pick dependency）</span>  
若以下所有条件均成立，则存在从效应 E<sub>1</sub> 到效应 E<sub>2</sub> 的*Pick 依赖*：

- 以下条件之一成立：

  - 存在从 E<sub>1</sub> 到 E<sub>2</sub> 的 Pick 基本依赖。

  - 存在从 E<sub>1</sub> 到 E<sub>2</sub> 的 Pick 地址依赖。

  - 存在从 E<sub>1</sub> 到 E<sub>2</sub> 的 Pick 数据依赖。

  - 存在从 E<sub>1</sub> 到 E<sub>2</sub> 的 Pick 控制依赖。

- E<sub>1</sub> 和 E<sub>2</sub> 并非由同一条指令生成，这一情况不成立。
