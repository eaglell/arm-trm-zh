##### ​D8.15.1
MMU fault types

##### D8.15.1 MMU fault types

<div class="documents-inline-definition-list">

R <sub>YLSQG</sub>  
<div id="ylsqg">

All of the following <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault">MMU fault</a> types are supported, and there are no other MMU fault types:

- Alignment fault caused by the memory type on a data access. For more information, see <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-8-Alignment-support?lang=en#chdidcci" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-8-Alignment-support?lang=en#chdidcci">Alignment support</a>.

- Translation fault.

- Address size fault.

- Synchronous External abort on a translation table walk.

- Access flag fault.

- Permission fault.

- TLB conflict abort.

- *Granule Protection Check* fault (GPC fault). For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D9-The-Granule-Protection-Check-Mechanism/-D9-4-GPC-faults?lang=en#mdsec_gpc_faults" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D9-The-Granule-Protection-Check-Mechanism/-D9-4-GPC-faults?lang=en#mdsec_gpc_faults">GPC faults</a>.

- <span class="small">IMPLEMENTATION DEFINED</span> <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault">MMU fault</a> (Unsupported Exclusive or Atomic access).

<!-- -->

<!-- -->

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GKZPW</sub>  
<div id="gkzpw">

When an attempt to access Device memory generates an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault">MMU fault</a>, no memory access occurs.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TQDJS</sub>  
<div id="tqdjs">

If the memory attributes cannot be determined and the resultant memory region could be Device memory, then when an attempt to access that region generates an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault">MMU fault</a>, no memory access occurs.

</div>

</div>

###### D8.15.1.1 Translation fault

<div class="documents-inline-definition-list">

R <sub>DYNYQ</sub>  
<div id="dynyq">

If descriptor bit\[0\] is 0 in any translation table entry, the descriptor is invalid. When a translation table lookup returns an invalid descriptor, a Translation fault is generated and descriptor bits\[63:1\] are ignored.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KRMJZ</sub>  
<div id="krmjz">

If descriptor bit\[1\] is 0 at a lookup level that does not support Block descriptors, then the descriptor encoding is reserved. When a translation table lookup returns that descriptor, a Translation fault is generated.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FDQJL</sub>  
<div id="fdqjl">

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_bbml1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_bbml1">FEAT_BBML1</a> is implemented, and the Block descriptor has the nT bit set, then the implementation is permitted to generate a Translation fault.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RRSLQ</sub>  
<div id="rrslq">

For any translation lookup level, when a Translation fault is generated, the reported fault code indicates the lookup level.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VZZSZ</sub>  
<div id="vzzsz">

When one or more of the following apply, a level 0 Translation fault is generated on the relevant translation stage:

- The IA does not map onto a <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx">TTBR_ELx</a> address range.

- If the IA maps onto the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr0_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr0_elx">TTBR0_ELx</a> address range and the IA contains any one bits above the configured IA size as determined by <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.T0SZ.

- If the IA maps onto the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr1_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr1_elx">TTBR1_ELx</a> address range and the IA contains any zero bits above the configured IA size as determined by <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.T1SZ.

- When a TLB miss occurs, the corresponding <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.EPD*n* field prevents a translation table walk using TTBR*n*\_ELx.

- When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_e0pd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_e0pd">FEAT_E0PD</a> is implemented, the corresponding <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.E0PD*n* field prevents unprivileged access to an address translated by TTBR*n*\_ELx.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MLNTS</sub>  
<div id="mlnts">

A translation table entry that generates a Translation fault is not cached in a TLB.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XFTPJ</sub>  
<div id="xftpj">

When a Translation fault is generated, the fault handler does not have to perform TLB maintenance to remove the faulting entry.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PXJFV</sub>  
<div id="pxjfv">

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-3-MMU-faults-generated-by-cache-maintenance-operations?lang=en#mdsec_mmu_faults_generated_by_cache_maintenance_operations" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-3-MMU-faults-generated-by-cache-maintenance-operations?lang=en#mdsec_mmu_faults_generated_by_cache_maintenance_operations">MMU faults generated by cache maintenance operations</a>.

</div>

</div>

###### D8.15.1.2 Address size fault

<div class="documents-inline-definition-list">

R <sub>CVSBH</sub>  
<div id="cvsbh">

For an enabled translation stage, if an address in one of the following has nonzero address bits above the configured OA size, then an Address size fault is generated:

- The <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx">TTBR_ELx</a> used in the translation.

- A translation table entry.

- The translation OA.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VCDSW</sub>  
<div id="vcdsw">

If all of the following apply, then a stage 1 level 0 Address size fault is generated:

- Stage 1 translation is disabled.

- The stage 1 OA has nonzero address bits above the implemented PA size.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FTZHB</sub>  
<div id="ftzhb">

An Address size fault can be generated at any translation lookup level.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WDZFC</sub>  
<div id="wdzfc">

For the 64KB translation granule, if the implementation does not support 52-bit PAs, then all of the following apply:

- It is <span class="small">IMPLEMENTATION DEFINED</span> whether descriptor bits\[15:12\] being nonzero generates an Address size fault.

- For this case, it is deprecated to not generate an Address size fault.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BFHQH</sub>  
<div id="bfhqh">

When an Address size fault is generated, the reported fault code indicates one of the following:

- If the fault was generated due to the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx">TTBR_ELx</a> used in the translation having nonzero address bits above the OA size, then a fault at level 0.

- If the fault was not generated due to the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx">TTBR_ELx</a> used in the translation, then the lookup level at which the fault occurred.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GGQPR</sub>  
<div id="ggqpr">

When an Address size fault is generated, the translation table entry causing the fault is not cached in a TLB.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PBYZQ</sub>  
<div id="pbyzq">

When an Address size fault is generated, the fault handler does not have to perform TLB maintenance to remove the faulting entry.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WWYQH</sub>  
<div id="wwyqh">

An implementation is required to ensure that the Contiguous bit does not prevent generation of Address size faults. For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-1-The-Contiguous-bit?lang=en#mdsec_architectural_guarantees_when_the_contiguous_bit_is_misprogrammed" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-1-The-Contiguous-bit?lang=en#mdsec_architectural_guarantees_when_the_contiguous_bit_is_misprogrammed">Architectural guarantees when the Contiguous bit is misprogrammed</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JTTDF</sub>  
<div id="jttdf">

For more information, see:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-3-MMU-faults-generated-by-cache-maintenance-operations?lang=en#mdsec_mmu_faults_generated_by_cache_maintenance_operations" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-3-MMU-faults-generated-by-cache-maintenance-operations?lang=en#mdsec_mmu_faults_generated_by_cache_maintenance_operations">MMU faults generated by cache maintenance operations</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-7-Output-address-size-configuration?lang=en#mdsec_output_address_size_configuration" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-7-Output-address-size-configuration?lang=en#mdsec_output_address_size_configuration">Output address size configuration</a>.

</div>

</div>

###### D8.15.1.3 External abort on a translation table walk

<div class="documents-inline-definition-list">

R <sub>YLGBV</sub>  
<div id="ylgbv">

If an External abort on a translation table walk is generated, then it is reported in one of the following ways:

- If the External abort is synchronous, then it is reported as one of the following:

  - If the translation table walk is due to an instruction fetch, then a synchronous Instruction Abort exception.

  - If the translation table walk is due to a data access, an address translation instruction, or a cache maintenance instruction operating by VA, then a synchronous Data Abort exception.

- If the External abort is asynchronous, then it is reported using the SError exception.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JVVQN</sub>  
<div id="jvvqn">

A TLB or intermediate TLB caching structure might support:

- An arbitrary number of translation table lookup levels.

- One or more translation stages that might not correspond to an address translation lookup stage.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BGPQR</sub>  
<div id="bgpqr">

If a synchronous External abort is generated due to a TLB or intermediate TLB caching structure, including parity or ECC errors, then all of the following are permitted:

- If the PE cannot precisely determine the translation stage at which the error occurred, then it is reported and prioritized as a stage 1 fault.

- If the PE cannot precisely determine the lookup level at which the error occurred, then the lookup level is reported and prioritized as one of the following:

  - The lowest-numbered lookup level that could have caused the error.

  - If the PE cannot determine any information about the lookup level, then level 0.

</div>

</div>

###### D8.15.1.4 Access flag fault

<div class="documents-inline-definition-list">

I <sub>BMSDD</sub>  
<div id="bmsdd">

For an implementation that does not manage the AF in hardware, when and only when a non-speculative access is made to an address and an attempt is made to translate that address using a descriptor with an AF of 0, an Access flag fault is generated.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LFGXS</sub>  
<div id="lfgxs">

For a translation lookup of a Block descriptor or Page descriptor, when an Access flag fault is generated, the reported fault code indicates the lookup level.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PNQBP</sub>  
<div id="pnqbp">

When an Access flag fault is generated, the translation table entry causing the fault is not cached in a TLB.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TQXPT</sub>  
<div id="tqxpt">

When an Access flag fault is generated, the fault handler does not have to perform TLB maintenance to remove the faulting entry.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RGFRF</sub>  
<div id="rgfrf">

For more information, see:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-3-MMU-faults-generated-by-cache-maintenance-operations?lang=en#mdsec_mmu_faults_generated_by_cache_maintenance_operations" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-3-MMU-faults-generated-by-cache-maintenance-operations?lang=en#mdsec_mmu_faults_generated_by_cache_maintenance_operations">MMU faults generated by cache maintenance operations</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-1-The-Access-flag?lang=en#mdsec_software_management_of_the_access_flag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-1-The-Access-flag?lang=en#mdsec_software_management_of_the_access_flag">Software management of the Access flag</a>.

</div>

</div>

###### D8.15.1.5 Permission fault

<div class="documents-inline-definition-list">

R <sub>CSRQR</sub>  
<div id="csrqr">

When a Permission fault is generated, the reported fault code indicates the lookup level of the Block or Page descriptor used in the translation, even if the lack of permission was caused by hierarchical permission controls.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JVXRH</sub>  
<div id="jvxrh">

A translation table entry that generates a Permission fault is permitted to be cached in a TLB.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WJLXV</sub>  
<div id="wjlxv">

If software updates a stage 1 or stage 2 translation table due to a Permission fault, then the software is required to invalidate the appropriate TLB entry to prevent stale information in a TLB from being used by a subsequent memory access.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WHWDD</sub>  
<div id="whwdd">

For more information, see:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-5-MMU-fault-prioritization-from-a-single-address-translation-stage?lang=en#mdsec_prioritization_of_permission_faults" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-5-MMU-fault-prioritization-from-a-single-address-translation-stage?lang=en#mdsec_prioritization_of_permission_faults">Prioritization of Permission faults</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-3-MMU-faults-generated-by-cache-maintenance-operations?lang=en#mdsec_mmu_faults_generated_by_cache_maintenance_operations" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-3-MMU-faults-generated-by-cache-maintenance-operations?lang=en#mdsec_mmu_faults_generated_by_cache_maintenance_operations">MMU faults generated by cache maintenance operations</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control?lang=en#mdsec_memory_access_control" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control?lang=en#mdsec_memory_access_control">Memory access control</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-4-MMU-fault-checking-sequence?lang=en#mdsec_stage_2_fault_on_a_stage_1_translation_table_walk" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-4-MMU-fault-checking-sequence?lang=en#mdsec_stage_2_fault_on_a_stage_1_translation_table_walk">Stage 2 fault on a stage 1 translation table walk</a>.

</div>

</div>

###### D8.15.1.6 TLB conflict abort

<div class="documents-inline-definition-list">

I <sub>CNNYQ</sub>  
<div id="cnnyq">

When a TLB has not been properly invalidated, such as when architecturally required TLB invalidation is not done, an address lookup might hit multiple TLB entries.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZQNWZ</sub>  
<div id="zqnwz">

When a lookup address hits multiple TLB entries, it is <span class="small">IMPLEMENTATION DEFINED</span> whether a TLB conflict abort is generated.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WJMZJ</sub>  
<div id="wjmzj">

When a TLB conflict abort is generated, it is reported as one of the following:

- On an instruction fetch it is reported as an Instruction Abort.

- On a data access or a cache management instruction, it is reported as a Data Abort.

- For an `AT S1E0*` or `AT S1E1*` instruction executed from EL1, when a TLB conflict abort is generated on a stage 2 translation, it is reported as a Data Abort.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DHRWD</sub>  
<div id="dhrwd">

For an `AT` instruction other than an `AT S1E0*` or `AT S1E1*` instruction executed from EL1, a TLB conflict does not generate an abort.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QWTKL</sub>  
<div id="qwtkl">

For the EL1&0 regime, when a TLB conflict abort is generated and both stages of translation are enabled, then one of the following applies:

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_bbml1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_bbml1">FEAT_BBML1</a> is implemented and the TLB conflict abort is generated due to changing the table or block size or Contiguous bit, then the abort is reported to EL2.

- Otherwise, it is <span class="small">IMPLEMENTATION DEFINED</span> whether it is reported to EL1 or EL2.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZMVZT</sub>  
<div id="zmvzt">

A TLB conflict abort cannot be generated for a disabled stage of translation.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JYDXJ</sub>  
<div id="jydxj">

When a TLB conflict abort is generated, all of the following are reported:

- A `0b110000` Fault status code.

- The lookup address that caused the fault.

</div>

</div>
