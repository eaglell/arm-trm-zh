##### ​B2.3.3 Tag-check 内在先于

##### B2.3.3 Tag-check 内在先于

Tag-check 先于  
如果以下全部成立，则效应 E<sub>1</sub> *Tag-check 先于（Tag-check-before）*效应 E<sub>2</sub>：

- E<sub>1</sub> 是隐式标签内存读取效应（Implicit Tag Memory Read Effect）。

- 从 E<sub>1</sub> 到 E<sub>3</sub> 存在内在数据依赖（Intrinsic Data Dependency）。

- E<sub>3</sub> 是分支效应（Branching Effect）。

- 从 E<sub>3</sub> 到 E<sub>2</sub> 存在内在控制依赖（Intrinsic Control Dependency）。

- 以下之一成立：

  - E<sub>2</sub> 是显式内存效应（Explicit Memory Effect）。

  - E<sub>2</sub> 是 TagCheck 故障效应。

Tag-check 内在先于  
如果以下全部成立，则效应 E<sub>1</sub> *Tag-check 内在先于（Tag-check-intrinsically-before）*效应 E<sub>2</sub>：

- E<sub>1</sub> Tag-check 先于 E<sub>2</sub>。

- E<sub>2</sub> 不是显式内存读取效应（Explicit Memory Read Effect）。
