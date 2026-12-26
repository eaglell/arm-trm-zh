#### ​D9.6 GPT
formats

#### D9.6 GPT formats

<div class="documents-inline-definition-list">

R <sub>QKHMJ</sub>  
<div id="qkhmj">

The in-memory structure that describes the association of physical granules with PA spaces is the *Granule Protection Table* (GPT).

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PZSYC</sub>  
<div id="pzsyc">

For implementations that choose to do so for area or performance reasons, the architecture permits caching of GPT information in a TLB.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JLXZV</sub>  
<div id="jlxzv">

A successful GPT lookup resolves an input PA to the GPI for that address.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TRVSY</sub>  
<div id="trvsy">

A GPT descriptor is one of a Table, Block, Contiguous, or Granules descriptor.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JXNXP</sub>  
<div id="jxnxp">

A GPT descriptor is eight bytes.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BQHPD</sub>  
<div id="bqhpd">

All structures in the GPT are little-endian.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KFVNY</sub>  
<div id="kfvny">

All GPT entries are naturally-aligned in memory.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VXNGT</sub>  
<div id="vxngt">

The GPT has two levels of lookup.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TRCQY</sub>  
<div id="trcqy">

All valid entries in a level 0 GPT are GPT Block or GPT Table descriptors.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TXFXH</sub>  
<div id="txfxh">

A level 0 GPT entry that is not a GPT Block or GPT Table descriptor is invalid.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DCTFM</sub>  
<div id="dctfm">

All valid entries in a level 1 GPT are GPT Contiguous or GPT Granules descriptors.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TPBZN</sub>  
<div id="tpbzn">

A level 1 GPT entry that is not a GPT Contiguous or GPT Granules descriptor is invalid.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XNKFZ</sub>  
<div id="xnkfz">

A GPT entry is invalid if any of the following are true:

- A field in the entry is configured with an encoding marked as reserved.

- A bit location in the entry marked as <span class="small">RES0</span> is nonzero.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>VRKNJ</sub>  
<div id="vrknj">

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_rme_gdi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_rme_gdi">FEAT_RME_GDI</a> is implemented, the check of validity on level 1 GPT entries is performed on pairs of entries. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D9-The-Granule-Protection-Check-Mechanism/-D9-4-GPC-faults?lang=en#mdsec_gpc_faults" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D9-The-Granule-Protection-Check-Mechanism/-D9-4-GPC-faults?lang=en#mdsec_gpc_faults">GPC faults</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XJKRS</sub>  
<div id="xjkrs">

This is to increase the probability of detecting errors relating to a loss of integrity of the memory holding the GPT.

</div>

</div>
