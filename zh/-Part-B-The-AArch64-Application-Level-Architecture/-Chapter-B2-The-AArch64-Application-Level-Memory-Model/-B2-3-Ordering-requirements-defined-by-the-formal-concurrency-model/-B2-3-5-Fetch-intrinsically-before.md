##### ​B2.3.5 取指内在先于

##### B2.3.5 取指内在先于

如果以下全部成立，则效应 E<sub>1</sub> *取指内在先于（Fetch-intrinsically-before）*效应 E<sub>2</sub>：

- E<sub>1</sub> 是隐式指令内存读取效应（Implicit Instruction Memory Read Effect）。

- 从 E<sub>1</sub> 到 E<sub>3</sub> 存在内在数据依赖（Intrinsic Data Dependency）。

- E<sub>3</sub> 是分支效应（Branching Effect）。

- 以下之一成立：

  - 从 E<sub>3</sub> 到 E<sub>2</sub> 存在内在控制依赖（Intrinsic Control Dependency）。

  - 以下全部成立：

    - 从 E<sub>3</sub> 到 E<sub>4</sub> 存在内在控制依赖。

    - 从 E<sub>4</sub> 到 E<sub>2</sub> 存在内在数据依赖。
