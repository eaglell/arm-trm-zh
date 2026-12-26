##### ​B1.3.2 SVE 对 PSTATE N、Z、C 和 V
条件标志的使用

##### B1.3.2 SVE 对 PSTATE N、Z、C 和 V 条件标志的使用

<div class="documents-inline-definition-list">

I <sub>WYXLS</sub>  
<div id="wyxls">

本节描述 SVE 特有的 PSTATE 用法。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YZYCQ</sub>  
<div id="yzycq">

PSTATE N、Z、C 和 V 条件标志可由以下任意一种更新：

- 生成谓词结果并根据该结果的值更新 PSTATE N、Z、C 和 V 条件标志的 SVE 指令。

- 根据其谓词源寄存器或 FFR 中的值更新 PSTATE N、Z、C 和 V 条件标志的 SVE 指令：

  - PTEST。

  - RDFFRS（谓词化）。

- 根据其通用源寄存器中的值更新 PSTATE N、Z、C 和 V 条件标志的 SVE 指令：

  - CTERMEQ。

  - CTERMNE。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TPXTF</sub>  
<div id="tpxtf">

对于 SVE 谓词化置标志指令，在设置 PSTATE N、Z、C 和 V 条件标志时，指令的*控制谓词*（Governing predicate）决定哪些谓词元素被视为活动元素。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QJBRW</sub>  
<div id="qjbrw">

对于 SVE 非谓词化置标志指令，在设置 PSTATE N、Z、C 和 V 条件标志时，所有谓词元素都被视为活动元素。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZMRXC</sub>  
<div id="zmrxc">

除非指令描述中另有规定，SVE 置标志指令按如下方式更新 PSTATE N、Z、C 和 V 条件标志：

<div>

| 标志 | SVE 名称 | SVE 解释                                                                   |
|------|----------|----------------------------------------------------------------------------|
| N    | First    | 若*首个活动元素*为 TRUE 则置 1，否则清 0。                                  |
| Z    | None     | 若任意*活动元素*为 TRUE 则清 0，否则置 1。                                  |
| C    | Not last | 若*最后的活动元素*为 TRUE 则清 0，否则置 1。                                |
| V    | \-       | 清 0。                                                                      |

</div>

</div>

</div>
