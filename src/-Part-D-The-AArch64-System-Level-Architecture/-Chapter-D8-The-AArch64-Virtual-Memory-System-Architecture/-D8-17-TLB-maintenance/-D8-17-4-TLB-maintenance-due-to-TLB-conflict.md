##### ​D8.17.4 TLB maintenance due to TLB
conflict

##### D8.17.4 TLB maintenance due to TLB conflict

<div class="documents-inline-definition-list">

R <sub>BLRKC</sub>  
<div id="blrkc">

If multiple TLB entries translate the same address, then the `ALL` or `VMALL` form of a TLB maintenance instruction that targets the given translation regime is guaranteed to remove all TLB entries within that regime.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JCCRT</sub>  
<div id="jccrt">

All of the following instructions are guaranteed to remove the TLB entries associated with a conflict:

- For the EL1&0 translation regime, when stage 2 translations are in use, either `VMALLS12E1` or `ALLE1`.

- For the EL1&0 translation regime, when stage 2 translations are not in use, either `VMALLE1` or `ALLE1`.

- For the EL2&0 translation regime, either `VMALLE1` or `ALLE2`.

- For the EL2 translation regime, `ALLE2`.

- For the EL3 translation regime, `ALLE3`.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GRVDR</sub>  
<div id="grvdr">

If multiple TLB entries translate the same address, then the minimum set of TLB maintenance operations required to guarantee all TLB entries associated with that address and translation regime have been invalidated is <span class="small">IMPLEMENTATION DEFINED</span>.

</div>

</div>
