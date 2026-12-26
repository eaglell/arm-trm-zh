##### ​D24.2.147
PAR_EL1, Physical Address Register

##### D24.2.147 PAR_EL1, Physical Address Register

The PAR_EL1 characteristics are:

Purpose  
Returns the output address (OA) from an Address translation instruction that executed successfully, or fault information if the instruction did not execute successfully.

<!-- -->

Configuration  
AArch64 System register PAR_EL1 bits \[63:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-121-PAR--Physical-Address-Register?lang=en#reg_aarch32_par" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-121-PAR--Physical-Address-Register?lang=en#reg_aarch32_par">PAR[63:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to PAR_EL1 are <span class="small">UNDEFINED</span>.

AArch64 System register PAR_EL1 is a 128-bit register that can also be accessed as a 64-bit value. If it is accessed as a 64-bit register, accesses read and write bits \[63:0\] and do not modify bits \[127:64\].

Single stage AT Instructions (ATS1\*) report their result using the 128-bit format of PAR_EL1 if the translation system that they target uses VMSAv9-128.

ATS12\* Instructions report their result using the 128-bit format PAR_EL1 if either of the following is true:

- if stage 2 translations are enabled and the stage 2 translation system uses VMSAv9-128.
- if stage 2 translations are disabled and the stage 1 translation system uses VMSAv9-128.

Otherwise, 64-bit format of PAR_EL1 is used.

<!-- -->

Attributes  
PAR_EL1 is a:

- 128-bit register when FEAT_D128 is implemented, GetPAR_EL1_D128() == `'1'`, and GetPAR_EL1_F() == `'0'`.
- 128-bit register when FEAT_D128 is implemented, GetPAR_EL1_D128() == `'1'`, and GetPAR_EL1_F() == `'1'`.
- 128-bit register when FEAT_D128 is implemented, GetPAR_EL1_D128() == `'0'`, and GetPAR_EL1_F() == `'0'`.
- 128-bit register when FEAT_D128 is implemented, GetPAR_EL1_D128() == `'0'`, and GetPAR_EL1_F() == `'1'`.
- 64-bit register when FEAT_D128 is not implemented and GetPAR_EL1_F() == `'0'`.
- 64-bit register when FEAT_D128 is not implemented and GetPAR_EL1_F() == `'1'`.

###### Field descriptions

<span id="fieldset_aarch64_par_el1_d128f0_128">D128F0_128 variant used when FEAT_D128 is implemented, GetPAR_EL1_D128() == `'1'`, and GetPAR_EL1_F() == `'0'`:</span>  
<div id="aarch64_par_el1_d128f0_128_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b087?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b087" />

</div>

This section describes the register value returned by the successful execution of an Address translation instruction. Software might subsequently write a different value to the register, and that write does not affect the operation of the PE.

On a successful conversion, the PAR_EL1 can return a value that indicates the resulting attributes, rather than the values that appear in the Translation table descriptors. More precisely:

- The PAR_EL1.{ATTR, SH} fields are permitted to report the resulting attributes, as determined by any permitted implementation choices and any applicable configuration bits, instead of reporting the values that appear in the Translation table descriptors.
- See the PAR_EL1.NS bit description for constraints on the value it returns.

<span id="field_aarch64_par_el1_d128f0_128_reserved">Bits \[127:120\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_par_el1_d128f0_128_pa">PA, bits \[119:76\] (D128F0_128 variant)</span>  
Output address. The output address (OA) corresponding to the supplied input address. This field returns address bits\[55:12\].

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch64_PAR_EL1_D128F0_128_Reserved">Bits \[75:65\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_par_el1_d128f0_128_d128">D128, bit \[64\]</span>  
Indicates if the PAR_EL1 uses the 128-bit format.

| **D128** | **Meaning**                                                         |
|----------|---------------------------------------------------------------------|
| `'1'`    | PAR_EL1 uses the 128-bit format. PAR_EL1\[127:0\] holds valid data. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_par_el1_d128f0_128_attr">ATTR, bits \[63:56\]</span>  
Memory attributes for the returned output address. This field uses the same encoding as the Attr\<n\> fields in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-128-MAIR-EL1--Memory-Attribute-Indirection-Register--EL1-?lang=en#reg_aarch64_mair_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-128-MAIR-EL1--Memory-Attribute-Indirection-Register--EL1-?lang=en#reg_aarch64_mair_el1">MAIR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-129-MAIR-EL2--Memory-Attribute-Indirection-Register--EL2-?lang=en#reg_aarch64_mair_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-129-MAIR-EL2--Memory-Attribute-Indirection-Register--EL2-?lang=en#reg_aarch64_mair_el2">MAIR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-130-MAIR-EL3--Memory-Attribute-Indirection-Register--EL3-?lang=en#reg_aarch64_mair_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-130-MAIR-EL3--Memory-Attribute-Indirection-Register--EL3-?lang=en#reg_aarch64_mair_el3">MAIR_EL3</a>.

If FEAT_MTE_PERM is implemented and the instruction performed a stage 2 translation, the following additional encoding is defined:

| ATTR         | Meaning                                                                                                           |
|--------------|-------------------------------------------------------------------------------------------------------------------|
| `'11100000'` | Tagged NoTagAccess Normal Inner Write-Back, Outer Write-Back, Read-Allocate, Write-Allocate Non-transient memory. |

> #### Note
>
> This encoding in MAIR_ELx is Reserved.

The value returned in this field can be the resulting attribute that is actually implemented by the implementation, as determined by any permitted implementation choices and any applicable configuration bits, instead of the value that appears in the Translation table descriptor.

> #### Note
>
> The attributes presented are consistent with the stages of translation applied in the address translation instruction. If the instruction performed a stage 1 translation only, the attributes are from the stage 1 translation. If the instruction performed a stage 1 and stage 2 translation, the attributes are from the combined stage 1 and stage 2 translation.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bits \[55:12\]  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_par_el1_d128f0_128_nse">NSE, bit \[11\]</span>  
<span id="field_aarch64_par_el1_d128f0_128_nse_nse">When FEAT_RME is implemented:</span>  
Reports the NSE attribute for a translation table descriptor from the EL3 translation regime.

For a description of the values derived by evaluating NS and NSE together, see PAR_EL1.NS.

For a result from a Secure, Non-secure, or Realm translation regime, this bit is unknown.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_par_el1_d128f0_128_nse_reserved">Otherwise:</span>  
Reserved, <span class="small">RES1</span>.

<span id="field_aarch64_par_el1_d128f0_128_implementation_defined"><span class="small">IMPLEMENTATION DEFINED</span>, bit \[10\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="fieldset_aarch64_par_el1_d128f0_128_ns">NS, bit \[9\]</span>  
<span id="field_aarch64_par_el1_d128f0_128_ns_ns">When FEAT_RME is implemented:</span>  
Non-secure. The NS attribute for a translation table entry from a Secure translation regime, a Realm translation regime, and the EL3 translation regime.

For a result from an EL3 translation regime, NS and NSE are evaluated together to report the physical address space:

| NSE   | NS    | Meaning                                                    |
|-------|-------|------------------------------------------------------------|
| `'0'` | `'0'` | If FEAT_Secure is implemented, Secure. Otherwise reserved. |
| `'0'` | `'1'` | Non-secure.                                                |
| `'1'` | `'0'` | Root.                                                      |
| `'1'` | `'1'` | Realm.                                                     |

For a result from a Secure translation regime, when <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.EEL2 is 1, this bit distinguishes between the Secure and Non-secure intermediate physical address space of the translation for the instructions:

- In AArch64 state: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-8-AT-S1E1R--Address-Translate-Stage-1-EL1-Read?lang=en#reg_aarch64_at_s1e1r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-8-AT-S1E1R--Address-Translate-Stage-1-EL1-Read?lang=en#reg_aarch64_at_s1e1r">AT S1E1R</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-10-AT-S1E1W--Address-Translate-Stage-1-EL1-Write?lang=en#reg_aarch64_at_s1e1w" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-10-AT-S1E1W--Address-Translate-Stage-1-EL1-Write?lang=en#reg_aarch64_at_s1e1w">AT S1E1W</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-9-AT-S1E1RP--Address-Translate-Stage-1-EL1-Read-PAN?lang=en#reg_aarch64_at_s1e1rp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-9-AT-S1E1RP--Address-Translate-Stage-1-EL1-Read-PAN?lang=en#reg_aarch64_at_s1e1rp">AT S1E1RP</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-11-AT-S1E1WP--Address-Translate-Stage-1-EL1-Write-PAN?lang=en#reg_aarch64_at_s1e1wp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-11-AT-S1E1WP--Address-Translate-Stage-1-EL1-Write-PAN?lang=en#reg_aarch64_at_s1e1wp">AT S1E1WP</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-5-AT-S1E0R--Address-Translate-Stage-1-EL0-Read?lang=en#reg_aarch64_at_s1e0r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-5-AT-S1E0R--Address-Translate-Stage-1-EL0-Read?lang=en#reg_aarch64_at_s1e0r">AT S1E0R</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-6-AT-S1E0W--Address-Translate-Stage-1-EL0-Write?lang=en#reg_aarch64_at_s1e0w" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-6-AT-S1E0W--Address-Translate-Stage-1-EL0-Write?lang=en#reg_aarch64_at_s1e0w">AT S1E0W</a>.
- In AArch32 state: <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-13-ATS1CPR--Address-Translate-Stage-1-Current-state-PL1-Read?lang=en#reg_aarch32_ats1cpr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-13-ATS1CPR--Address-Translate-Stage-1-Current-state-PL1-Read?lang=en#reg_aarch32_ats1cpr">ATS1CPR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-15-ATS1CPW--Address-Translate-Stage-1-Current-state-PL1-Write?lang=en#reg_aarch32_ats1cpw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-15-ATS1CPW--Address-Translate-Stage-1-Current-state-PL1-Write?lang=en#reg_aarch32_ats1cpw">ATS1CPW</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-14-ATS1CPRP--Address-Translate-Stage-1-Current-state-PL1-Read-PAN?lang=en#reg_aarch32_ats1cprp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-14-ATS1CPRP--Address-Translate-Stage-1-Current-state-PL1-Read-PAN?lang=en#reg_aarch32_ats1cprp">ATS1CPRP</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-16-ATS1CPWP--Address-Translate-Stage-1-Current-state-PL1-Write-PAN?lang=en#reg_aarch32_ats1cpwp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-16-ATS1CPWP--Address-Translate-Stage-1-Current-state-PL1-Write-PAN?lang=en#reg_aarch32_ats1cpwp">ATS1CPWP</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-17-ATS1CUR--Address-Translate-Stage-1-Current-state-Unprivileged-Read?lang=en#reg_aarch32_ats1cur" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-17-ATS1CUR--Address-Translate-Stage-1-Current-state-Unprivileged-Read?lang=en#reg_aarch32_ats1cur">ATS1CUR</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-18-ATS1CUW--Address-Translate-Stage-1-Current-state-Unprivileged-Write?lang=en#reg_aarch32_ats1cuw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-18-ATS1CUW--Address-Translate-Stage-1-Current-state-Unprivileged-Write?lang=en#reg_aarch32_ats1cuw">ATS1CUW</a>.

Otherwise, this bit reflects the Security state of the physical address space of the translation. This means it reflects the effect of the NSTable bits of earlier levels of the translation table walk if those NSTable bits have an effect on the translation.

For a result from a Non-secure translation regime, this bit is <span class="small">UNKNOWN</span>.

For a result from an S1E1 or S1E0 operation on the Realm EL1&0 translation regime, this bit is <span class="small">UNKNOWN</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch64_PAR_EL1_D128F0_128_NS_NS">Otherwise:</span>  
Non-secure. The NS attribute for a translation table entry from a Secure translation regime.

For a result from a Secure translation regime, when <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.EEL2 is 1, this bit distinguishes between the Secure and Non-secure intermediate physical address space of the translation for the instructions:

- In AArch64 state: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-8-AT-S1E1R--Address-Translate-Stage-1-EL1-Read?lang=en#reg_aarch64_at_s1e1r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-8-AT-S1E1R--Address-Translate-Stage-1-EL1-Read?lang=en#reg_aarch64_at_s1e1r">AT S1E1R</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-10-AT-S1E1W--Address-Translate-Stage-1-EL1-Write?lang=en#reg_aarch64_at_s1e1w" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-10-AT-S1E1W--Address-Translate-Stage-1-EL1-Write?lang=en#reg_aarch64_at_s1e1w">AT S1E1W</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-9-AT-S1E1RP--Address-Translate-Stage-1-EL1-Read-PAN?lang=en#reg_aarch64_at_s1e1rp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-9-AT-S1E1RP--Address-Translate-Stage-1-EL1-Read-PAN?lang=en#reg_aarch64_at_s1e1rp">AT S1E1RP</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-11-AT-S1E1WP--Address-Translate-Stage-1-EL1-Write-PAN?lang=en#reg_aarch64_at_s1e1wp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-11-AT-S1E1WP--Address-Translate-Stage-1-EL1-Write-PAN?lang=en#reg_aarch64_at_s1e1wp">AT S1E1WP</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-5-AT-S1E0R--Address-Translate-Stage-1-EL0-Read?lang=en#reg_aarch64_at_s1e0r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-5-AT-S1E0R--Address-Translate-Stage-1-EL0-Read?lang=en#reg_aarch64_at_s1e0r">AT S1E0R</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-6-AT-S1E0W--Address-Translate-Stage-1-EL0-Write?lang=en#reg_aarch64_at_s1e0w" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-6-AT-S1E0W--Address-Translate-Stage-1-EL0-Write?lang=en#reg_aarch64_at_s1e0w">AT S1E0W</a>.
- In AArch32 state: <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-13-ATS1CPR--Address-Translate-Stage-1-Current-state-PL1-Read?lang=en#reg_aarch32_ats1cpr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-13-ATS1CPR--Address-Translate-Stage-1-Current-state-PL1-Read?lang=en#reg_aarch32_ats1cpr">ATS1CPR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-15-ATS1CPW--Address-Translate-Stage-1-Current-state-PL1-Write?lang=en#reg_aarch32_ats1cpw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-15-ATS1CPW--Address-Translate-Stage-1-Current-state-PL1-Write?lang=en#reg_aarch32_ats1cpw">ATS1CPW</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-14-ATS1CPRP--Address-Translate-Stage-1-Current-state-PL1-Read-PAN?lang=en#reg_aarch32_ats1cprp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-14-ATS1CPRP--Address-Translate-Stage-1-Current-state-PL1-Read-PAN?lang=en#reg_aarch32_ats1cprp">ATS1CPRP</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-16-ATS1CPWP--Address-Translate-Stage-1-Current-state-PL1-Write-PAN?lang=en#reg_aarch32_ats1cpwp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-16-ATS1CPWP--Address-Translate-Stage-1-Current-state-PL1-Write-PAN?lang=en#reg_aarch32_ats1cpwp">ATS1CPWP</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-17-ATS1CUR--Address-Translate-Stage-1-Current-state-Unprivileged-Read?lang=en#reg_aarch32_ats1cur" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-17-ATS1CUR--Address-Translate-Stage-1-Current-state-Unprivileged-Read?lang=en#reg_aarch32_ats1cur">ATS1CUR</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-18-ATS1CUW--Address-Translate-Stage-1-Current-state-Unprivileged-Write?lang=en#reg_aarch32_ats1cuw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-18-ATS1CUW--Address-Translate-Stage-1-Current-state-Unprivileged-Write?lang=en#reg_aarch32_ats1cuw">ATS1CUW</a>.

Otherwise, this bit reflects the Security state of the physical address space of the translation. This means it reflects the effect of the NSTable bits of earlier levels of the translation table walk if those NSTable bits have an effect on the translation.

For a result from a Non-secure translation regime, this bit is <span class="small">UNKNOWN</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_par_el1_d128f0_128_sh">SH, bits \[8:7\]</span>  
Shareability attribute, for the returned output address.

| **SH** | **Meaning**      |
|--------|------------------|
| `'00'` | Non-shareable.   |
| `'10'` | Outer Shareable. |
| `'11'` | Inner Shareable. |

The value `'01'` is reserved.

> #### Note
>
> This field returns the value `'10'` for:
>
> - Any type of Device memory.
> - Normal memory with both Inner Non-cacheable and Outer Non-cacheable attributes.

The value returned in this field can be the resulting attribute, as determined by any permitted implementation choices and any applicable configuration bits, instead of the value that appears in the Translation table descriptor.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bits \[6:1\]  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_par_el1_d128f0_128_f">F, bit \[0\]</span>  
Indicates whether the instruction performed a successful address translation.

| **F** | **Meaning**                                 |
|-------|---------------------------------------------|
| `'0'` | Address translation completed successfully. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="fieldset_aarch64_par_el1_fieldset_1">When FEAT_D128 is implemented, GetPAR_EL1_D128() == `'1'`, and GetPAR_EL1_F() == `'1'`:</span>  
<div id="aarch64_par_el1_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f99?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f99" />

</div>

This section describes the register value returned by a fault on the execution of an Address translation instruction. Software might subsequently write a different value to the register, and that write does not affect the operation of the PE.

<span id="field_aarch64_par_el1_fieldset_1_reserved">Bits \[127:65\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_par_el1_fieldset_1_d128">D128, bit \[64\]</span>  
Indicates if the PAR_EL1 uses the 128-bit format.

| **D128** | **Meaning**                                                         |
|----------|---------------------------------------------------------------------|
| `'1'`    | PAR_EL1 uses the 128-bit format. PAR_EL1\[127:0\] holds valid data. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_par_el1_fieldset_1_implementation_defined"><span class="small">IMPLEMENTATION DEFINED</span>, bits \[63:56\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch64_PAR_EL1_fieldset_1_IMPLEMENTATION_DEFINED"><span class="small">IMPLEMENTATION DEFINED</span>, bits \[55:52\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span class="small">IMPLEMENTATION DEFINED</span>, bits \[51:48\]  
<span class="small">IMPLEMENTATION DEFINED</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch64_PAR_EL1_fieldset_1_Reserved">Bits \[47:16\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_par_el1_fieldset_1_dirtybit">DirtyBit, bit \[15\]</span>  
<span id="field_aarch64_par_el1_fieldset_1_dirtybit_dirtybit">When FEAT_S1PIE is implemented or FEAT_S2PIE is implemented:</span>  
DirtyBit flag.

If PAR_EL1.FST indicates a Permission fault for a stage of translation that is using Indirect Permissions, and dirty state is managed by software, then this field holds information about the fault.

| **DirtyBit** | **Meaning**                                     |
|--------------|-------------------------------------------------|
| `'0'`        | The Permission Fault is not due to dirty state. |
| `'1'`        | The Permission Fault is due to dirty state.     |

For any other fault or Access, this field is <span class="small">RES0</span>.

> #### Note
>
> At stage 1, dirty state is indicated by the nDirty bit in Block and Page descriptors. At stage 2, dirty state is indicated by the Dirty bit in Block and Page descriptors.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_par_el1_fieldset_1_dirtybit_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_par_el1_fieldset_1_overlay">Overlay, bit \[14\]</span>  
<span id="field_aarch64_par_el1_fieldset_1_overlay_overlay">When FEAT_S1POE is implemented or FEAT_S2POE is implemented:</span>  
Overlay flag.

If PAR_EL1.FST indicates a Permission fault for a stage of translation, then this field holds information about the fault.

| **Overlay** | **Meaning**                                       |
|-------------|---------------------------------------------------|
| `'0'`       | The Data Abort is not due to Overlay Permissions. |
| `'1'`       | The Data Abort is due to Overlay Permissions.     |

For any other fault, this field is <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_par_el1_fieldset_1_overlay_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_par_el1_fieldset_1_toplevel">TopLevel, bit \[13\]</span>  
<span id="field_aarch64_par_el1_fieldset_1_toplevel_toplevel">When FEAT_THE is implemented:</span>  
Fault due to TopLevel. Indicates if the fault was due to TopLevel.

| **TopLevel** | **Meaning**                   |
|--------------|-------------------------------|
| `'0'`        | Fault is not due to TopLevel. |
| `'1'`        | Fault is due to TopLevel.     |

For any other fault, this field is <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_par_el1_fieldset_1_toplevel_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_par_el1_fieldset_1_assuredonly">AssuredOnly, bit \[12\]</span>  
<span id="field_aarch64_par_el1_fieldset_1_assuredonly_assuredonly">When FEAT_THE is implemented:</span>  
AssuredOnly flag.

If PAR_EL1.S indicates a stage 2 fault, then this field holds information about the fault.

| **AssuredOnly** | **Meaning**                               |
|-----------------|-------------------------------------------|
| `'0'`           | The Data Abort is not due to AssuredOnly. |
| `'1'`           | The Data Abort is due to AssuredOnly.     |

For any other fault, this field is <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_par_el1_fieldset_1_assuredonly_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

Bit \[11\]  
Reserved, <span class="small">RES1</span>.

Bit \[10\]  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_par_el1_fieldset_1_s">S, bit \[9\]</span>  
Indicates the translation stage at which the translation aborted:

| **S** | **Meaning**                                                        |
|-------|--------------------------------------------------------------------|
| `'0'` | Translation aborted because of a fault in the stage 1 translation. |
| `'1'` | Translation aborted because of a fault in the stage 2 translation. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_par_el1_fieldset_1_ptw">PTW, bit \[8\]</span>  
If this bit is set to 1, it indicates the translation aborted because of a stage 2 fault during a stage 1 translation table walk.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bit \[7\]  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_par_el1_fieldset_1_fst">FST, bits \[6:1\]</span>  
Fault status code, as shown in the Data Abort ESR encoding.

| **FST**    | **Meaning**                                                                                                                   | **Applies when**                                              |
|------------|-------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------|
| `'000000'` | Address size fault, level 0 of translation or translation table base register.                                                |                                                               |
| `'000001'` | Address size fault, level 1.                                                                                                  |                                                               |
| `'000010'` | Address size fault, level 2.                                                                                                  |                                                               |
| `'000011'` | Address size fault, level 3.                                                                                                  |                                                               |
| `'000100'` | Translation fault, level 0.                                                                                                   |                                                               |
| `'000101'` | Translation fault, level 1.                                                                                                   |                                                               |
| `'000110'` | Translation fault, level 2.                                                                                                   |                                                               |
| `'000111'` | Translation fault, level 3.                                                                                                   |                                                               |
| `'001001'` | Access flag fault, level 1.                                                                                                   |                                                               |
| `'001010'` | Access flag fault, level 2.                                                                                                   |                                                               |
| `'001011'` | Access flag fault, level 3.                                                                                                   |                                                               |
| `'001000'` | Access flag fault, level 0.                                                                                                   | When FEAT_LPA2 is implemented                                 |
| `'001100'` | Permission fault, level 0.                                                                                                    | When FEAT_LPA2 is implemented                                 |
| `'001101'` | Permission fault, level 1.                                                                                                    |                                                               |
| `'001110'` | Permission fault, level 2.                                                                                                    |                                                               |
| `'001111'` | Permission fault, level 3.                                                                                                    |                                                               |
| `'011011'` | Synchronous parity or ECC error on memory access on translation table walk or hardware update of translation table, level -1. | When FEAT_LPA2 is implemented and FEAT_RAS is not implemented |
| `'011100'` | Synchronous parity or ECC error on memory access on translation table walk or hardware update of translation table, level 0.  | When FEAT_RAS is not implemented                              |
| `'011101'` | Synchronous parity or ECC error on memory access on translation table walk or hardware update of translation table, level 1.  | When FEAT_RAS is not implemented                              |
| `'011110'` | Synchronous parity or ECC error on memory access on translation table walk or hardware update of translation table, level 2.  | When FEAT_RAS is not implemented                              |
| `'011111'` | Synchronous parity or ECC error on memory access on translation table walk or hardware update of translation table, level 3.  | When FEAT_RAS is not implemented                              |
| `'100010'` | Granule Protection Fault on translation table walk or hardware update of translation table, level -2.                         | When FEAT_D128 is implemented and FEAT_RME is implemented     |
| `'100011'` | Granule Protection Fault on translation table walk or hardware update of translation table, level -1.                         | When FEAT_RME is implemented and FEAT_LPA2 is implemented     |
| `'100100'` | Granule Protection Fault on translation table walk or hardware update of translation table, level 0.                          | When FEAT_RME is implemented                                  |
| `'100101'` | Granule Protection Fault on translation table walk or hardware update of translation table, level 1.                          | When FEAT_RME is implemented                                  |
| `'100110'` | Granule Protection Fault on translation table walk or hardware update of translation table, level 2.                          | When FEAT_RME is implemented                                  |
| `'100111'` | Granule Protection Fault on translation table walk or hardware update of translation table, level 3.                          | When FEAT_RME is implemented                                  |
| `'101000'` | Granule Protection Fault, not on translation table walk or hardware update of translation table.                              | When FEAT_RME is implemented                                  |
| `'101001'` | Address size fault, level -1.                                                                                                 | When FEAT_LPA2 is implemented                                 |
| `'101010'` | Translation fault, level -2.                                                                                                  | When FEAT_D128 is implemented                                 |
| `'101011'` | Translation fault, level -1.                                                                                                  | When FEAT_LPA2 is implemented                                 |
| `'101100'` | Address Size fault, level -2.                                                                                                 | When FEAT_D128 is implemented                                 |
| `'110000'` | TLB conflict abort.                                                                                                           |                                                               |
| `'110001'` | Unsupported atomic hardware update fault.                                                                                     | When FEAT_HAF is implemented                                  |
| `'111101'` | Section Domain fault, from an AArch32 stage 1 EL1&0 translation regime using Short-descriptor translation table format.       | When FEAT_AA32EL1 is implemented                              |
| `'111110'` | Page Domain fault, from an AArch32 stage 1 EL1&0 translation regime using Short-descriptor translation table format.          | When FEAT_AA32EL1 is implemented                              |

> #### Note
>
> The encodings for FST do not include Synchronous External abort on translation table walk or hardware update of translation table, because these MMU faults are reported as a Data Abort exception instead of being recorded in PAR_EL1. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-2-MMU-faults-generated-by-address-translation-instructions?lang=en#mdsec_exceptions_to_reporting_the_fault_in_par_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-2-MMU-faults-generated-by-address-translation-instructions?lang=en#mdsec_exceptions_to_reporting_the_fault_in_par_el1">Exceptions to reporting the fault in PAR_EL1</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_par_el1_fieldset_1_f">F, bit \[0\]</span>  
Indicates whether the instruction performed a successful address translation.

| **F** | **Meaning**                  |
|-------|------------------------------|
| `'1'` | Address translation aborted. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="fieldset_aarch64_par_el1_d64f0_128">D64F0_128 variant used when FEAT_D128 is implemented, GetPAR_EL1_D128() == `'0'`, and GetPAR_EL1_F() == `'0'`:</span>  
<div id="aarch64_par_el1_d64f0_128_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8991b?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8991b" />

</div>

This section describes the register value returned by the successful execution of an Address translation instruction. Software might subsequently write a different value to the register, and that write does not affect the operation of the PE.

On a successful conversion, the PAR_EL1 can return a value that indicates the resulting attributes, rather than the values that appear in the Translation table descriptors. More precisely:

- The PAR_EL1.{ATTR, SH} fields are permitted to report the resulting attributes, as determined by any permitted implementation choices and any applicable configuration bits, instead of reporting the values that appear in the Translation table descriptors.
- See the PAR_EL1.NS bit description for constraints on the value it returns.

<span id="field_aarch64_par_el1_d64f0_128_reserved">Bits \[127:65\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_par_el1_d64f0_128_d128">D128, bit \[64\]</span>  
Indicates if the PAR_EL1 uses the 128-bit format.

| **D128** | **Meaning**                                                       |
|----------|-------------------------------------------------------------------|
| `'0'`    | PAR_EL1 uses the 64-bit format. PAR_EL1\[63:0\] holds valid data. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_par_el1_d64f0_128_attr">ATTR, bits \[63:56\]</span>  
Memory attributes for the returned output address. This field uses the same encoding as the Attr\<n\> fields in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-128-MAIR-EL1--Memory-Attribute-Indirection-Register--EL1-?lang=en#reg_aarch64_mair_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-128-MAIR-EL1--Memory-Attribute-Indirection-Register--EL1-?lang=en#reg_aarch64_mair_el1">MAIR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-129-MAIR-EL2--Memory-Attribute-Indirection-Register--EL2-?lang=en#reg_aarch64_mair_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-129-MAIR-EL2--Memory-Attribute-Indirection-Register--EL2-?lang=en#reg_aarch64_mair_el2">MAIR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-130-MAIR-EL3--Memory-Attribute-Indirection-Register--EL3-?lang=en#reg_aarch64_mair_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-130-MAIR-EL3--Memory-Attribute-Indirection-Register--EL3-?lang=en#reg_aarch64_mair_el3">MAIR_EL3</a>.

If FEAT_MTE_PERM is implemented and the instruction performed a stage 2 translation, the following additional encoding is defined:

| ATTR         | Meaning                                                                                                           |
|--------------|-------------------------------------------------------------------------------------------------------------------|
| `'11100000'` | Tagged NoTagAccess Normal Inner Write-Back, Outer Write-Back, Read-Allocate, Write-Allocate Non-transient memory. |

> #### Note
>
> This encoding in MAIR_ELx is Reserved.

The value returned in this field can be the resulting attribute that is actually implemented by the implementation, as determined by any permitted implementation choices and any applicable configuration bits, instead of the value that appears in the Translation table descriptor.

> #### Note
>
> The attributes presented are consistent with the stages of translation applied in the address translation instruction. If the instruction performed a stage 1 translation only, the attributes are from the stage 1 translation. If the instruction performed a stage 1 and stage 2 translation, the attributes are from the combined stage 1 and stage 2 translation.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch64_PAR_EL1_D64F0_128_Reserved">Bits \[55:52\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_par_el1_d64f0_128_pa">PA, bits \[51:12\] (D64F0_128 variant)</span>  
<span id="field_aarch64_par_el1_d64f0_128_pa_pa">When FEAT_LPA is implemented:</span>  
Output address. The output address (OA) corresponding to the supplied input address. This field returns address bits\[51:12\].

For implementations with fewer than 52 physical address bits, the corresponding upper bits in this field are <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="fieldset_aarch64_par_el1_d64f0_128_pa_conditional">Otherwise</span>  
<span id="field_aarch64_par_el1_d64f0_128_pa_conditional_reserved">Bits \[51:48\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_par_el1_d64f0_128_pa_conditional_pa">PA, bits \[47:12\]</span>  
Output address. The output address (OA) corresponding to the supplied input address. This field returns address bits\[47:12\].

For implementations with fewer than 48 physical address bits, the corresponding upper bits in this field are <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="fieldset_aarch64_par_el1_d64f0_128_nse">NSE, bit \[11\]</span>  
<span id="field_aarch64_par_el1_d64f0_128_nse_nse">When FEAT_RME is implemented:</span>  
Reports the NSE attribute for a translation table entry from the EL3 translation regime.

For a description of the values derived by evaluating NS and NSE together, see PAR_EL1.NS.

For a result from a Secure, Non-secure, or Realm translation regime, this bit is <span class="small">UNKNOWN</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_par_el1_d64f0_128_nse_reserved">Otherwise:</span>  
Reserved, <span class="small">RES1</span>.

<span id="field_aarch64_par_el1_d64f0_128_implementation_defined"><span class="small">IMPLEMENTATION DEFINED</span>, bit \[10\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="fieldset_aarch64_par_el1_d64f0_128_ns">NS, bit \[9\]</span>  
<span id="field_aarch64_par_el1_d64f0_128_ns_ns">When FEAT_RME is implemented:</span>  
Non-secure. The NS attribute for a translation table entry from a Secure translation regime, a Realm translation regime, and the EL3 translation regime.

For a result from an EL3 translation regime, NS and NSE are evaluated together to report the physical address space:

| NSE   | NS    | Meaning                                                    |
|-------|-------|------------------------------------------------------------|
| `'0'` | `'0'` | If FEAT_Secure is implemented, Secure. Otherwise reserved. |
| `'0'` | `'1'` | Non-secure.                                                |
| `'1'` | `'0'` | Root.                                                      |
| `'1'` | `'1'` | Realm.                                                     |

For a result from a Secure translation regime, when <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.EEL2 is 1, this bit distinguishes between the Secure and Non-secure intermediate physical address space of the translation for the instructions:

- In AArch64 state: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-8-AT-S1E1R--Address-Translate-Stage-1-EL1-Read?lang=en#reg_aarch64_at_s1e1r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-8-AT-S1E1R--Address-Translate-Stage-1-EL1-Read?lang=en#reg_aarch64_at_s1e1r">AT S1E1R</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-10-AT-S1E1W--Address-Translate-Stage-1-EL1-Write?lang=en#reg_aarch64_at_s1e1w" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-10-AT-S1E1W--Address-Translate-Stage-1-EL1-Write?lang=en#reg_aarch64_at_s1e1w">AT S1E1W</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-9-AT-S1E1RP--Address-Translate-Stage-1-EL1-Read-PAN?lang=en#reg_aarch64_at_s1e1rp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-9-AT-S1E1RP--Address-Translate-Stage-1-EL1-Read-PAN?lang=en#reg_aarch64_at_s1e1rp">AT S1E1RP</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-11-AT-S1E1WP--Address-Translate-Stage-1-EL1-Write-PAN?lang=en#reg_aarch64_at_s1e1wp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-11-AT-S1E1WP--Address-Translate-Stage-1-EL1-Write-PAN?lang=en#reg_aarch64_at_s1e1wp">AT S1E1WP</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-5-AT-S1E0R--Address-Translate-Stage-1-EL0-Read?lang=en#reg_aarch64_at_s1e0r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-5-AT-S1E0R--Address-Translate-Stage-1-EL0-Read?lang=en#reg_aarch64_at_s1e0r">AT S1E0R</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-6-AT-S1E0W--Address-Translate-Stage-1-EL0-Write?lang=en#reg_aarch64_at_s1e0w" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-6-AT-S1E0W--Address-Translate-Stage-1-EL0-Write?lang=en#reg_aarch64_at_s1e0w">AT S1E0W</a>.
- In AArch32 state: <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-13-ATS1CPR--Address-Translate-Stage-1-Current-state-PL1-Read?lang=en#reg_aarch32_ats1cpr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-13-ATS1CPR--Address-Translate-Stage-1-Current-state-PL1-Read?lang=en#reg_aarch32_ats1cpr">ATS1CPR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-15-ATS1CPW--Address-Translate-Stage-1-Current-state-PL1-Write?lang=en#reg_aarch32_ats1cpw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-15-ATS1CPW--Address-Translate-Stage-1-Current-state-PL1-Write?lang=en#reg_aarch32_ats1cpw">ATS1CPW</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-14-ATS1CPRP--Address-Translate-Stage-1-Current-state-PL1-Read-PAN?lang=en#reg_aarch32_ats1cprp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-14-ATS1CPRP--Address-Translate-Stage-1-Current-state-PL1-Read-PAN?lang=en#reg_aarch32_ats1cprp">ATS1CPRP</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-16-ATS1CPWP--Address-Translate-Stage-1-Current-state-PL1-Write-PAN?lang=en#reg_aarch32_ats1cpwp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-16-ATS1CPWP--Address-Translate-Stage-1-Current-state-PL1-Write-PAN?lang=en#reg_aarch32_ats1cpwp">ATS1CPWP</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-17-ATS1CUR--Address-Translate-Stage-1-Current-state-Unprivileged-Read?lang=en#reg_aarch32_ats1cur" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-17-ATS1CUR--Address-Translate-Stage-1-Current-state-Unprivileged-Read?lang=en#reg_aarch32_ats1cur">ATS1CUR</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-18-ATS1CUW--Address-Translate-Stage-1-Current-state-Unprivileged-Write?lang=en#reg_aarch32_ats1cuw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-18-ATS1CUW--Address-Translate-Stage-1-Current-state-Unprivileged-Write?lang=en#reg_aarch32_ats1cuw">ATS1CUW</a>.

Otherwise, this bit reflects the Security state of the physical address space of the translation. This means it reflects the effect of the NSTable bits of earlier levels of the translation table walk if those NSTable bits have an effect on the translation.

For a result from a Non-secure translation regime, this bit is <span class="small">UNKNOWN</span>.

For a result from an S1E1 or S1E0 operation on the Realm EL1&0 translation regime, this bit is <span class="small">UNKNOWN</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch64_PAR_EL1_D64F0_128_NS_NS">Otherwise:</span>  
Non-secure. The NS attribute for a translation table entry from a Secure translation regime.

For a result from a Secure translation regime, when <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.EEL2 is 1, this bit distinguishes between the Secure and Non-secure intermediate physical address space of the translation for the instructions:

- In AArch64 state: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-8-AT-S1E1R--Address-Translate-Stage-1-EL1-Read?lang=en#reg_aarch64_at_s1e1r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-8-AT-S1E1R--Address-Translate-Stage-1-EL1-Read?lang=en#reg_aarch64_at_s1e1r">AT S1E1R</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-10-AT-S1E1W--Address-Translate-Stage-1-EL1-Write?lang=en#reg_aarch64_at_s1e1w" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-10-AT-S1E1W--Address-Translate-Stage-1-EL1-Write?lang=en#reg_aarch64_at_s1e1w">AT S1E1W</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-9-AT-S1E1RP--Address-Translate-Stage-1-EL1-Read-PAN?lang=en#reg_aarch64_at_s1e1rp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-9-AT-S1E1RP--Address-Translate-Stage-1-EL1-Read-PAN?lang=en#reg_aarch64_at_s1e1rp">AT S1E1RP</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-11-AT-S1E1WP--Address-Translate-Stage-1-EL1-Write-PAN?lang=en#reg_aarch64_at_s1e1wp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-11-AT-S1E1WP--Address-Translate-Stage-1-EL1-Write-PAN?lang=en#reg_aarch64_at_s1e1wp">AT S1E1WP</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-5-AT-S1E0R--Address-Translate-Stage-1-EL0-Read?lang=en#reg_aarch64_at_s1e0r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-5-AT-S1E0R--Address-Translate-Stage-1-EL0-Read?lang=en#reg_aarch64_at_s1e0r">AT S1E0R</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-6-AT-S1E0W--Address-Translate-Stage-1-EL0-Write?lang=en#reg_aarch64_at_s1e0w" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-6-AT-S1E0W--Address-Translate-Stage-1-EL0-Write?lang=en#reg_aarch64_at_s1e0w">AT S1E0W</a>.
- In AArch32 state: <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-13-ATS1CPR--Address-Translate-Stage-1-Current-state-PL1-Read?lang=en#reg_aarch32_ats1cpr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-13-ATS1CPR--Address-Translate-Stage-1-Current-state-PL1-Read?lang=en#reg_aarch32_ats1cpr">ATS1CPR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-15-ATS1CPW--Address-Translate-Stage-1-Current-state-PL1-Write?lang=en#reg_aarch32_ats1cpw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-15-ATS1CPW--Address-Translate-Stage-1-Current-state-PL1-Write?lang=en#reg_aarch32_ats1cpw">ATS1CPW</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-14-ATS1CPRP--Address-Translate-Stage-1-Current-state-PL1-Read-PAN?lang=en#reg_aarch32_ats1cprp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-14-ATS1CPRP--Address-Translate-Stage-1-Current-state-PL1-Read-PAN?lang=en#reg_aarch32_ats1cprp">ATS1CPRP</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-16-ATS1CPWP--Address-Translate-Stage-1-Current-state-PL1-Write-PAN?lang=en#reg_aarch32_ats1cpwp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-16-ATS1CPWP--Address-Translate-Stage-1-Current-state-PL1-Write-PAN?lang=en#reg_aarch32_ats1cpwp">ATS1CPWP</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-17-ATS1CUR--Address-Translate-Stage-1-Current-state-Unprivileged-Read?lang=en#reg_aarch32_ats1cur" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-17-ATS1CUR--Address-Translate-Stage-1-Current-state-Unprivileged-Read?lang=en#reg_aarch32_ats1cur">ATS1CUR</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-18-ATS1CUW--Address-Translate-Stage-1-Current-state-Unprivileged-Write?lang=en#reg_aarch32_ats1cuw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-18-ATS1CUW--Address-Translate-Stage-1-Current-state-Unprivileged-Write?lang=en#reg_aarch32_ats1cuw">ATS1CUW</a>.

Otherwise, this bit reflects the Security state of the physical address space of the translation. This means it reflects the effect of the NSTable bits of earlier levels of the translation table walk if those NSTable bits have an effect on the translation.

For a result from a Non-secure translation regime, this bit is <span class="small">UNKNOWN</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_par_el1_d64f0_128_sh">SH, bits \[8:7\]</span>  
Shareability attribute, for the returned output address.

| **SH** | **Meaning**      |
|--------|------------------|
| `'00'` | Non-shareable.   |
| `'10'` | Outer Shareable. |
| `'11'` | Inner Shareable. |

The value `'01'` is reserved.

> #### Note
>
> This field returns the value `'10'` for:
>
> - Any type of Device memory.
> - Normal memory with both Inner Non-cacheable and Outer Non-cacheable attributes.

The value returned in this field can be the resulting attribute, as determined by any permitted implementation choices and any applicable configuration bits, instead of the value that appears in the Translation table descriptor.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bits \[6:1\]  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_par_el1_d64f0_128_f">F, bit \[0\]</span>  
Indicates whether the instruction performed a successful address translation.

| **F** | **Meaning**                                 |
|-------|---------------------------------------------|
| `'0'` | Address translation completed successfully. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="fieldset_aarch64_par_el1_fieldset_3">When FEAT_D128 is implemented, GetPAR_EL1_D128() == `'0'`, and GetPAR_EL1_F() == `'1'`:</span>  
<div id="aarch64_par_el1_fieldset_3_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a82f?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a82f" />

</div>

This section describes the register value returned by a fault on the execution of an Address translation instruction. Software might subsequently write a different value to the register, and that write does not affect the operation of the PE.

<span id="field_aarch64_par_el1_fieldset_3_reserved">Bits \[127:65\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_par_el1_fieldset_3_d128">D128, bit \[64\]</span>  
Indicates if the PAR_EL1 uses the 128-bit format.

| **D128** | **Meaning**                                                       |
|----------|-------------------------------------------------------------------|
| `'0'`    | PAR_EL1 uses the 64-bit format. PAR_EL1\[63:0\] holds valid data. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_par_el1_fieldset_3_implementation_defined"><span class="small">IMPLEMENTATION DEFINED</span>, bits \[63:56\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch64_PAR_EL1_fieldset_3_IMPLEMENTATION_DEFINED"><span class="small">IMPLEMENTATION DEFINED</span>, bits \[55:52\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span class="small">IMPLEMENTATION DEFINED</span>, bits \[51:48\]  
<span class="small">IMPLEMENTATION DEFINED</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch64_PAR_EL1_fieldset_3_Reserved">Bits \[47:16\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_par_el1_fieldset_3_dirtybit">DirtyBit, bit \[15\]</span>  
<span id="field_aarch64_par_el1_fieldset_3_dirtybit_dirtybit">When FEAT_S1PIE is implemented or FEAT_S2PIE is implemented:</span>  
DirtyBit flag.

If PAR_EL1.FST indicates a Permission fault for a stage of translation that is using Indirect Permissions, and dirty state is managed by software, then this field holds information about the fault.

| **DirtyBit** | **Meaning**                                                     |
|--------------|-----------------------------------------------------------------|
| `'0'`        | The Permission Fault is not due to nDirty State or Dirty State. |
| `'1'`        | The Permission Fault is due to nDirty State or Dirty State.     |

For any other fault or Access, this field is <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_par_el1_fieldset_3_dirtybit_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_par_el1_fieldset_3_overlay">Overlay, bit \[14\]</span>  
<span id="field_aarch64_par_el1_fieldset_3_overlay_overlay">When FEAT_S1POE is implemented or FEAT_S2POE is implemented:</span>  
Overlay flag.

If PAR_EL1.FST indicates a Permission fault for a stage of translation, then this field holds information about the fault.

| **Overlay** | **Meaning**                                       |
|-------------|---------------------------------------------------|
| `'0'`       | The Data Abort is not due to Overlay Permissions. |
| `'1'`       | The Data Abort is due to Overlay Permissions.     |

For any other fault, this field is <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_par_el1_fieldset_3_overlay_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_par_el1_fieldset_3_toplevel">TopLevel, bit \[13\]</span>  
<span id="field_aarch64_par_el1_fieldset_3_toplevel_toplevel">When FEAT_THE is implemented:</span>  
Fault due to TopLevel. Indicates if the fault was due to TopLevel.

| **TopLevel** | **Meaning**                   |
|--------------|-------------------------------|
| `'0'`        | Fault is not due to TopLevel. |
| `'1'`        | Fault is due to TopLevel.     |

For any other fault, this field is <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_par_el1_fieldset_3_toplevel_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_par_el1_fieldset_3_assuredonly">AssuredOnly, bit \[12\]</span>  
<span id="field_aarch64_par_el1_fieldset_3_assuredonly_assuredonly">When FEAT_THE is implemented:</span>  
AssuredOnly flag.

If PAR_EL1.S indicates a stage 2 fault, then this field holds information about the fault.

| **AssuredOnly** | **Meaning**                               |
|-----------------|-------------------------------------------|
| `'0'`           | The Data Abort is not due to AssuredOnly. |
| `'1'`           | The Data Abort is due to AssuredOnly.     |

For any other fault, this field is <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_par_el1_fieldset_3_assuredonly_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

Bit \[11\]  
Reserved, <span class="small">RES1</span>.

Bit \[10\]  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_par_el1_fieldset_3_s">S, bit \[9\]</span>  
Indicates the translation stage at which the translation aborted:

| **S** | **Meaning**                                                        |
|-------|--------------------------------------------------------------------|
| `'0'` | Translation aborted because of a fault in the stage 1 translation. |
| `'1'` | Translation aborted because of a fault in the stage 2 translation. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_par_el1_fieldset_3_ptw">PTW, bit \[8\]</span>  
If this bit is set to 1, it indicates the translation aborted because of a stage 2 fault during a stage 1 translation table walk.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bit \[7\]  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_par_el1_fieldset_3_fst">FST, bits \[6:1\]</span>  
Fault status code, as shown in the Data Abort exception ESR encoding.

| **FST**    | **Meaning**                                                                                                                   | **Applies when**                                              |
|------------|-------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------|
| `'000000'` | Address size fault, level 0 of translation or translation table base register.                                                |                                                               |
| `'000001'` | Address size fault, level 1.                                                                                                  |                                                               |
| `'000010'` | Address size fault, level 2.                                                                                                  |                                                               |
| `'000011'` | Address size fault, level 3.                                                                                                  |                                                               |
| `'000100'` | Translation fault, level 0.                                                                                                   |                                                               |
| `'000101'` | Translation fault, level 1.                                                                                                   |                                                               |
| `'000110'` | Translation fault, level 2.                                                                                                   |                                                               |
| `'000111'` | Translation fault, level 3.                                                                                                   |                                                               |
| `'001001'` | Access flag fault, level 1.                                                                                                   |                                                               |
| `'001010'` | Access flag fault, level 2.                                                                                                   |                                                               |
| `'001011'` | Access flag fault, level 3.                                                                                                   |                                                               |
| `'001000'` | Access flag fault, level 0.                                                                                                   | When FEAT_LPA2 is implemented                                 |
| `'001100'` | Permission fault, level 0.                                                                                                    | When FEAT_LPA2 is implemented                                 |
| `'001101'` | Permission fault, level 1.                                                                                                    |                                                               |
| `'001110'` | Permission fault, level 2.                                                                                                    |                                                               |
| `'001111'` | Permission fault, level 3.                                                                                                    |                                                               |
| `'011011'` | Synchronous parity or ECC error on memory access on translation table walk or hardware update of translation table, level -1. | When FEAT_LPA2 is implemented and FEAT_RAS is not implemented |
| `'011100'` | Synchronous parity or ECC error on memory access on translation table walk or hardware update of translation table, level 0.  | When FEAT_RAS is not implemented                              |
| `'011101'` | Synchronous parity or ECC error on memory access on translation table walk or hardware update of translation table, level 1.  | When FEAT_RAS is not implemented                              |
| `'011110'` | Synchronous parity or ECC error on memory access on translation table walk or hardware update of translation table, level 2.  | When FEAT_RAS is not implemented                              |
| `'011111'` | Synchronous parity or ECC error on memory access on translation table walk or hardware update of translation table, level 3.  | When FEAT_RAS is not implemented                              |
| `'100010'` | Granule Protection Fault on translation table walk or hardware update of translation table, level -2.                         | When FEAT_D128 is implemented and FEAT_RME is implemented     |
| `'100011'` | Granule Protection Fault on translation table walk or hardware update of translation table, level -1.                         | When FEAT_RME is implemented and FEAT_LPA2 is implemented     |
| `'100100'` | Granule Protection Fault on translation table walk or hardware update of translation table, level 0.                          | When FEAT_RME is implemented                                  |
| `'100101'` | Granule Protection Fault on translation table walk or hardware update of translation table, level 1.                          | When FEAT_RME is implemented                                  |
| `'100110'` | Granule Protection Fault on translation table walk or hardware update of translation table, level 2.                          | When FEAT_RME is implemented                                  |
| `'100111'` | Granule Protection Fault on translation table walk or hardware update of translation table, level 3.                          | When FEAT_RME is implemented                                  |
| `'101000'` | Granule Protection Fault, not on translation table walk or hardware update of translation table.                              | When FEAT_RME is implemented                                  |
| `'101001'` | Address size fault, level -1.                                                                                                 | When FEAT_LPA2 is implemented                                 |
| `'101010'` | Translation fault, level -2.                                                                                                  | When FEAT_D128 is implemented                                 |
| `'101011'` | Translation fault, level -1.                                                                                                  | When FEAT_LPA2 is implemented                                 |
| `'101100'` | Address Size fault, level -2.                                                                                                 | When FEAT_D128 is implemented                                 |
| `'110000'` | TLB conflict abort.                                                                                                           |                                                               |
| `'110001'` | Unsupported atomic hardware update fault.                                                                                     | When FEAT_HAF is implemented                                  |
| `'111101'` | Section Domain fault, from an AArch32 stage 1 EL1&0 translation regime using Short-descriptor translation table format.       | When FEAT_AA32EL1 is implemented                              |
| `'111110'` | Page Domain fault, from an AArch32 stage 1 EL1&0 translation regime using Short-descriptor translation table format.          | When FEAT_AA32EL1 is implemented                              |

> #### Note
>
> The encodings for FST do not include Synchronous External abort on translation table walk or hardware update of translation table, because these MMU faults are reported as a Data Abort exception instead of being recorded in PAR_EL1. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-2-MMU-faults-generated-by-address-translation-instructions?lang=en#mdsec_exceptions_to_reporting_the_fault_in_par_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-2-MMU-faults-generated-by-address-translation-instructions?lang=en#mdsec_exceptions_to_reporting_the_fault_in_par_el1">Exceptions to reporting the fault in PAR_EL1</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_par_el1_fieldset_3_f">F, bit \[0\]</span>  
Indicates whether the instruction performed a successful address translation.

| **F** | **Meaning**                  |
|-------|------------------------------|
| `'1'` | Address translation aborted. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="fieldset_aarch64_par_el1_f0_64">F0_64 variant used when FEAT_D128 is not implemented and GetPAR_EL1_F() == `'0'`:</span>  
<div id="aarch64_par_el1_f0_64_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af93?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af93" />

</div>

This section describes the register value returned by the successful execution of an Address translation instruction. Software might subsequently write a different value to the register, and that write does not affect the operation of the PE.

On a successful conversion, the PAR_EL1 can return a value that indicates the resulting attributes, rather than the values that appear in the Translation table descriptors. More precisely:

- The PAR_EL1.{ATTR, SH} fields are permitted to report the resulting attributes, as determined by any permitted implementation choices and any applicable configuration bits, instead of reporting the values that appear in the Translation table descriptors.
- See the PAR_EL1.NS bit description for constraints on the value it returns.

<span id="field_aarch64_par_el1_f0_64_attr">ATTR, bits \[63:56\]</span>  
Memory attributes for the returned output address. This field uses the same encoding as the Attr\<n\> fields in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-128-MAIR-EL1--Memory-Attribute-Indirection-Register--EL1-?lang=en#reg_aarch64_mair_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-128-MAIR-EL1--Memory-Attribute-Indirection-Register--EL1-?lang=en#reg_aarch64_mair_el1">MAIR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-129-MAIR-EL2--Memory-Attribute-Indirection-Register--EL2-?lang=en#reg_aarch64_mair_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-129-MAIR-EL2--Memory-Attribute-Indirection-Register--EL2-?lang=en#reg_aarch64_mair_el2">MAIR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-130-MAIR-EL3--Memory-Attribute-Indirection-Register--EL3-?lang=en#reg_aarch64_mair_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-130-MAIR-EL3--Memory-Attribute-Indirection-Register--EL3-?lang=en#reg_aarch64_mair_el3">MAIR_EL3</a>.

If FEAT_MTE_PERM is implemented and the instruction performed a stage 2 translation, the following additional encoding is defined:

| ATTR         | Meaning                                                                                                           |
|--------------|-------------------------------------------------------------------------------------------------------------------|
| `'11100000'` | Tagged NoTagAccess Normal Inner Write-Back, Outer Write-Back, Read-Allocate, Write-Allocate Non-transient memory. |

> #### Note
>
> This encoding in MAIR_ELx is Reserved.

The value returned in this field can be the resulting attribute that is actually implemented by the implementation, as determined by any permitted implementation choices and any applicable configuration bits, instead of the value that appears in the Translation table descriptor.

> #### Note
>
> The attributes presented are consistent with the stages of translation applied in the address translation instruction. If the instruction performed a stage 1 translation only, the attributes are from the stage 1 translation. If the instruction performed a stage 1 and stage 2 translation, the attributes are from the combined stage 1 and stage 2 translation.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_par_el1_f0_64_reserved">Bits \[55:52\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_par_el1_f0_64_pa">PA, bits \[51:12\] (F0_64 variant)</span>  
<span id="field_aarch64_par_el1_f0_64_pa_pa">When FEAT_LPA is implemented:</span>  
Output address. The output address (OA) corresponding to the supplied input address. This field returns address bits\[51:12\].

For implementations with fewer than 52 physical address bits, the corresponding upper bits in this field are <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="fieldset_aarch64_par_el1_f0_64_pa_conditional">Otherwise</span>  
<span id="field_aarch64_par_el1_f0_64_pa_conditional_reserved">Bits \[51:48\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_par_el1_f0_64_pa_conditional_pa">PA, bits \[47:12\]</span>  
Output address. The output address (OA) corresponding to the supplied input address. This field returns address bits\[47:12\].

For implementations with fewer than 48 physical address bits, the corresponding upper bits in this field are <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="fieldset_aarch64_par_el1_f0_64_nse">NSE, bit \[11\]</span>  
<span id="field_aarch64_par_el1_f0_64_nse_nse">When FEAT_RME is implemented:</span>  
Reports the NSE attribute for a translation table entry from the EL3 translation regime.

For a description of the values derived by evaluating NS and NSE together, see PAR_EL1.NS.

For a result from a Secure, Non-secure, or Realm translation regime, this bit is <span class="small">UNKNOWN</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_par_el1_f0_64_nse_reserved">Otherwise:</span>  
Reserved, <span class="small">RES1</span>.

<span id="field_aarch64_par_el1_f0_64_implementation_defined"><span class="small">IMPLEMENTATION DEFINED</span>, bit \[10\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="fieldset_aarch64_par_el1_f0_64_ns">NS, bit \[9\]</span>  
<span id="field_aarch64_par_el1_f0_64_ns_ns">When FEAT_RME is implemented:</span>  
Non-secure. The NS attribute for a translation table entry from a Secure translation regime, a Realm translation regime, and the EL3 translation regime.

For a result from an EL3 translation regime, NS and NSE are evaluated together to report the physical address space:

| NSE   | NS    | Meaning                                                    |
|-------|-------|------------------------------------------------------------|
| `'0'` | `'0'` | If FEAT_Secure is implemented, Secure. Otherwise reserved. |
| `'0'` | `'1'` | Non-secure.                                                |
| `'1'` | `'0'` | Root.                                                      |
| `'1'` | `'1'` | Realm.                                                     |

For a result from a Secure translation regime, when <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.EEL2 is 1, this bit distinguishes between the Secure and Non-secure intermediate physical address space of the translation for the instructions:

- In AArch64 state: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-8-AT-S1E1R--Address-Translate-Stage-1-EL1-Read?lang=en#reg_aarch64_at_s1e1r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-8-AT-S1E1R--Address-Translate-Stage-1-EL1-Read?lang=en#reg_aarch64_at_s1e1r">AT S1E1R</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-10-AT-S1E1W--Address-Translate-Stage-1-EL1-Write?lang=en#reg_aarch64_at_s1e1w" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-10-AT-S1E1W--Address-Translate-Stage-1-EL1-Write?lang=en#reg_aarch64_at_s1e1w">AT S1E1W</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-9-AT-S1E1RP--Address-Translate-Stage-1-EL1-Read-PAN?lang=en#reg_aarch64_at_s1e1rp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-9-AT-S1E1RP--Address-Translate-Stage-1-EL1-Read-PAN?lang=en#reg_aarch64_at_s1e1rp">AT S1E1RP</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-11-AT-S1E1WP--Address-Translate-Stage-1-EL1-Write-PAN?lang=en#reg_aarch64_at_s1e1wp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-11-AT-S1E1WP--Address-Translate-Stage-1-EL1-Write-PAN?lang=en#reg_aarch64_at_s1e1wp">AT S1E1WP</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-5-AT-S1E0R--Address-Translate-Stage-1-EL0-Read?lang=en#reg_aarch64_at_s1e0r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-5-AT-S1E0R--Address-Translate-Stage-1-EL0-Read?lang=en#reg_aarch64_at_s1e0r">AT S1E0R</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-6-AT-S1E0W--Address-Translate-Stage-1-EL0-Write?lang=en#reg_aarch64_at_s1e0w" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-6-AT-S1E0W--Address-Translate-Stage-1-EL0-Write?lang=en#reg_aarch64_at_s1e0w">AT S1E0W</a>.
- In AArch32 state: <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-13-ATS1CPR--Address-Translate-Stage-1-Current-state-PL1-Read?lang=en#reg_aarch32_ats1cpr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-13-ATS1CPR--Address-Translate-Stage-1-Current-state-PL1-Read?lang=en#reg_aarch32_ats1cpr">ATS1CPR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-15-ATS1CPW--Address-Translate-Stage-1-Current-state-PL1-Write?lang=en#reg_aarch32_ats1cpw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-15-ATS1CPW--Address-Translate-Stage-1-Current-state-PL1-Write?lang=en#reg_aarch32_ats1cpw">ATS1CPW</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-14-ATS1CPRP--Address-Translate-Stage-1-Current-state-PL1-Read-PAN?lang=en#reg_aarch32_ats1cprp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-14-ATS1CPRP--Address-Translate-Stage-1-Current-state-PL1-Read-PAN?lang=en#reg_aarch32_ats1cprp">ATS1CPRP</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-16-ATS1CPWP--Address-Translate-Stage-1-Current-state-PL1-Write-PAN?lang=en#reg_aarch32_ats1cpwp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-16-ATS1CPWP--Address-Translate-Stage-1-Current-state-PL1-Write-PAN?lang=en#reg_aarch32_ats1cpwp">ATS1CPWP</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-17-ATS1CUR--Address-Translate-Stage-1-Current-state-Unprivileged-Read?lang=en#reg_aarch32_ats1cur" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-17-ATS1CUR--Address-Translate-Stage-1-Current-state-Unprivileged-Read?lang=en#reg_aarch32_ats1cur">ATS1CUR</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-18-ATS1CUW--Address-Translate-Stage-1-Current-state-Unprivileged-Write?lang=en#reg_aarch32_ats1cuw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-18-ATS1CUW--Address-Translate-Stage-1-Current-state-Unprivileged-Write?lang=en#reg_aarch32_ats1cuw">ATS1CUW</a>.

Otherwise, this bit reflects the Security state of the physical address space of the translation. This means it reflects the effect of the NSTable bits of earlier levels of the translation table walk if those NSTable bits have an effect on the translation.

For a result from a Non-secure translation regime, this bit is <span class="small">UNKNOWN</span>.

For a result from an S1E1 or S1E0 operation on the Realm EL1&0 translation regime, this bit is <span class="small">UNKNOWN</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch64_PAR_EL1_F0_64_NS_NS">Otherwise:</span>  
Non-secure. The NS attribute for a translation table entry from a Secure translation regime.

For a result from a Secure translation regime, when <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.EEL2 is 1, this bit distinguishes between the Secure and Non-secure intermediate physical address space of the translation for the instructions:

- In AArch64 state: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-8-AT-S1E1R--Address-Translate-Stage-1-EL1-Read?lang=en#reg_aarch64_at_s1e1r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-8-AT-S1E1R--Address-Translate-Stage-1-EL1-Read?lang=en#reg_aarch64_at_s1e1r">AT S1E1R</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-10-AT-S1E1W--Address-Translate-Stage-1-EL1-Write?lang=en#reg_aarch64_at_s1e1w" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-10-AT-S1E1W--Address-Translate-Stage-1-EL1-Write?lang=en#reg_aarch64_at_s1e1w">AT S1E1W</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-9-AT-S1E1RP--Address-Translate-Stage-1-EL1-Read-PAN?lang=en#reg_aarch64_at_s1e1rp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-9-AT-S1E1RP--Address-Translate-Stage-1-EL1-Read-PAN?lang=en#reg_aarch64_at_s1e1rp">AT S1E1RP</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-11-AT-S1E1WP--Address-Translate-Stage-1-EL1-Write-PAN?lang=en#reg_aarch64_at_s1e1wp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-11-AT-S1E1WP--Address-Translate-Stage-1-EL1-Write-PAN?lang=en#reg_aarch64_at_s1e1wp">AT S1E1WP</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-5-AT-S1E0R--Address-Translate-Stage-1-EL0-Read?lang=en#reg_aarch64_at_s1e0r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-5-AT-S1E0R--Address-Translate-Stage-1-EL0-Read?lang=en#reg_aarch64_at_s1e0r">AT S1E0R</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-6-AT-S1E0W--Address-Translate-Stage-1-EL0-Write?lang=en#reg_aarch64_at_s1e0w" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation/-C5-4-6-AT-S1E0W--Address-Translate-Stage-1-EL0-Write?lang=en#reg_aarch64_at_s1e0w">AT S1E0W</a>.
- In AArch32 state: <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-13-ATS1CPR--Address-Translate-Stage-1-Current-state-PL1-Read?lang=en#reg_aarch32_ats1cpr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-13-ATS1CPR--Address-Translate-Stage-1-Current-state-PL1-Read?lang=en#reg_aarch32_ats1cpr">ATS1CPR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-15-ATS1CPW--Address-Translate-Stage-1-Current-state-PL1-Write?lang=en#reg_aarch32_ats1cpw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-15-ATS1CPW--Address-Translate-Stage-1-Current-state-PL1-Write?lang=en#reg_aarch32_ats1cpw">ATS1CPW</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-14-ATS1CPRP--Address-Translate-Stage-1-Current-state-PL1-Read-PAN?lang=en#reg_aarch32_ats1cprp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-14-ATS1CPRP--Address-Translate-Stage-1-Current-state-PL1-Read-PAN?lang=en#reg_aarch32_ats1cprp">ATS1CPRP</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-16-ATS1CPWP--Address-Translate-Stage-1-Current-state-PL1-Write-PAN?lang=en#reg_aarch32_ats1cpwp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-16-ATS1CPWP--Address-Translate-Stage-1-Current-state-PL1-Write-PAN?lang=en#reg_aarch32_ats1cpwp">ATS1CPWP</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-17-ATS1CUR--Address-Translate-Stage-1-Current-state-Unprivileged-Read?lang=en#reg_aarch32_ats1cur" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-17-ATS1CUR--Address-Translate-Stage-1-Current-state-Unprivileged-Read?lang=en#reg_aarch32_ats1cur">ATS1CUR</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-18-ATS1CUW--Address-Translate-Stage-1-Current-state-Unprivileged-Write?lang=en#reg_aarch32_ats1cuw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-18-ATS1CUW--Address-Translate-Stage-1-Current-state-Unprivileged-Write?lang=en#reg_aarch32_ats1cuw">ATS1CUW</a>.

Otherwise, this bit reflects the Security state of the physical address space of the translation. This means it reflects the effect of the NSTable bits of earlier levels of the translation table walk if those NSTable bits have an effect on the translation.

For a result from a Non-secure translation regime, this bit is <span class="small">UNKNOWN</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_par_el1_f0_64_sh">SH, bits \[8:7\]</span>  
Shareability attribute, for the returned output address.

| **SH** | **Meaning**      |
|--------|------------------|
| `'00'` | Non-shareable.   |
| `'10'` | Outer Shareable. |
| `'11'` | Inner Shareable. |

The value `'01'` is reserved.

> #### Note
>
> This field returns the value `'10'` for:
>
> - Any type of Device memory.
> - Normal memory with both Inner Non-cacheable and Outer Non-cacheable attributes.

The value returned in this field can be the resulting attribute, as determined by any permitted implementation choices and any applicable configuration bits, instead of the value that appears in the Translation table descriptor.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch64_PAR_EL1_F0_64_Reserved">Bits \[6:1\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_par_el1_f0_64_f">F, bit \[0\]</span>  
Indicates whether the instruction performed a successful address translation.

| **F** | **Meaning**                                 |
|-------|---------------------------------------------|
| `'0'` | Address translation completed successfully. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="fieldset_aarch64_par_el1_fieldset_5">When FEAT_D128 is not implemented and GetPAR_EL1_F() == `'1'`:</span>  
<div id="aarch64_par_el1_fieldset_5_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89ba3?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89ba3" />

</div>

This section describes the register value returned by a fault on the execution of an Address translation instruction. Software might subsequently write a different value to the register, and that write does not affect the operation of the PE.

<span id="field_aarch64_par_el1_fieldset_5_implementation_defined"><span class="small">IMPLEMENTATION DEFINED</span>, bits \[63:56\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch64_PAR_EL1_fieldset_5_IMPLEMENTATION_DEFINED"><span class="small">IMPLEMENTATION DEFINED</span>, bits \[55:52\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span class="small">IMPLEMENTATION DEFINED</span>, bits \[51:48\]  
<span class="small">IMPLEMENTATION DEFINED</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_par_el1_fieldset_5_reserved">Bits \[47:16\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_par_el1_fieldset_5_dirtybit">DirtyBit, bit \[15\]</span>  
<span id="field_aarch64_par_el1_fieldset_5_dirtybit_dirtybit">When FEAT_S1PIE is implemented or FEAT_S2PIE is implemented:</span>  
DirtyBit flag.

If PAR_EL1.FST indicates a Permission fault for a stage of translation that is using Indirect Permissions, and dirty state is managed by software, then this field holds information about the fault.

| **DirtyBit** | **Meaning**                                                     |
|--------------|-----------------------------------------------------------------|
| `'0'`        | The Permission Fault is not due to nDirty State or Dirty State. |
| `'1'`        | The Permission Fault is due to nDirty State or Dirty State.     |

For any other fault or Access, this field is <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_par_el1_fieldset_5_dirtybit_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_par_el1_fieldset_5_overlay">Overlay, bit \[14\]</span>  
<span id="field_aarch64_par_el1_fieldset_5_overlay_overlay">When FEAT_S1POE is implemented or FEAT_S2POE is implemented:</span>  
Overlay flag.

If PAR_EL1.FST indicates a Permission fault for a stage of translation, then this field holds information about the fault.

| **Overlay** | **Meaning**                                       |
|-------------|---------------------------------------------------|
| `'0'`       | The Data Abort is not due to Overlay Permissions. |
| `'1'`       | The Data Abort is due to Overlay Permissions.     |

For any other fault, this field is <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_par_el1_fieldset_5_overlay_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_par_el1_fieldset_5_toplevel">TopLevel, bit \[13\]</span>  
<span id="field_aarch64_par_el1_fieldset_5_toplevel_toplevel">When FEAT_THE is implemented:</span>  
Fault due to TopLevel. Indicates if the fault was due to TopLevel.

| **TopLevel** | **Meaning**                   |
|--------------|-------------------------------|
| `'0'`        | Fault is not due to TopLevel. |
| `'1'`        | Fault is due to TopLevel.     |

For any other fault, this field is <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_par_el1_fieldset_5_toplevel_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_par_el1_fieldset_5_assuredonly">AssuredOnly, bit \[12\]</span>  
<span id="field_aarch64_par_el1_fieldset_5_assuredonly_assuredonly">When FEAT_THE is implemented:</span>  
AssuredOnly flag.

If PAR_EL1.S indicates a stage 2 fault, then this field holds information about the fault.

| **AssuredOnly** | **Meaning**                               |
|-----------------|-------------------------------------------|
| `'0'`           | The Data Abort is not due to AssuredOnly. |
| `'1'`           | The Data Abort is due to AssuredOnly.     |

For any other fault, this field is <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_par_el1_fieldset_5_assuredonly_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_AArch64_PAR_EL1_fieldset_5_Reserved">Bit \[11\]</span>  
Reserved, <span class="small">RES1</span>.

Bit \[10\]  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_par_el1_fieldset_5_s">S, bit \[9\]</span>  
Indicates the translation stage at which the translation aborted:

| **S** | **Meaning**                                                        |
|-------|--------------------------------------------------------------------|
| `'0'` | Translation aborted because of a fault in the stage 1 translation. |
| `'1'` | Translation aborted because of a fault in the stage 2 translation. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_par_el1_fieldset_5_ptw">PTW, bit \[8\]</span>  
If this bit is set to 1, it indicates the translation aborted because of a stage 2 fault during a stage 1 translation table walk.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bit \[7\]  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_par_el1_fieldset_5_fst">FST, bits \[6:1\]</span>  
Fault status code, as shown in the Data Abort exception ESR encoding.

| **FST**    | **Meaning**                                                                                                                   | **Applies when**                                              |
|------------|-------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------|
| `'000000'` | Address size fault, level 0 of translation or translation table base register.                                                |                                                               |
| `'000001'` | Address size fault, level 1.                                                                                                  |                                                               |
| `'000010'` | Address size fault, level 2.                                                                                                  |                                                               |
| `'000011'` | Address size fault, level 3.                                                                                                  |                                                               |
| `'000100'` | Translation fault, level 0.                                                                                                   |                                                               |
| `'000101'` | Translation fault, level 1.                                                                                                   |                                                               |
| `'000110'` | Translation fault, level 2.                                                                                                   |                                                               |
| `'000111'` | Translation fault, level 3.                                                                                                   |                                                               |
| `'001001'` | Access flag fault, level 1.                                                                                                   |                                                               |
| `'001010'` | Access flag fault, level 2.                                                                                                   |                                                               |
| `'001011'` | Access flag fault, level 3.                                                                                                   |                                                               |
| `'001000'` | Access flag fault, level 0.                                                                                                   | When FEAT_LPA2 is implemented                                 |
| `'001100'` | Permission fault, level 0.                                                                                                    | When FEAT_LPA2 is implemented                                 |
| `'001101'` | Permission fault, level 1.                                                                                                    |                                                               |
| `'001110'` | Permission fault, level 2.                                                                                                    |                                                               |
| `'001111'` | Permission fault, level 3.                                                                                                    |                                                               |
| `'011011'` | Synchronous parity or ECC error on memory access on translation table walk or hardware update of translation table, level -1. | When FEAT_LPA2 is implemented and FEAT_RAS is not implemented |
| `'011100'` | Synchronous parity or ECC error on memory access on translation table walk or hardware update of translation table, level 0.  | When FEAT_RAS is not implemented                              |
| `'011101'` | Synchronous parity or ECC error on memory access on translation table walk or hardware update of translation table, level 1.  | When FEAT_RAS is not implemented                              |
| `'011110'` | Synchronous parity or ECC error on memory access on translation table walk or hardware update of translation table, level 2.  | When FEAT_RAS is not implemented                              |
| `'011111'` | Synchronous parity or ECC error on memory access on translation table walk or hardware update of translation table, level 3.  | When FEAT_RAS is not implemented                              |
| `'100010'` | Granule Protection Fault on translation table walk or hardware update of translation table, level -2.                         | When FEAT_D128 is implemented and FEAT_RME is implemented     |
| `'100011'` | Granule Protection Fault on translation table walk or hardware update of translation table, level -1.                         | When FEAT_RME is implemented and FEAT_LPA2 is implemented     |
| `'100100'` | Granule Protection Fault on translation table walk or hardware update of translation table, level 0.                          | When FEAT_RME is implemented                                  |
| `'100101'` | Granule Protection Fault on translation table walk or hardware update of translation table, level 1.                          | When FEAT_RME is implemented                                  |
| `'100110'` | Granule Protection Fault on translation table walk or hardware update of translation table, level 2.                          | When FEAT_RME is implemented                                  |
| `'100111'` | Granule Protection Fault on translation table walk or hardware update of translation table, level 3.                          | When FEAT_RME is implemented                                  |
| `'101000'` | Granule Protection Fault, not on translation table walk or hardware update of translation table.                              | When FEAT_RME is implemented                                  |
| `'101001'` | Address size fault, level -1.                                                                                                 | When FEAT_LPA2 is implemented                                 |
| `'101010'` | Translation fault, level -2.                                                                                                  | When FEAT_D128 is implemented                                 |
| `'101011'` | Translation fault, level -1.                                                                                                  | When FEAT_LPA2 is implemented                                 |
| `'101100'` | Address Size fault, level -2.                                                                                                 | When FEAT_D128 is implemented                                 |
| `'110000'` | TLB conflict abort.                                                                                                           |                                                               |
| `'110001'` | Unsupported atomic hardware update fault.                                                                                     | When FEAT_HAF is implemented                                  |
| `'111101'` | Section Domain fault, from an AArch32 stage 1 EL1&0 translation regime using Short-descriptor translation table format.       | When FEAT_AA32EL1 is implemented                              |
| `'111110'` | Page Domain fault, from an AArch32 stage 1 EL1&0 translation regime using Short-descriptor translation table format.          | When FEAT_AA32EL1 is implemented                              |

> #### Note
>
> The encodings for FST do not include Synchronous External abort on translation table walk or hardware update of translation table, because these MMU faults are reported as a Data Abort exception instead of being recorded in PAR_EL1. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-2-MMU-faults-generated-by-address-translation-instructions?lang=en#mdsec_exceptions_to_reporting_the_fault_in_par_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-2-MMU-faults-generated-by-address-translation-instructions?lang=en#mdsec_exceptions_to_reporting_the_fault_in_par_el1">Exceptions to reporting the fault in PAR_EL1</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_par_el1_fieldset_5_f">F, bit \[0\]</span>  
Indicates whether the instruction performed a successful address translation.

| **F** | **Meaning**                  |
|-------|------------------------------|
| `'1'` | Address translation aborted. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing PAR_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, PAR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0111'` | `'0100'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().PAR_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            X{64}(t) = DirectReadPAR_EL1()[63:0];
        end;
    elsif PSTATE.EL == EL2 then
        X{64}(t) = DirectReadPAR_EL1()[63:0];
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadPAR_EL1()[63:0];
    end;

###### `MSR PAR_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0111'` | `'0100'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGWTR_EL2().PAR_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            DirectWritePAR_EL1{64}(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        DirectWritePAR_EL1{64}(X{64}(t));
    elsif PSTATE.EL == EL3 then
        DirectWritePAR_EL1{64}(X{64}(t));
    end;

###### `When FEAT_D128 is implemented MRRS <Xt>, <Xt+1>, PAR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0111'` | `'0100'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().D128En == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().PAR_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x14);
        elsif EL2Enabled() && (!IsHCRXEL2Enabled() || HCRX_EL2().D128En == '0') then
            AArch64_SystemAccessTrap(EL2, 0x14);
        elsif HaveEL(EL3) && SCR_EL3().D128En == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x14);
            end;
        else
            X{128}(t, t2) = DirectReadPAR_EL1()[127:0];
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().D128En == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x14);
            end;
        else
            X{128}(t, t2) = DirectReadPAR_EL1()[127:0];
        end;
    elsif PSTATE.EL == EL3 then
        X{128}(t, t2) = DirectReadPAR_EL1()[127:0];
    end;

###### `When FEAT_D128 is implemented MSRR PAR_EL1, <Xt>, <Xt+1>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0111'` | `'0100'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().D128En == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGWTR_EL2().PAR_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x14);
        elsif EL2Enabled() && (!IsHCRXEL2Enabled() || HCRX_EL2().D128En == '0') then
            AArch64_SystemAccessTrap(EL2, 0x14);
        elsif HaveEL(EL3) && SCR_EL3().D128En == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x14);
            end;
        else
            DirectWritePAR_EL1{128}(X{128}(t, t2));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().D128En == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x14);
            end;
        else
            DirectWritePAR_EL1{128}(X{128}(t, t2));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWritePAR_EL1{128}(X{128}(t, t2));
    end;
