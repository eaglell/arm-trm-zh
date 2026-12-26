##### ​D8.2.13 Address translation
instructions

##### D8.2.13 Address translation instructions

<div class="documents-inline-definition-list">

I <sub>TMFCK</sub>  
<div id="tmfck">

Address translation instructions return the result of translating an IA using a specified translation stage or regime.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BDZFF</sub>  
<div id="bdzff">

An address translation instruction has all of the following properties:

- An IA is supplied as the argument to the instruction.

- The instruction encoding determines the translation stage and regime used by the translation.

- The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-147-PAR-EL1--Physical-Address-Register?lang=en#reg_aarch64_par_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-147-PAR-EL1--Physical-Address-Register?lang=en#reg_aarch64_par_el1">PAR_EL1</a> register is updated with the translation result.

- For the security state of the instruction as selected by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.{NSE, NS}, the architecture guarantees all of the following:

  - If executed in Non-secure state, then no result is returned from a Secure, Realm, or Root address translation stage.

  - If executed in Secure state, then no result is returned from a Realm or Root address translation stage.

  - If executed in Realm state, then no result is returned from a Secure or Root address translation stage.

- If an address translation stage is controlled by a higher Exception level than the Exception level at which the address translation instruction is executed, then the instruction is <span class="small">UNDEFINED</span>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CSYQZ</sub>  
<div id="csyqz">

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2">FEAT_MTE2</a> is enabled, then the results of `AT*` instructions reflect whether the translation is Tagged or Untagged.

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D10-The-Memory-Tagging-Extension/-D10-3-Memory-region-tagging-types?lang=en#mdsec_tagged_memory" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D10-The-Memory-Tagging-Extension/-D10-3-Memory-region-tagging-types?lang=en#mdsec_tagged_memory">Memory region tagging types</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TSJPJ</sub>  
<div id="tsjpj">

The A64 assembly language syntax of an address translation instruction is `AT <operation>, <Xt>`.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PRNLQ</sub>  
<div id="prnlq">

The `<operation>` in `AT <operation>, <Xt>` is one of the following:

- `S1E1R`, `S1E1W`, `S1E0R`, `S1E0W`, `S12E1R`, `S12E1W`, `S12E0R`, `S12E0W`, `S1E2R`, `S1E2W`, `S1E3R`, or `S1E3W`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_pan2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_pan2">FEAT_PAN2</a> is implemented, `then S1E1WP` or `S1E1RP`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_ats1a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_ats1a">FEAT_ATS1A</a> is implemented, `then S1E1A`, S1E2A, or `S1E3A`.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CQWJY</sub>  
<div id="cqwjy">

The `<operation>` in `AT <operation>, <Xt>` has a structure of `<stages><el>(<read|write>{<pan>})|<ignore>` with all of the following components:

- `<stages>` is one of the following address translation stages:

  - `S1` specifies a stage 1 translation.

  - `S12` specifies a stage 1 translation followed by a stage 2 translation.

- `<el>` is one of the following Exception levels that apply to the translation:

  - `E0` specifies EL0.

  - `E1` specifies EL1.

  - `E2` specifies EL2.

  - `E3` specifies EL3.

- `<read|write>` is one of the following:

  - `R` specifies Read.

  - `W` specifies Write.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_pan2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_pan2">FEAT_PAN2</a> is implemented, then the `<pan>` component is included and has all of the following properties:

  - `P` determines whether the PSTATE.PAN value is considered when determining permissions. For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-5-Effect-of-PSTATE-on-access-permission?lang=en#mdsec_pstate_pan" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-5-Effect-of-PSTATE-on-access-permission?lang=en#mdsec_pstate_pan">PSTATE.PAN</a>.

  - The field is optional.

  - If `<stages>`=`S1` and `<el>`=`E1`, the field is permitted.

  - If `<stages>`!=`S1` or `<el>`!=`E1`, the field is not permitted.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_ats1a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_ats1a">FEAT_ATS1A</a> is implemented, then the `<ignore>` component is included and has all of the following properties:

  - `A` specifies that the permission checks are ignored.

  - The field is optional.

  - If this field is specified, the `<read|write>` and `<pan>` fields are not permitted.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XLYWF</sub>  
<div id="xlywf">

If `<el>` is higher than the current Exception level, then the address translation instruction is <span class="small">UNDEFINED</span>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>SYHWD</sub>  
<div id="syhwd">

The `<Xt>` in `AT <operation>, <Xt>` specifies the 64-bit register holding the address to be translated.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GSXHM</sub>  
<div id="gsxhm">

When an address translation instruction applies to a translation regime that is using AArch32, VA\[63:32\] is <span class="small">RES0</span>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NJGLC</sub>  
<div id="njglc">

When an address is translated by an address translation instruction, no alignment restrictions exist and therefore an address translation instruction cannot generate an Alignment fault.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LRNWF</sub>  
<div id="lrnwf">

Execution of an AT instruction may result in a successful translation reported in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-147-PAR-EL1--Physical-Address-Register?lang=en#reg_aarch64_par_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-147-PAR-EL1--Physical-Address-Register?lang=en#reg_aarch64_par_el1">PAR_EL1</a>, an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault">MMU fault</a> being reported in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-147-PAR-EL1--Physical-Address-Register?lang=en#reg_aarch64_par_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-147-PAR-EL1--Physical-Address-Register?lang=en#reg_aarch64_par_el1">PAR_EL1</a>, or an MMU fault generating an exception.

For more information see:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-2-MMU-faults-generated-by-address-translation-instructions?lang=en#mdsec_mmu_faults_generated_by_address_translation_instructions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-2-MMU-faults-generated-by-address-translation-instructions?lang=en#mdsec_mmu_faults_generated_by_address_translation_instructions">MMU faults generated by address translation instructions</a>

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-13-Address-translation-instructions?lang=en#mdsec_address_translation_instructions_successful_address_translation" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-13-Address-translation-instructions?lang=en#mdsec_address_translation_instructions_successful_address_translation">Address translation instructions, successful address translation</a>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NWDPJ</sub>  
<div id="nwdpj">

When an address translation instruction is executed, the specified translation stage and regime determines all of the following:

- The entries in TLB caching structures that are permitted to be used.

- How the translation table walk is done.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NPZWX</sub>  
<div id="npzwx">

When an address translation instruction is executed, it is <span class="small">IMPLEMENTATION DEFINED</span> whether the result can be returned from a TLB, or a translation table walk occurs.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WGXJK</sub>  
<div id="wgxjk">

If TLB entries might differ from the underlying translation tables held in memory, such as when waiting for a maintenance or synchronization event to complete after updating the translation tables, Arm recommends not using the address translation instructions.

</div>

</div>

###### D8.2.13.1 Address translation instructions, successful address translation

<div class="documents-inline-definition-list">

R <sub>LRYRY</sub>  
<div id="lryry">

When an address translation instruction successfully translates an address, all of the following are updated in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-147-PAR-EL1--Physical-Address-Register?lang=en#reg_aarch64_par_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-147-PAR-EL1--Physical-Address-Register?lang=en#reg_aarch64_par_el1">PAR_EL1</a>:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-147-PAR-EL1--Physical-Address-Register?lang=en#reg_aarch64_par_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-147-PAR-EL1--Physical-Address-Register?lang=en#reg_aarch64_par_el1">PAR_EL1</a>.F is set to 0.

- The resulting OA is returned in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-147-PAR-EL1--Physical-Address-Register?lang=en#reg_aarch64_par_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-147-PAR-EL1--Physical-Address-Register?lang=en#reg_aarch64_par_el1">PAR_EL1</a>.PA, and the resulting attributes are returned in the other fields of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-147-PAR-EL1--Physical-Address-Register?lang=en#reg_aarch64_par_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-147-PAR-EL1--Physical-Address-Register?lang=en#reg_aarch64_par_el1">PAR_EL1</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PVCPF</sub>  
<div id="pvcpf">

When populating <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-147-PAR-EL1--Physical-Address-Register?lang=en#reg_aarch64_par_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-147-PAR-EL1--Physical-Address-Register?lang=en#reg_aarch64_par_el1">PAR_EL1</a> with the result of an address translation instruction, the fetches of stage 1 or stage 2 descriptors use the appropriate MECID register values for the translation regime.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QKWHX</sub>  
<div id="qkwhx">

The architecture defines a single PAR, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-147-PAR-EL1--Physical-Address-Register?lang=en#reg_aarch64_par_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-147-PAR-EL1--Physical-Address-Register?lang=en#reg_aarch64_par_el1">PAR_EL1</a>, that is used regardless of all of the following:

- The Exception level at which the address translation instruction was executed.

- The Exception level that controls the address translation stage or stages used by the address translation instruction.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YLPDG</sub>  
<div id="ylpdg">

If single-stage address translation instructions, `ATS1*`, target the VMSAv9-128 translation system, then they report their result using the 128-bit format of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-147-PAR-EL1--Physical-Address-Register?lang=en#reg_aarch64_par_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-147-PAR-EL1--Physical-Address-Register?lang=en#reg_aarch64_par_el1">PAR_EL1</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XVCRF</sub>  
<div id="xvcrf">

If one of the following is true, then `ATS12*` instructions report their result using the 128-bit format of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-147-PAR-EL1--Physical-Address-Register?lang=en#reg_aarch64_par_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-147-PAR-EL1--Physical-Address-Register?lang=en#reg_aarch64_par_el1">PAR_EL1</a>:

- Stage 2 of the target translation system is enabled and the stage 2 translation system uses VMSAv9-128.

- Stage 2 of the target translation system is disabled and the stage 1 translation system uses VMSAv9-128.

Otherwise, the 64-bit format of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-147-PAR-EL1--Physical-Address-Register?lang=en#reg_aarch64_par_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-147-PAR-EL1--Physical-Address-Register?lang=en#reg_aarch64_par_el1">PAR_EL1</a> is used.

</div>

</div>

###### D8.2.13.2 Address translation instructions, effect of translation regime

<div class="documents-inline-definition-list">

R <sub>FKTKP</sub>  
<div id="fktkp">

If EL2 is disabled or not implemented, the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-13-AT-S1E2R--Address-Translate-Stage-1-EL2-Read?lang=en#reg_aarch64_at_s1e2r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-13-AT-S1E2R--Address-Translate-Stage-1-EL2-Read?lang=en#reg_aarch64_at_s1e2r">AT S1E2R</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-14-AT-S1E2W--Address-Translate-Stage-1-EL2-Write?lang=en#reg_aarch64_at_s1e2w" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-14-AT-S1E2W--Address-Translate-Stage-1-EL2-Write?lang=en#reg_aarch64_at_s1e2w">AT S1E2W</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-12-AT-S1E2A--Address-Translate-Stage-1-EL2-Without-Permission-checks?lang=en#reg_aarch64_at_s1e2a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-12-AT-S1E2A--Address-Translate-Stage-1-EL2-Without-Permission-checks?lang=en#reg_aarch64_at_s1e2a">AT S1E2A</a> instructions are <span class="small">UNDEFINED</span>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NYXTL</sub>  
<div id="nyxtl">

If EL3 is implemented, then when an address translation instruction that applies to an Exception level lower than EL3 is executed, the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.{NSE, NS} determines the target Security state that the instruction applies to, as shown in the following table:

<div>

| NSE, NS | Security State                                      |
|---------|-----------------------------------------------------|
| 0, 0    | Secure                                              |
| 0, 1    | Non-secure                                          |
| 1, 0    | Instruction is <span class="small">UNDEFINED</span> |
| 1, 1    | Realm                                               |

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RKBPZ</sub>  
<div id="rkbpz">

If EL3 is implemented and EL2 is disabled or not implemented for the target Security state, then all of the following apply to the `AT S12E**` instruction behavior:

- The instruction has the same behavior as the equivalent `AT S1E**` instruction.

- The instruction behaves consistently with an implementation that has all of the following characteristics:

  - EL2 is implemented.

  - Stage 2 translation is disabled.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PXNSR</sub>  
<div id="pxnsr">

If the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.{NSE, NS} is {0, 0} and Secure EL2 is disabled or not implemented, then executing the following AT instructions at EL3 is <span class="small">UNDEFINED</span>:

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-13-AT-S1E2R--Address-Translate-Stage-1-EL2-Read?lang=en#reg_aarch64_at_s1e2r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-13-AT-S1E2R--Address-Translate-Stage-1-EL2-Read?lang=en#reg_aarch64_at_s1e2r">AT S1E2R</a>.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-14-AT-S1E2W--Address-Translate-Stage-1-EL2-Write?lang=en#reg_aarch64_at_s1e2w" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-14-AT-S1E2W--Address-Translate-Stage-1-EL2-Write?lang=en#reg_aarch64_at_s1e2w">AT S1E2W</a>.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-12-AT-S1E2A--Address-Translate-Stage-1-EL2-Without-Permission-checks?lang=en#reg_aarch64_at_s1e2a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-12-AT-S1E2A--Address-Translate-Stage-1-EL2-Without-Permission-checks?lang=en#reg_aarch64_at_s1e2a">AT S1E2A</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KJDTT</sub>  
<div id="kjdtt">

The value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.DC affects all of the following instructions:

- `AT S1E0*`.

- `AT S1E1*`.

- `AT S12E0*`.

- `AT S12E1*`.

</div>

</div>

###### D8.2.13.3 Address translation instructions, synchronization requirements

<div class="documents-inline-definition-list">

I <sub>JTYVP</sub>  
<div id="jtyvp">

When an address translation instruction is executed, explicit synchronization is required to guarantee the result is visible to subsequent direct reads of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-147-PAR-EL1--Physical-Address-Register?lang=en#reg_aarch64_par_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-147-PAR-EL1--Physical-Address-Register?lang=en#reg_aarch64_par_el1">PAR_EL1</a>.

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-2-General-behavior-of-accesses-to-the-AArch64-System-registers?lang=en#beibiibd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-2-General-behavior-of-accesses-to-the-AArch64-System-registers?lang=en#beibiibd">Synchronization requirements for AArch64 System registers</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PCPWC</sub>  
<div id="pcpwc">

Requiring explicit synchronization after executing an address translation instruction is consistent with the general requirement that the effect of a write to a System register requires explicit synchronization before the result is guaranteed to be visible to subsequent instructions.

</div>

</div>
