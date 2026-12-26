#### ​D8.1
Address translation

#### D8.1 Address translation

<div class="documents-inline-definition-list">

R <sub>DWFWP</sub>  
<div id="dwfwp">

If an implementation is executing in AArch64 state, then that implementation uses either or both of the VMSAv8-64 and the VMSAv9-128 translation systems.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RKHJV</sub>  
<div id="rkhjv">

All of the following determine whether a translation stage uses the VMSAv9-128 translation system:

- For stage 1 translations in the EL1&0 translation regime, the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-196-TCR2-EL1--Extended-Translation-Control-Register--EL1-?lang=en#reg_aarch64_tcr2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-196-TCR2-EL1--Extended-Translation-Control-Register--EL1-?lang=en#reg_aarch64_tcr2_el1">TCR2_EL1</a>.D128 is 1.

- For stage 1 translations in the EL2&0 translation regime, the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2">TCR2_EL2</a>.D128 is 1.

- For stage 1 translations in the EL3 translation regime, the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-203-TCR-EL3--Translation-Control-Register--EL3-?lang=en#reg_aarch64_tcr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-203-TCR-EL3--Translation-Control-Register--EL3-?lang=en#reg_aarch64_tcr_el3">TCR_EL3</a>.D128 is 1.

- For stage 2 translations, the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.D128 is 1.

Otherwise, the translation stage uses the VMSAv8-64 translation system.

This applies even when the translation stage is disabled.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CCTQS</sub>  
<div id="cctqs">

Address translation converts the addresses used by instructions to the addresses used by the physical memory system.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CRPHV</sub>  
<div id="crphv">

When a data address or instruction address is used in an instruction, it is a *virtual address* (VA). This includes any address stored in one of the following registers:

- *Program counter* (PC).

- *Stack pointers* (SP).

- *Link register* (LR).

- *Exception link register* (ELR).

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CRDGS</sub>  
<div id="crdgs">

When an access is made to the physical memory system, a *physical address* (PA) is used.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KCNRX</sub>  
<div id="kcnrx">

An address translation maps a VA to a PA.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CCCQQ</sub>  
<div id="cccqq">

An address translation requires one of the following:

- A single translation stage, stage 1.

- Two sequential translation stages, stage 1 and stage 2.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZKJWW</sub>  
<div id="zkjww">

An address translation stage maps an *input address* (IA) to an *output address* (OA).

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BCKLH</sub>  
<div id="bcklh">

If one address translation stage is used, then a VA is mapped to a PA using all of the following steps:

1.  The VA is input as the IA to the translation stage.

2.  The PA is output as the OA from the translation stage.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KXSMJ</sub>  
<div id="kxsmj">

If two address translation stages are used, then a VA is mapped to a PA using all of the following steps:

1.  The VA is input as the IA to the stage 1 translation.

2.  The *intermediate physical address* (IPA) is output as the OA from the stage 1 translation.

3.  The IPA is input as the IA to the stage 2 translation.

4.  The PA is output as the OA from the stage 2 translation.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MBNVX</sub>  
<div id="mbnvx">

If an address translation stage is disabled, then the value of the OA is the same as the IA.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YXNZL</sub>  
<div id="yxnzl">

When an IA is translated to an OA, an address translation stage uses a set of memory mapped translation tables that hold all of the following information:

- The OA corresponding to the IA.

- For accesses made from Secure state, whether the OA access is to the Secure or Non-secure address map.

- The OA memory access permissions.

- The OA memory region attributes.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FJFQR</sub>  
<div id="fjfqr">

When an IA is translated by an address translation stage, all of the following apply:

- A translation table lookup reads an entry from a translation table.

- A translation table entry resolves a subset of the IA.

- Multiple translation table entries can be required to completely resolve an IA.

- An address translation can require multiple lookups across different lookup levels and multiple translation tables.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JTYJP</sub>  
<div id="jtyjp">

When memory is accessed, the *Memory Management Unit* (MMU) controls address translation, memory access permissions, memory attribute determination, and memory attribute checking.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RJPRG</sub>  
<div id="rjprg">

When the MMU cannot translate the IA, an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault">MMU fault</a> is generated.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FLRHM</sub>  
<div id="flrhm">

When an address translation stage generates an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault">MMU fault</a>, it is one of the following:

- When a stage 1 translation cannot translate an IA, a stage 1 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault">MMU fault</a> is generated.

- When a stage 2 translation cannot translate an IA, a stage 2 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault">MMU fault</a> is generated.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZWCKD</sub>  
<div id="zwckd">

For more information, see:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-6-Implemented-physical-address-size?lang=en#mdsec_implemented_physical_address_size" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-6-Implemented-physical-address-size?lang=en#mdsec_implemented_physical_address_size">Implemented physical address size</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-7-Output-address-size-configuration?lang=en#mdsec_output_address_size_configuration" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-7-Output-address-size-configuration?lang=en#mdsec_output_address_size_configuration">Output address size configuration</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-8-Supported-virtual-address-ranges?lang=en#mdsec_supported_virtual_address_ranges" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-8-Supported-virtual-address-ranges?lang=en#mdsec_supported_virtual_address_ranges">Supported virtual address ranges</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-9-Input-address-size-configuration?lang=en#mdsec_input_address_size_configuration" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-9-Input-address-size-configuration?lang=en#mdsec_input_address_size_configuration">Input address size configuration</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-10-Intermediate-physical-address-size-configuration?lang=en#mdsec_intermediate_physical_address_size_configuration" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-10-Intermediate-physical-address-size-configuration?lang=en#mdsec_intermediate_physical_address_size_configuration">Intermediate physical address size configuration</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process?lang=en#mdsec_translation_process" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process?lang=en#mdsec_translation_process">Translation process</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-12-The-effects-of-disabling-an-address-translation-stage?lang=en#mdsec_the_effects_of_disabling_an_address_translation_stage" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-12-The-effects-of-disabling-an-address-translation-stage?lang=en#mdsec_the_effects_of_disabling_an_address_translation_stage">The effects of disabling an address translation stage</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#mdsec_memory_aborts" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#mdsec_memory_aborts">Memory aborts</a>

</div>

</div>
