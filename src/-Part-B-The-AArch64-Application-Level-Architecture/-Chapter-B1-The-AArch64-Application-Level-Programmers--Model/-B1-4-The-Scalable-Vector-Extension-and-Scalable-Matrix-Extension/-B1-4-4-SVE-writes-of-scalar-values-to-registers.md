##### ​B1.4.4 SVE writes of scalar values to
registers

##### B1.4.4 SVE writes of scalar values to registers

<div class="documents-inline-definition-list">

I <sub>ZDLGD</sub>  
<div id="zdlgd">

Certain SVE instructions generate a scalar result that is written to an AArch64 general-purpose register or to element\[0\] of a vector register.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HNVTM</sub>  
<div id="hnvtm">

When an SVE instruction generates a scalar result of width N bits, the instruction places the result in bits \[N-1:0\] of the destination register.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QCLSH</sub>  
<div id="qclsh">

When an SVE instruction generates a scalar result of width N bits, and N is less than the maximum accessible destination register width RW, the instruction sets bits \[RW-1:N\] of the destination register to zero.

</div>

</div>
