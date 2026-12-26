##### ​B1.4.3 Treatment of SVE scalable vector
registers

##### B1.4.3 Treatment of SVE scalable vector registers

<div class="documents-inline-definition-list">

I <sub>GKWYJ</sub>  
<div id="gkwyj">

Unless an instruction description states otherwise, SVE instructions treat an SVE scalable vector register as containing one or more *vector elements* of equal size.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CDKJQ</sub>  
<div id="cdkjq">

SVE instructions can process vector elements in parallel, unless an instruction description states otherwise.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CJZLM</sub>  
<div id="cjzlm">

If the order of operations performed by an SVE instruction on vector or predicate elements has observable significance, elements are processed in increasing element number order.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KHDBN</sub>  
<div id="khdbn">

When an SVE instruction treats an SVE scalable vector register as containing multiple vector elements, the element size is encoded in the opcode of the instruction. The element size is 8, 16, 32, 64, or 128 bits.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WKYLB</sub>  
<div id="wkylb">

When the *Effective SVE vector length* (VL) at the current Exception level is greater than 128 bits, any AArch64 instruction that writes to a 128-bit SIMD&FP register, V0-V31, sets bits \[VL-1:128\] to zero.

</div>

</div>
