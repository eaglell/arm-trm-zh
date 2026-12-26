##### ​B2.3.4 转换内在先于

##### B2.3.4 转换内在先于

内在直接数据依赖  
如果以下全部成立，则从效应 E<sub>1</sub> 到效应 E<sub>2</sub> 存在*内在直接数据依赖（Intrinsic Direct Data Dependency）*：

- 从 E<sub>1</sub> 到 E<sub>2</sub> 存在内在数据依赖（Intrinsic Data Dependency）。

- 并非以下全部成立：

  - 从 E<sub>1</sub> 到 E<sub>3</sub> 存在内在数据依赖。

  - E<sub>3</sub> 是内存效应（Memory Effect）。

  - 从 E<sub>3</sub> 到 E<sub>2</sub> 存在内在数据依赖。

转换内在先于  
如果以下全部成立，则效应 E<sub>1</sub> *转换内在先于（Translation-intrinsically-before）*效应 E<sub>2</sub>：

- E<sub>1</sub> 是隐式 TTD 内存读取效应（Implicit TTD Memory Read Effect）。

- 从 E<sub>1</sub> 到 E<sub>3</sub> 存在内在直接数据依赖。

- E<sub>3</sub> 是分支效应（Branching Effect）。

- 从 E<sub>3</sub> 到 E<sub>2</sub> 存在内在控制依赖（Intrinsic Control Dependency）。

- 以下之一成立：

  - E<sub>2</sub> 是显式内存效应（Explicit Memory Effect）。

  - E<sub>2</sub> 是隐式标签内存读取效应（Implicit Tag Memory Read Effect）。

  - E<sub>2</sub> 是 MMU 故障效应。

  - E<sub>2</sub> 是 TagCheck 故障效应。
