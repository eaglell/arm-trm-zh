##### ​B1.4.3 SVE 可伸缩向量寄存器的处理方式

##### B1.4.3 SVE 可伸缩向量寄存器的处理方式

<div class="documents-inline-definition-list">

I <sub>GKWYJ</sub>  
<div id="gkwyj">

除非指令描述另有说明，SVE 指令将 SVE 可伸缩向量寄存器视为包含一个或多个大小相同的向量元素（vector element）。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CDKJQ</sub>  
<div id="cdkjq">

除非指令描述另有说明，SVE 指令可以并行地处理向量元素。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CJZLM</sub>  
<div id="cjzlm">

如果一条 SVE 指令对向量元素或谓词元素所执行操作的顺序具有可观察的意义，则元素按元素编号递增的顺序处理。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KHDBN</sub>  
<div id="khdbn">

当一条 SVE 指令将 SVE 可伸缩向量寄存器视为包含多个向量元素时，元素大小编码在该指令的操作码（opcode）中。元素大小为 8、16、32、64 或 128 位。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WKYLB</sub>  
<div id="wkylb">

当当前异常级别的有效 SVE 向量长度（Effective SVE vector length，VL）大于 128 位时，任何写入 128 位 SIMD&FP 寄存器 V0-V31 的 AArch64 指令都会将位 \[VL-1:128\] 置零。

</div>

</div>
