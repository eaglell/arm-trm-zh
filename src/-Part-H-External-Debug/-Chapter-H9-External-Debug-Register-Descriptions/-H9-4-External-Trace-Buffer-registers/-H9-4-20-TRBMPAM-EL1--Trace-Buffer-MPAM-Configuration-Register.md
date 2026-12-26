##### ​H9.4.20
TRBMPAM_EL1, Trace Buffer MPAM Configuration Register

##### H9.4.20 TRBMPAM_EL1, Trace Buffer MPAM Configuration Register

The TRBMPAM_EL1 characteristics are:

Purpose  
Defines the PARTID, PMG, and MPAM_SP values used by the trace buffer unit in external mode.

<!-- -->

Configuration  
External register TRBMPAM_EL1 bits \[63:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-5-TRBMPAM-EL1--Trace-Buffer-MPAM-Configuration-Register?lang=en#reg_aarch64_trbmpam_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-5-TRBMPAM-EL1--Trace-Buffer-MPAM-Configuration-Register?lang=en#reg_aarch64_trbmpam_el1">TRBMPAM_EL1[63:0]</a>.

TRBMPAM_EL1 is in the Core power domain.

This register is present only when FEAT_TRBE_EXT is implemented and FEAT_TRBE_MPAM is implemented. Otherwise, direct accesses to TRBMPAM_EL1 are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRBMPAM_EL1 is a 64-bit register.

###### Field descriptions

<span id="fieldset_ext_trbmpam_el1_mpamv2">MPAMv2 variant used when FEAT_MPAMv2 is implemented:</span>  
<div id="ext_trbmpam_el1_mpamv2_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a115?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a115" />

</div>

<span id="field_ext_trbmpam_el1_mpamv2_reserved">Bits \[63:48\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_ext_trbmpam_el1_mpamv2_pmg">PMG, bits \[47:32\] (MPAMv2 variant)</span>  
Performance Monitoring Group. Selects the PMG.

Only sufficient low-order bits are required to represent the <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-11-TRBDEVID1--Device-Configuration-Register-1?lang=en#reg_ext_trbdevid1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-11-TRBDEVID1--Device-Configuration-Register-1?lang=en#reg_ext_trbdevid1">TRBDEVID1</a>.PMG_MAX. Higher-order bits are <span class="small">RES0</span>.

This field is ignored by the PE when `SelfHostedTraceEnabled()` == TRUE.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_ext_TRBMPAM_EL1_MPAMv2_Reserved">Bits \[31:27\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_ext_trbmpam_el1_mpamv2_en">EN, bit \[26\] (MPAMv2 variant)</span>  
Enable. Enables use of non-Default MPAM values.

| **EN** | **Meaning**                                                  |
|--------|--------------------------------------------------------------|
| `'0'`  | Use Default physical PARTID and Default physical PMG values. |
| `'1'`  | Use TRBMPAM_EL1.{PARTID, PMG}.                               |

This field is ignored by the PE when `SelfHostedTraceEnabled()` == TRUE.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

Bits \[25:16\]  
Reserved, <span class="small">RES0</span>.

<span id="field_ext_trbmpam_el1_mpamv2_partid">PARTID, bits \[15:0\] (MPAMv2 variant)</span>  
Partition Identifier. Selects the PARTID.

Only sufficient low-order bits are required to represent the <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-11-TRBDEVID1--Device-Configuration-Register-1?lang=en#reg_ext_trbdevid1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-11-TRBDEVID1--Device-Configuration-Register-1?lang=en#reg_ext_trbdevid1">TRBDEVID1</a>.PARTID_MAX. Higher-order bits are <span class="small">RES0</span>.

This field is ignored by the PE when `SelfHostedTraceEnabled()` == TRUE.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="fieldset_ext_trbmpam_el1_mpam">Otherwise, MPAM variant:</span>  
<div id="ext_trbmpam_el1_mpam_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a32d?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a32d" />

</div>

<span id="field_ext_trbmpam_el1_mpam_reserved">Bits \[63:27\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_ext_trbmpam_el1_mpam_en">EN, bit \[26\] (MPAM variant)</span>  
Enable. Enables use of non-Default MPAM values.

| **EN** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|--------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`  | Use Default physical PARTID and Default physical PMG values, and the PARTID space corresponding to the trace physical address space defined by <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-19-TRBMAR-EL1--Trace-Buffer-Memory-Attribute-Register?lang=en#reg_ext_trbmar_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-19-TRBMAR-EL1--Trace-Buffer-Memory-Attribute-Register?lang=en#reg_ext_trbmar_el1">TRBMAR_EL1</a>.PAS. |
| `'1'`  | Use TRBMPAM_EL1.{PARTID, PMG, MPAM_SP}.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |

This field is ignored by the PE when `SelfHostedTraceEnabled()` == TRUE.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

<span id="field_ext_trbmpam_el1_mpam_mpam_sp">MPAM_SP, bits \[25:24\] (MPAM variant)</span>  
Partition Identifier space. Selects the PARTID space.

| **MPAM_SP** | **Meaning**                               | **Applies when**                |
|-------------|-------------------------------------------|---------------------------------|
| `'00'`      | PARTID is in the Secure PARTID space.     | When FEAT_Secure is implemented |
| `'01'`      | PARTID is in the Non-secure PARTID space. |                                 |
| `'10'`      | PARTID is in the Root PARTID space.       | When FEAT_RME is implemented    |
| `'11'`      | PARTID is in the Realm PARTID space.      | When FEAT_RME is implemented    |

If the Trace Buffer Unit is using external mode and either TRBMPAM_EL1.MPAM_SP is set to reserved value, or the <span class="small">IMPLEMENTATION DEFINED</span> authentication interface prohibits invasive debug of the Security state corresponding to the Partition Identifier space selected by TRBMPAM_EL1.MPAM_SP, then when the Trace Buffer Unit receives trace data from the trace unit, it does not write the trace data to memory and generates a trace buffer management event.

The interface prohibits invasive debug of the Security state if any of the following apply:

- `ExternalInvasiveDebugEnabled()` == FALSE.
- Secure state is implemented, `ExternalSecureInvasiveDebugEnabled()` == FALSE and TRBMPAM_EL1.MPAM_SP is `'00'`.
- FEAT_RME is implemented, `ExternalRootInvasiveDebugEnabled()` == FALSE, and TRBMPAM_EL1.MPAM_SP is `'10'`.
- FEAT_RME is implemented, `ExternalRealmInvasiveDebugEnabled()` == FALSE, and TRBMPAM_EL1.MPAM_SP is `'11'`.

This field is ignored by the PE when `SelfHostedTraceEnabled()` == TRUE.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_ext_trbmpam_el1_mpam_pmg">PMG, bits \[23:16\] (MPAM variant)</span>  
Performance Monitoring Group. Selects the PMG.

Only sufficient low-order bits are required to represent the <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-11-TRBDEVID1--Device-Configuration-Register-1?lang=en#reg_ext_trbdevid1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-11-TRBDEVID1--Device-Configuration-Register-1?lang=en#reg_ext_trbdevid1">TRBDEVID1</a>.PMG_MAX. Higher-order bits are <span class="small">RES0</span>.

This field is ignored by the PE when `SelfHostedTraceEnabled()` == TRUE.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_ext_trbmpam_el1_mpam_partid">PARTID, bits \[15:0\] (MPAM variant)</span>  
Partition Identifier. Selects the PARTID.

Only sufficient low-order bits are required to represent the <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-11-TRBDEVID1--Device-Configuration-Register-1?lang=en#reg_ext_trbdevid1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-11-TRBDEVID1--Device-Configuration-Register-1?lang=en#reg_ext_trbdevid1">TRBDEVID1</a>.PARTID_MAX. Higher-order bits are <span class="small">RES0</span>.

This field is ignored by the PE when `SelfHostedTraceEnabled()` == TRUE.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing TRBMPAM_EL1

The PE might ignore a write to TRBMPAM_EL1 if any of the following apply:

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-17-TRBLIMITR-EL1--Trace-Buffer-Limit-Address-Register?lang=en#reg_ext_trblimitr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-17-TRBLIMITR-EL1--Trace-Buffer-Limit-Address-Register?lang=en#reg_ext_trblimitr_el1">TRBLIMITR_EL1</a>.E is 1 and the Trace Buffer Unit is using Self-hosted mode.
- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-17-TRBLIMITR-EL1--Trace-Buffer-Limit-Address-Register?lang=en#reg_ext_trblimitr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-17-TRBLIMITR-EL1--Trace-Buffer-Limit-Address-Register?lang=en#reg_ext_trblimitr_el1">TRBLIMITR_EL1</a>.XE is 1 and the Trace Buffer Unit is using External mode.

TRBMPAM_EL1 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| TRBE          | `0x040`    | TRBMPAM_EL1  |

Accessible as follows:

- When DoubleLockStatus(), or !IsCorePowered(), or OSLockStatus(), or !AllowExternalTraceBufferAccess(addrdesc), accesses to this register generate an error response.
- Otherwise, accesses to this register are RW.
