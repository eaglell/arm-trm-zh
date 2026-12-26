##### ​B1.2.1 FFR，首故障寄存器

##### B1.2.1 FFR，首故障寄存器

<div class="documents-inline-definition-list">

R <sub>TRLWH</sub>  
<div id="trlwh">

SVE 有一个专用的首故障寄存器（First Fault Register），名为 FFR。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XPLQW</sub>  
<div id="xplqw">

FFR 捕获一系列 SVE First-fault 和 Non-fault 向量加载指令的累积故障状态。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CPQQN</sub>  
<div id="cpqqn">

FFR 与谓词寄存器具有相同的大小和格式。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PBWPM</sub>  
<div id="pbwpm">

FFR 是一个特殊用途寄存器（Special-purpose register）。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CGHCK</sub>  
<div id="cghck">

使用 `SETFFR` 指令可将 FFR 中在当前异常级别可访问的所有位初始化为 1。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WZJVT</sub>  
<div id="wzjvt">

FFR 中的位会作为被抑制访问或被抑制故障的结果被间接置 0，该访问或故障对应于 SVE First-fault 或 Non-fault 向量加载的某个*活动元素*（Active element）。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BZLJG</sub>  
<div id="bzljg">

FFR 中的位绝不会因向量加载指令而被置 1。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XLZQY</sub>  
<div id="xlzqy">

在 `SETFFR` 指令之后执行一个或多个 SVE First-fault 或 Non-fault 加载、且中间没有任何 `WRFFR` 指令的序列之后，FFR 包含一个单调谓词值（monotonic predicate value）。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>SRDGX</sub>  
<div id="srdgx">

单调谓词值是指从谓词元素 0 开始，由零个或多个 TRUE 元素、且其后仅有零个或多个 FALSE 元素组成的值。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TQMTV</sub>  
<div id="tqmtv">

FFR 中的 TRUE 元素指示可能包含从内存加载的有效数据的最短连续元素序列。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GHFRQ</sub>  
<div id="ghfrq">

唯一直接读取 FFR 的指令是：

- `RDFFR`。

- `RDFFRS`。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LHBRN</sub>  
<div id="lhbrn">

唯一直接写入 FFR 的指令是：

- `WRFFR`。

- `SETFFR`。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DTHXN</sub>  
<div id="dthxn">

`WRFFR` 指令要求其源谓词包含单调谓词值。如果源不是单调谓词值，则 FFR 中的结果值为 <span class="small">UNKNOWN</span>。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XXMMP</sub>  
<div id="xxmmp">

对 FFR 的所有直接和间接读写都相对于其他指令按程序顺序发生，无需显式同步。

</div>

</div>
