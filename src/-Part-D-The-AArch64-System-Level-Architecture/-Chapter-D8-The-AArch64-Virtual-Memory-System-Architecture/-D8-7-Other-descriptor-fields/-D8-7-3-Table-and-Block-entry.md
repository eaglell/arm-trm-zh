##### ​D8.7.3
Table and Block entry

##### D8.7.3 Table and Block entry

<div class="documents-inline-definition-list">

R <sub>DFJNG</sub>  
<div id="dfjng">

All statements in this section require implementation of <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_bbml1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_bbml1">FEAT_BBML1</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PJZBK</sub>  
<div id="pjzbk">

The nT bit is supported in the following descriptors:

- VMSAv8-64 Block descriptors.

- VMSAv9-128 descriptors, when the SKL field in that descriptor is not 0.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XPRKH</sub>  
<div id="xprkh">

Setting the nT bit in a Table descriptor or Block descriptor guarantees that, when changing the table or block size, Memory Effects whose addresses are translated by the translation table entry do not break coherency, ordering guarantees or uniprocessor semantics, or fail to clear the Exclusives monitors.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MRRPW</sub>  
<div id="mrrpw">

When using a Table descriptor or Block descriptor with the nT bit set to 1, all of the following apply:

- It is <span class="small">IMPLEMENTATION DEFINED</span> whether a Translation fault is generated.

- If a Translation fault is not generated, a TLB conflict abort can be generated.

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-17-TLB-maintenance/-D8-17-3-Support-levels-for-changing-table-or-block-size?lang=en#mdsec_support_levels_for_changing_block_size" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-17-TLB-maintenance/-D8-17-3-Support-levels-for-changing-table-or-block-size?lang=en#mdsec_support_levels_for_changing_block_size">Support levels for changing table or block size</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DXRJK</sub>  
<div id="dxrjk">

If the nT bit in a Table descriptor or Block descriptor is 1, then the translation performance can be significantly impacted.

</div>

</div>
