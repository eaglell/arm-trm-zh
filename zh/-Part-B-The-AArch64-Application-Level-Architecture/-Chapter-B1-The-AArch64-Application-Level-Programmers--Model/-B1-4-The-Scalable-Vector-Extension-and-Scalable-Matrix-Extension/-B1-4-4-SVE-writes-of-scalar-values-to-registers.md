##### ​B1.4.4 SVE 将标量值写入寄存器

##### B1.4.4 SVE 将标量值写入寄存器

<div class="documents-inline-definition-list">

I <sub>ZDLGD</sub>  
<div id="zdlgd">

某些 SVE 指令会生成一个标量结果，并将其写入 AArch64 通用寄存器或向量寄存器的 element\[0\]。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HNVTM</sub>  
<div id="hnvtm">

当一条 SVE 指令生成宽度为 N 位的标量结果时，该指令将结果放置在目标寄存器的位 \[N-1:0\] 中。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QCLSH</sub>  
<div id="qclsh">

当一条 SVE 指令生成宽度为 N 位的标量结果，且 N 小于目标寄存器的最大可访问宽度 RW 时，该指令将目标寄存器的位 \[RW-1:N\] 置零。

</div>

</div>
