#### ​D10.3
Memory region tagging types

#### D10.3 Memory region tagging types

<div class="documents-inline-definition-list">

R <sub>SWGZW</sub>  
<div id="swgzw">

A *memory region tagging type* is one of the following:

- *Tagged* if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2">FEAT_MTE2</a> is implemented.

- *Canonically Tagged* if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_canonical_tags" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_canonical_tags">FEAT_MTE_CANONICAL_TAGS</a> is implemented.

- *Untagged*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JJRJP</sub>  
<div id="jjrjp">

The *memory region tagging type* for a memory access is:

- *Tagged* if all of the following are true:

  - <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2">FEAT_MTE2</a> is implemented.

  - *Allocation Tag Access* is enabled for the memory region. For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D10-The-Memory-Tagging-Extension/-D10-5-Allocation-Tag-Access-controls?lang=en#babjcfbef6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D10-The-Memory-Tagging-Extension/-D10-5-Allocation-Tag-Access-controls?lang=en#babjcfbef6">Allocation Tag Access controls</a>.

  - The stage 1 attributes define the *Tagged* attribute.

  - The combined effects of stage 1 and stage 2 translations define the memory attributes as Normal memory, Inner and Outer Write-Back, Non-Transient, Read-Allocate and Write-Allocate.

- *Otherwise it is Canonically Tagged* if all of the following are true:

  - <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_canonical_tags" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_canonical_tags">FEAT_MTE_CANONICAL_TAGS</a> is implemented.

  - Allocation Tag Access is enabled for the memory access.

  - *Canonical Tagging* is enabled for the memory region.

  - The stage 1 attributes do not define the *Tagged* attribute.

- Otherwise it is <span class="small">CONSTRAINED UNPREDICTABLE</span> if it is *Canonically Tagged* or *Untagged* if all of the following are true:

  - <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_canonical_tags" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_canonical_tags">FEAT_MTE_CANONICAL_TAGS</a> is implemented.

  - Allocation Tag Access is enabled for the memory access.

  - *Canonical Tagging* is enabled for the memory region.

  - The stage 1 attributes define the *Tagged* attribute.

  - The combined effects of stage 1 and stage 2 translations do not define the memory attributes as Normal memory, Inner and Outer Write-Back, Non-Transient, Read-Allocate and Write-Allocate.

- Otherwise it is *Untagged*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XNJXP</sub>  
<div id="xnjxp">

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_canonical_tags" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_canonical_tags">FEAT_MTE_CANONICAL_TAGS</a> is implemented, *Canonical Tagging* is configured by the following controls:

- If the stage 1 translation supports two VA ranges, <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.MTX*n*.

- If the stage 1 translation supports a single VA range, <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.MTX.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GCCBJ</sub>  
<div id="gccbj">

For the purpose of determining the *memory region tagging type* for a memory region, an unprivileged access generated by an unprivileged memory access instruction is treated as if the access is at EL0.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YSLYC</sub>  
<div id="yslyc">

If the *memory region tagging type* for a memory region is:

- *Tagged*, then all of the following are true:

  - For the EL1&0 translation regime:

    - If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.DC is 0 and the stage 1 translation assigns the Non-shareable attribute, then it is <span class="small">IMPLEMENTATION DEFINED</span> whether the memory region is treated as Tagged or Untagged.

    - If the combined stage 1 and stage 2 Shareability attributes are Non-shareable, then it is <span class="small">IMPLEMENTATION DEFINED</span> whether the memory region is treated as Tagged or Untagged.

  - For a translation regime other than EL1&0:

    - If the stage 1 translation assigns the Non-shareable attribute, then it is <span class="small">IMPLEMENTATION DEFINED</span> whether the memory region is treated as Tagged or Untagged.

  - If <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.C is 0 for a memory access, it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether the memory region is treated as *Tagged* or *Untagged*.

- *Canonically Tagged*, then all of the following are true:

  - For the EL1&0 translation regime:

    - If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.DC is 0 and the stage 1 translation assigns the Non-shareable attribute, then it is <span class="small">IMPLEMENTATION DEFINED</span> whether the memory region is treated as Canonically tagged or Untagged.

    - If the combined stage 1 and stage 2 Shareability attributes are Non-shareable, then it is <span class="small">IMPLEMENTATION DEFINED</span> whether the memory region is treated as Canonically tagged or Untagged.

  - For a translation regime other than EL1&0:

    - If the stage 1 translation assigns the Non-shareable attribute, then it is <span class="small">IMPLEMENTATION DEFINED</span> whether the memory region is treated as Canonically tagged or Untagged.

  - <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.C has no effect on whether the memory region is treated as *Canonically Tagged*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QZXCY</sub>  
<div id="qzxcy">

To ensure consistent behavior, software can set <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.ATA to 0 when <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.C is 0.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WNMML</sub>  
<div id="wnmml">

For a read of an *Allocation Tag* all of the following are true:

- If the read is from an *Untagged* memory region:

  - The read returns the value `0b0000`.

  - All effects of the access other than the read of the *Allocation Tag* from memory occur.

  - The read is permitted to generate an External abort if a read of data at the same VA would generate an External abort.

- If the read is from a *Canonically Tagged* memory region:

  - For a translation regime where stage 1 translation supports two VA ranges, the read returns the value:

    - `0b0000`, if the VA, bit\[55\], is 0.

    - `0b1111`, if the VA, bit\[55\], is 1.

  - For a translation regime where stage 1 translation supports a single VA range, the read returns the value `0b0000`.

  - All effects of the access other than the read of the *Allocation Tag* from memory occur.

  - The read is permitted to generate an External abort if a read of data at the same VA would generate an External abort.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VBFYY</sub>  
<div id="vbfyy">

For a write of an *Allocation Tag* all of the following are true:

- If the write is to an *Untagged* memory region:

  - The write does not modify the *Allocation Tag* in memory.

  - All effects of the access other than the write of the *Allocation Tag* to memory occur.

- If the write is to a *Canonically Tagged* memory region, the write generates a stage 1 Permission fault with <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx">ESR_ELx</a>.TnD set to 1, if the stage 1 of translation is enabled.

</div>

</div>
