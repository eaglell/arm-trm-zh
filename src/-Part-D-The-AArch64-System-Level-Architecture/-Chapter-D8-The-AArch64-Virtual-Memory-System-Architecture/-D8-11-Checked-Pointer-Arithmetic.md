#### ​D8.11 Checked Pointer Arithmetic

#### D8.11 Checked Pointer Arithmetic

<div class="documents-inline-definition-list">

R <sub>QRKMW</sub>  
<div id="qrkmw">

All statements in this section require implementation of <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_cpa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_cpa">FEAT_CPA</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LYNBW</sub>  
<div id="lynbw">

It is possible that bits\[63:56\] of the VA might be modified in an attempt to circumvent features using these bits, including but not limited to:

- Memory Tagging Extensions (MTE). See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D10-The-Memory-Tagging-Extension?lang=en#cacjaehe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D10-The-Memory-Tagging-Extension?lang=en#cacjaehe">The Memory Tagging Extension</a>.

- Pointer Authentication Codes (PAC). See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-10-Pointer-authentication?lang=en#mdsec_pointer_authentication" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-10-Pointer-authentication?lang=en#mdsec_pointer_authentication">Pointer authentication</a>.

- Software only schemes using address tag bits. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-8-Address-tagging?lang=en#mdsec_address_tagging" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-8-Address-tagging?lang=en#mdsec_address_tagging">Address tagging</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-9-Logical-Address-Tagging?lang=en#mdsec_mte_tagging" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-9-Logical-Address-Tagging?lang=en#mdsec_mte_tagging">Logical Address Tagging</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KCTBC</sub>  
<div id="kctbc">

Checked Pointer Arithmetic has all of the following properties:

- It is independent of the value of bits\[63:56\] of the VA.

- It is independent of the use case of bits\[63:56\] of the VA.

- It is independent of whether address tagging is enabled by <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.TBI.

- If Checked Pointer Arithmetic for Multiplication is enabled, all of the following:

  - A recorded attempted modification of bits\[63:56\] of the VA is preserved by a pointer arithmetic instruction.

  - A recorded multiply overflow is preserved by a pointer arithmetic instruction.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>THDQL</sub>  
<div id="thdql">

If an instruction has all of the following, it is a Checked Pointer Arithmetic instruction:

- An Explicit Memory effect.

- An explicit base address register operand.

- One or more explicit transfer register operands containing data elements that are loaded from or stored to corresponding addressed memory locations.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YVGDD</sub>  
<div id="yvgdd">

All of the following are not Checked Pointer Arithmetic instructions:

- `LDR (literal)`, because it implicitly uses the PC and does not have an explicit base address register operand.

- System register accesses by `MRS`, `MRRS`, `MSR`, and `MSRR` instructions that are transformed into <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_memory_effect" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_memory_effect">Memory Effect</a>s by the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.NV2, because they implicitly use <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-226-VNCR-EL2--Virtual-Nested-Control-Register?lang=en#reg_aarch64_vncr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-226-VNCR-EL2--Virtual-Nested-Control-Register?lang=en#reg_aarch64_vncr_el2">VNCR_EL2</a> and do not have an explicit base address register operand.

- System instructions such as `DC` and `IC`, because they do not have an explicit transfer register operand.

- Memory Copy and Memory Set instructions introduced by <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_mops" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_mops">FEAT_MOPS</a>, because they do not have a transfer register operand that is loaded from or stored to a corresponding addressed memory location.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LHJPP</sub>  
<div id="lhjpp">

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_cpa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_cpa">FEAT_CPA</a> introduces all of the following Checked Pointer Arithmetic instructions:

- The scalar instructions `ADDPT`, `SUBPT`, `MADDPT`, and `MSUBPT`.

- The SVE instructions `ADDPT`, `SUBPT`, `MADPT`, and `MLAPT`.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LWVFP</sub>  
<div id="lwvfp">

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_cpa2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_cpa2">FEAT_CPA2</a> is implemented, the Checked Pointer Arithmetic instructions are controlled by the following register fields:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-176-SCTLR2-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-176-SCTLR2-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr2_el1">SCTLR2_EL1</a>.{CPTM0, CPTM, CPTA0, CPTA}.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-178-SCTLR2-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-178-SCTLR2-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr2_el2">SCTLR2_EL2</a>.{CPTM0, CPTM, CPTA0, CPTA}.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-179-SCTLR2-EL3--System-Control-Register--EL3-?lang=en#reg_aarch64_sctlr2_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-179-SCTLR2-EL3--System-Control-Register--EL3-?lang=en#reg_aarch64_sctlr2_el3">SCTLR2_EL3</a>.{CPTM, CPTA}.

> #### Note
>
> If an unprivileged Checked Pointer Arithmetic instruction, such as `LDTR` or `STTR`, behaves as if the instruction was executed at EL0, then it is subject to the effects of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr2_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr2_elx">SCTLR2_ELx</a>.CPTA0. Other tag preserving pointer instructions, such as `ADDPT` and `MADDPT`, are subject to the effects of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr2_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr2_elx">SCTLR2_ELx</a>.CPTA.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XCDRZ</sub>  
<div id="xcdrz">

For Checked Pointer Arithmetic instructions, if Checked Pointer Arithmetic for Addition is enabled, then all of the following apply:

- Bits\[63:56\] from the base register are preserved in the result.

- If bits\[55:54\] of the base register are `0b10` or `0b01` then bits\[55:54\] of the base register are preserved in the result.

- If bits\[55:54\] of the base register are `0b11` or `0b00` and the operation would have modified bits\[63:56\] from the base register when calculating the result, then bit\[55\] of the result is set to bit\[55\] of the base register and bit\[54\] of the result is set to `NOT`(bit\[55\]) of the base register.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GTPHB</sub>  
<div id="gtphb">

For a pointer arithmetic instruction, a multiply overflow is defined as the expression

`product<127:0> != SignExtend(product<63:0>, 128);`

where

`integer product = SInt(multiplicand1) * SInt(multiplicand2);`

where each multiplicand is a 64 bit number.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SJZHH</sub>  
<div id="sjzhh">

For Checked Pointer Arithmetic instructions, if Checked Pointer Arithmetic for Multiplication is enabled, then the following applies:

- If bits\[55:54\] of the base register are `0b11` or `0b00` and a multiply overflow is detected, then bit\[55\] of the result is set to bit\[55\] of the base register and bit\[54\] of the result is set to `NOT`(bit\[55\]) of the base register.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WQDKJ</sub>  
<div id="wqdkj">

Predicting the results of comparing base\[63:56\] with result\[63:56\] and of comparing base\[55\] with base\[54\] is a form of control flow prediction.

> #### Note
>
> Categorizing the prediction of comparing base\[63:56\] with result\[63:56\] and of comparing base\[55\] with base\[54\] as a form of control flow prediction means that the speculation is not restricted by CSDB. Treating this as control flow prediction is consistent with predicting MTE tag check failures, which are also classified as control flow prediction.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TSFPY</sub>  
<div id="tsfpy">

When a Checked Pointer Arithmetic instruction accesses a sequential set of bytes that crosses the `0xXXFF_FFFF_FFFF_FFFF` boundary, it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether Checked Pointer Arithmetic is applied to the VA accessed for the bytes above this boundary.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QVJHR</sub>  
<div id="qvjhr">

If Checked Pointer Arithmetic is not enabled, then Checked Pointer Arithmetic instructions add the offset value to the base register value without checking bits\[63:56\] and without any special handling of bits\[55:54\].

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JKJWP</sub>  
<div id="jkjwp">

An operation that corrupts bits\[63:56\] results in a pointer with bit\[55\] != bit\[54\], which implies the following:

- Consumption of the pointer by a PAC insertion instruction inserts an invalid PAC as <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_pauth" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_pauth">FEAT_PAuth</a> requires the pointer to be canonical.

- If the MMU is enabled, then consumption of the pointer by address translation likely generates a Translation fault.

- If the MMU is disabled, then consumption of the pointer by address translation likely generates a Address Size fault.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QDPCR</sub>  
<div id="qdpcr">

Use of Checked Pointer Arithmetic requires a VA size less than or equal to 54 bits. This corresponds to a <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.TnSZ field value of 10 or greater.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_cpa2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_cpa2">FEAT_CPA2</a> and <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_lva3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_lva3">FEAT_LVA3</a> are implemented, Checked Pointer Arithmetic is enabled, and the VA size is greater than 54 bits, then Checked Pointer Arithmetic will corrupt legitimate pointers.

</div>

</div>
