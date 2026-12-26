##### ​H9.2.10
EDAA32PFR, External Debug Auxiliary Processor Feature
Register

##### H9.2.10 EDAA32PFR, External Debug Auxiliary Processor Feature Register

The EDAA32PFR characteristics are:

Purpose  
Provides information about implemented PE features.

> #### Note
>
> The register mnemonic, EDAA32PFR, is derived from previous definitions of this register that defined this register only when AArch64 was not supported.

For general information about the interpretation of the ID registers, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi">‘Principles of the ID scheme for fields in ID registers’</a>.

<!-- -->

Configuration  
There are no configuration notes.

<!-- -->

Attributes  
EDAA32PFR is a 64-bit register.

###### Field descriptions

<div id="ext_edaa32pfr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89fc7?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89fc7" />

</div>

<span id="field_ext_edaa32pfr_fieldset_0_reserved">Bits \[63:20\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_edaa32pfr_fieldset_0_msa_frac">MSA_frac, bits \[19:16\]</span>  
<span id="field_ext_edaa32pfr_fieldset_0_msa_frac_msa_frac">When EDAA32PFR.PMSA == `'0000'` and EDAA32PFR.VMSA == `'1111'`:</span>  
Memory System Architecture fractional field. This holds the information on additional Memory System Architectures supported.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **MSA_frac** | **Meaning**                                                                                                                         |
|--------------|-------------------------------------------------------------------------------------------------------------------------------------|
| `'0001'`     | PMSAv8-64 supported in all translation regimes. VMSAv8-64 not supported.                                                            |
| `'0010'`     | PMSAv8-64 supported in all translation regimes. In addition to PMSAv8-64, stage 1 EL1&0 translation regime also supports VMSAv8-64. |

All other values are reserved.

Access to this field is RO.

<span id="field_ext_edaa32pfr_fieldset_0_msa_frac_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_edaa32pfr_fieldset_0_el3">EL3, bits \[15:12\]</span>  
<span id="field_ext_edaa32pfr_fieldset_0_el3_el3">When EDPFR.EL3 == `'0000'`:</span>  
AArch32 EL3 Exception level handling.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **EL3**  | **Meaning**                                                 |
|----------|-------------------------------------------------------------|
| `'0000'` | EL3 is not implemented or can be executed in AArch64 state. |
| `'0001'` | EL3 can be executed in AArch32 state only.                  |

All other values are reserved.

> #### Note
>
> <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-36-EDPFR--External-Debug-Processor-Feature-Register?lang=en#reg_ext_edpfr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-36-EDPFR--External-Debug-Processor-Feature-Register?lang=en#reg_ext_edpfr">EDPFR</a>.{EL1, EL0} indicate whether EL1 and EL0 can only be executed in AArch32 state.

Access to this field is RO.

<span id="field_ext_edaa32pfr_fieldset_0_el3_reserved">Otherwise:</span>  
Reserved, RAZ.

<!-- -->

<span id="fieldset_ext_edaa32pfr_fieldset_0_el2">EL2, bits \[11:8\]</span>  
<span id="field_ext_edaa32pfr_fieldset_0_el2_el2">When EDPFR.EL2 == `'0000'`:</span>  
AArch32 EL2 Exception level handling.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **EL2**  | **Meaning**                                                 |
|----------|-------------------------------------------------------------|
| `'0000'` | EL2 is not implemented or can be executed in AArch64 state. |
| `'0001'` | EL2 can be executed in AArch32 state only.                  |

All other values are reserved.

> #### Note
>
> <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-36-EDPFR--External-Debug-Processor-Feature-Register?lang=en#reg_ext_edpfr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-36-EDPFR--External-Debug-Processor-Feature-Register?lang=en#reg_ext_edpfr">EDPFR</a>.{EL1, EL0} indicate whether EL1 and EL0 can only be executed in AArch32 state.

Access to this field is RO.

<span id="field_ext_edaa32pfr_fieldset_0_el2_reserved">Otherwise:</span>  
Reserved, RAZ.

<!-- -->

<span id="field_ext_edaa32pfr_fieldset_0_pmsa">PMSA, bits \[7:4\]</span>  
Indicates support for a 32-bit PMSA.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **PMSA** | **Meaning**            |
|----------|------------------------|
| `'0000'` | PMSA-32 not supported. |
| `'0100'` | PMSAv8-32 supported.   |

In Armv8-A, the only permitted value is `'0000'`. All other values are reserved.

Access to this field is RO.

<!-- -->

<span id="fieldset_ext_edaa32pfr_fieldset_0_vmsa">VMSA, bits \[3:0\]</span>  
<span id="field_ext_edaa32pfr_fieldset_0_vmsa_vmsa">When EDAA32PFR.PMSA != `'0000'`:</span>  
Indicates support for a VMSA in addition to a 32-bit PMSA.

| **VMSA** | **Meaning**         |
|----------|---------------------|
| `'0000'` | VMSA not supported. |

All other values are reserved.

Access to this field is RO.

<span id="field_ext_EDAA32PFR_fieldset_0_VMSA_VMSA">When EDAA32PFR.PMSA == `'0000'`:</span>  
The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **VMSA** | **Meaning**                                                 |
|----------|-------------------------------------------------------------|
| `'0000'` | VMSAv8-64 supported.                                        |
| `'1111'` | Memory system architecture described by EDAA32PFR.MSA_frac. |

All other values are reserved.

In Armv8-A, the only permitted value is `'0000'`.

Access to this field is RO.

<span id="field_ext_edaa32pfr_fieldset_0_vmsa_reserved">Otherwise:</span>  
Reserved, RAZ.

###### Accessing EDAA32PFR

EDAA32PFR can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| Debug         | `0xD60`    | EDAA32PFR    |

Accessible as follows:

- When IsCorePowered() and !DoubleLockStatus(), accesses to this register are RO.
- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are <span class="small">IMPLEMENTATION DEFINED</span>.
