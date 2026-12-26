##### ​B2.3.9 架构允许执行的定义

##### B2.3.9 架构允许执行的定义

架构允许的执行（Architecturally Allowed Execution）必须满足*外部可见性要求（External visibility requirement）*，该要求以一个称为*有序先于（Ordered-before）*的排序关系来表述。不满足外部可见性要求的执行是架构禁止的执行（Architecturally Forbidden Execution）。

<span id="chdgejgh">有序先于</span>  
如果以下之一成立，则效应 E<sub>1</sub> *有序先于*效应 E<sub>2</sub>：

- E<sub>1</sub> 硬件要求有序先于（Hardware-required-ordered-before）E<sub>2</sub>。

- E<sub>1</sub> 被 E<sub>2</sub> 观察（Observed-by）。

- 以下全部成立：

  - E<sub>1</sub> 有序先于 E<sub>3</sub>。

  - E<sub>3</sub> 有序先于 E<sub>2</sub>。

<span id="chdbcfgj">外部可见性要求</span>  
外部可见性要求定义如下：架构允许的执行不得在有序先于关系中呈现出环。

特别地，对于有序先于效应 E<sub>2</sub> 的效应 E<sub>1</sub>，外部可见性要求规定 E<sub>2</sub> 不被 E<sub>1</sub> 观察。
