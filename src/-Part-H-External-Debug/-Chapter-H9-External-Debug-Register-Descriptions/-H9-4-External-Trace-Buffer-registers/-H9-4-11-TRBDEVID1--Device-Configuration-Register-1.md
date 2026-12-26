##### ​H9.4.11
TRBDEVID1, Device Configuration Register 1

##### H9.4.11 TRBDEVID1, Device Configuration Register 1

The TRBDEVID1 characteristics are:

Purpose  
Provides discovery information for the component.

For additional information, see the CoreSight Architecture Specification.

<!-- -->

Configuration  
TRBDEVID1 is in the Core power domain.

This register is present only when FEAT_TRBE_EXT is implemented. Otherwise, direct accesses to TRBDEVID1 are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRBDEVID1 is a 32-bit register.

###### Field descriptions

<span id="fieldset_ext_trbdevid1_mpamv2">MPAMv2 variant used when FEAT_MPAMv2 is implemented:</span>  
<div id="ext_trbdevid1_mpamv2_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a57f?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a57f" />

</div>

<span id="fieldset_ext_trbdevid1_mpamv2_pmg_max">PMG_MAX, bits \[31:16\] (MPAMv2 variant)</span>  
<span id="field_ext_trbdevid1_mpamv2_pmg_max_pmg_max">When FEAT_TRBE_MPAM is implemented:</span>  
Largest permitted PMG value. The <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-20-TRBMPAM-EL1--Trace-Buffer-MPAM-Configuration-Register?lang=en#reg_ext_trbmpam_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-20-TRBMPAM-EL1--Trace-Buffer-MPAM-Configuration-Register?lang=en#reg_ext_trbmpam_el1">TRBMPAM_EL1</a>.PMG field must implement at least enough bits to represent TRBDEVID1.PMG_MAX.

This field has the same value as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-16-MPAMIDR-EL1--MPAM-ID-Register--EL1-?lang=en#reg_aarch64_mpamidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-16-MPAMIDR-EL1--MPAM-ID-Register--EL1-?lang=en#reg_aarch64_mpamidr_el1">MPAMIDR_EL1</a>.PMG_MAX.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<span id="field_ext_trbdevid1_mpamv2_pmg_max_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_ext_trbdevid1_mpamv2_partid_max">PARTID_MAX, bits \[15:0\]</span>  
<span id="field_ext_trbdevid1_mpamv2_partid_max_partid_max">When FEAT_TRBE_MPAM is implemented:</span>  
Largest permitted PARTID value. The <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-20-TRBMPAM-EL1--Trace-Buffer-MPAM-Configuration-Register?lang=en#reg_ext_trbmpam_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-20-TRBMPAM-EL1--Trace-Buffer-MPAM-Configuration-Register?lang=en#reg_ext_trbmpam_el1">TRBMPAM_EL1</a>.PARTID field must implement at least enough bits to represent TRBDEVID1.PARTID_MAX.

This field has the same value as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-16-MPAMIDR-EL1--MPAM-ID-Register--EL1-?lang=en#reg_aarch64_mpamidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-16-MPAMIDR-EL1--MPAM-ID-Register--EL1-?lang=en#reg_aarch64_mpamidr_el1">MPAMIDR_EL1</a>.PARTID_MAX.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<span id="field_ext_trbdevid1_mpamv2_partid_max_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_trbdevid1_mpamv0or1px">Otherwise, MPAMv0or1px variant:</span>  
<div id="ext_trbdevid1_mpamv0or1px_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89c3d?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89c3d" />

</div>

<span id="field_ext_trbdevid1_mpamv0or1px_reserved">Bits \[31:24\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_ext_trbdevid1_mpamv0or1px_pmg_max">PMG_MAX, bits \[23:16\] (MPAMv0or1px variant)</span>  
<span id="field_ext_trbdevid1_mpamv0or1px_pmg_max_pmg_max">When FEAT_TRBE_MPAM is implemented:</span>  
Largest permitted PMG value. The <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-20-TRBMPAM-EL1--Trace-Buffer-MPAM-Configuration-Register?lang=en#reg_ext_trbmpam_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-20-TRBMPAM-EL1--Trace-Buffer-MPAM-Configuration-Register?lang=en#reg_ext_trbmpam_el1">TRBMPAM_EL1</a>.PMG field must implement at least enough bits to represent TRBDEVID1.PMG_MAX.

This field has the same value as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-16-MPAMIDR-EL1--MPAM-ID-Register--EL1-?lang=en#reg_aarch64_mpamidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-16-MPAMIDR-EL1--MPAM-ID-Register--EL1-?lang=en#reg_aarch64_mpamidr_el1">MPAMIDR_EL1</a>.PMG_MAX.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<span id="field_ext_trbdevid1_mpamv0or1px_pmg_max_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_ext_trbdevid1_mpamv0or1px_partid_max">PARTID_MAX, bits \[15:0\]</span>  
<span id="field_ext_trbdevid1_mpamv0or1px_partid_max_partid_max">When FEAT_TRBE_MPAM is implemented:</span>  
Largest permitted PARTID value. The <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-20-TRBMPAM-EL1--Trace-Buffer-MPAM-Configuration-Register?lang=en#reg_ext_trbmpam_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-20-TRBMPAM-EL1--Trace-Buffer-MPAM-Configuration-Register?lang=en#reg_ext_trbmpam_el1">TRBMPAM_EL1</a>.PARTID field must implement at least enough bits to represent TRBDEVID1.PARTID_MAX.

This field has the same value as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-16-MPAMIDR-EL1--MPAM-ID-Register--EL1-?lang=en#reg_aarch64_mpamidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-16-MPAMIDR-EL1--MPAM-ID-Register--EL1-?lang=en#reg_aarch64_mpamidr_el1">MPAMIDR_EL1</a>.PARTID_MAX.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<span id="field_ext_trbdevid1_mpamv0or1px_partid_max_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing TRBDEVID1

TRBDEVID1 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| TRBE          | `0xFC4`    | TRBDEVID1    |

Accessible as follows:

- When DoubleLockStatus() or !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
