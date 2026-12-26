##### ​D7.4.3 Restrictions on the effects of
speculation

##### D7.4.3 Restrictions on the effects of speculation

<div class="documents-inline-definition-list">

R <sub>KLWFT</sub>  
<div id="klwft">

The MECID System registers are associated with the respective translation regime.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PMLCM</sub>  
<div id="pmlcm">

The PE does not use configured MECID values from MECID System registers for speculative memory accesses for any translation regime that is out-of-context. For speculative memory accesses, the architecture requires all of the following:

- When executing at EL3 or EL2, the PE must not use the registers associated with the EL1&0 translation regime.

- When executing at EL3 the PE must not use the registers associated with the EL2 or EL2&0 translation regimes.

</div>

</div>
