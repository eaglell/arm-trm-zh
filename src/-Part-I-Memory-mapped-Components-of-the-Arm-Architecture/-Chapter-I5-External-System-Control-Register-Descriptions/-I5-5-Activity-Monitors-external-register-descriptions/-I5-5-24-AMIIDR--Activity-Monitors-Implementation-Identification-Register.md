##### ​I5.5.24
AMIIDR, Activity Monitors Implementation Identification
Register

##### I5.5.24 AMIIDR, Activity Monitors Implementation Identification Register

The AMIIDR characteristics are:

Purpose  
Defines the implementer and revisions of the AMU.

<!-- -->

Configuration  
It is <span class="small">IMPLEMENTATION DEFINED</span> whether AMIIDR is implemented in the Core power domain or in the Debug power domain.

This register is present only when FEAT_AMUv1 is implemented and FEAT_AMU_EXT is implemented. Otherwise, direct accesses to AMIIDR are <span class="small">RES0</span>.

<!-- -->

Attributes  
AMIIDR is a:

- 64-bit register when FEAT_AMU_EXT64 is implemented.
- 32-bit register otherwise.

###### Field descriptions

<span id="fieldset_amu_amiidr_fieldset_0">When FEAT_AMU_EXT64 is implemented:</span>  
<div id="amu_amiidr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89931?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89931" />

</div>

<span id="field_amu_amiidr_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_amu_amiidr_fieldset_0_productid">ProductID, bits \[31:20\]</span>  
Part number of the AMU, bits \[11:0\]. The part number is selected by the designer of the component.

Matches the part number represented in the Peripheral ID registers AMPIDRn, if those registers are present.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<span id="field_amu_amiidr_fieldset_0_variant">Variant, bits \[19:16\]</span>  
Component major revision.

Defines either a variant of the component defined by AMIIDR.ProductID, or the major revision of the component. When defining a major revision, AMIIDR.Variant and AMIIDR.Revision together form the revision number of the component, with this field being the most significant part. When a component is changed, AMIIDR.Variant or AMIIDR.Revision is increased to ensure that software can differentiate between different revisions of the component. If this field is increased, AMIIDR.Revision should be set to `'0000'`.

Arm recommends this field matches the <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-27-AMPIDR2--Activity-Monitors-Peripheral-Identification-Register-2?lang=en#reg_amu_ampidr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-27-AMPIDR2--Activity-Monitors-Peripheral-Identification-Register-2?lang=en#reg_amu_ampidr2">AMPIDR2</a>.REVISION field, if present.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<span id="field_amu_amiidr_fieldset_0_revision">Revision, bits \[15:12\]</span>  
Component minor revision.

AMIIDR.Variant and AMIIDR.Revision together form the revision number of the component, with this field being the least significant part. When a component is changed, AMIIDR.Variant or AMIIDR.Revision is increased to ensure that software can differentiate between different revisions of the component. If AMIIDR.Variant field is increased, this field should be set to `'0000'`, otherwise the value in this field should be increased.

Arm recommends this field matches the <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-28-AMPIDR3--Activity-Monitors-Peripheral-Identification-Register-3?lang=en#reg_amu_ampidr3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-28-AMPIDR3--Activity-Monitors-Peripheral-Identification-Register-3?lang=en#reg_amu_ampidr3">AMPIDR3</a>.REVAND field, if present.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<span id="field_amu_amiidr_fieldset_0_implementer">Implementer, bits \[11:0\]</span>  
Contains the JEP106 manufacturer’s identification code of the designer of the AMU.

The code identifies the designer of the component, which might not be the same as the implementer of the device containing the component.

Zero is not a valid JEP106 identification code, meaning a value of zero for AMIIDR indicates this register is not implemented.

For an implementation designed by Arm, this field reads as `0x43B`.

Bits \[11:8\] contain the JEP106 bank identifier of the designer minus 1.

Bit 7 is <span class="small">RES0</span>.

Bits \[6:0\] contain bits \[6:0\] of the JEP106 manufacturer’s identification code of the designer.

If <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-29-AMPIDR4--Activity-Monitors-Peripheral-Identification-Register-4?lang=en#reg_amu_ampidr4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-29-AMPIDR4--Activity-Monitors-Peripheral-Identification-Register-4?lang=en#reg_amu_ampidr4">AMPIDR4</a> is implemented, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-29-AMPIDR4--Activity-Monitors-Peripheral-Identification-Register-4?lang=en#reg_amu_ampidr4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-29-AMPIDR4--Activity-Monitors-Peripheral-Identification-Register-4?lang=en#reg_amu_ampidr4">AMPIDR4</a>.DES_2 matches bits \[11:8\] of this field.

If <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-27-AMPIDR2--Activity-Monitors-Peripheral-Identification-Register-2?lang=en#reg_amu_ampidr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-27-AMPIDR2--Activity-Monitors-Peripheral-Identification-Register-2?lang=en#reg_amu_ampidr2">AMPIDR2</a> is implemented, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-27-AMPIDR2--Activity-Monitors-Peripheral-Identification-Register-2?lang=en#reg_amu_ampidr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-27-AMPIDR2--Activity-Monitors-Peripheral-Identification-Register-2?lang=en#reg_amu_ampidr2">AMPIDR2</a>.DES_1 matches bits \[6:4\] of this field.

If <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-26-AMPIDR1--Activity-Monitors-Peripheral-Identification-Register-1?lang=en#reg_amu_ampidr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-26-AMPIDR1--Activity-Monitors-Peripheral-Identification-Register-1?lang=en#reg_amu_ampidr1">AMPIDR1</a> is implemented, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-26-AMPIDR1--Activity-Monitors-Peripheral-Identification-Register-1?lang=en#reg_amu_ampidr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-26-AMPIDR1--Activity-Monitors-Peripheral-Identification-Register-1?lang=en#reg_amu_ampidr1">AMPIDR1</a>.DES_0 matches bits \[3:0\] of this field.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="fieldset_amu_amiidr_fieldset_1">Otherwise:</span>  
<div id="amu_amiidr_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ade4?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ade4" />

</div>

<span id="field_amu_amiidr_fieldset_1_productid">ProductID, bits \[31:20\]</span>  
Part number of the AMU, bits \[11:0\]. The part number is selected by the designer of the component.

Matches the part number represented in the Peripheral ID registers AMPIDRn, if those registers are present.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<span id="field_amu_amiidr_fieldset_1_variant">Variant, bits \[19:16\]</span>  
Component major revision.

Defines either a variant of the component defined by AMIIDR.ProductID, or the major revision of the component. When defining a major revision, AMIIDR.Variant and AMIIDR.Revision together form the revision number of the component, with this field being the most significant part. When a component is changed, AMIIDR.Variant or AMIIDR.Revision is increased to ensure that software can differentiate between different revisions of the component. If this field is increased, AMIIDR.Revision should be set to `'0000'`.

Arm recommends this field matches the <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-27-AMPIDR2--Activity-Monitors-Peripheral-Identification-Register-2?lang=en#reg_amu_ampidr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-27-AMPIDR2--Activity-Monitors-Peripheral-Identification-Register-2?lang=en#reg_amu_ampidr2">AMPIDR2</a>.REVISION field, if present.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<span id="field_amu_amiidr_fieldset_1_revision">Revision, bits \[15:12\]</span>  
Component minor revision.

AMIIDR.Variant and AMIIDR.Revision together form the revision number of the component, with this field being the least significant part. When a component is changed, AMIIDR.Variant or AMIIDR.Revision is increased to ensure that software can differentiate between different revisions of the component. If AMIIDR.Variant field is increased, this field should be set to `'0000'`, otherwise the value in this field should be increased.

Arm recommends this field matches the <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-28-AMPIDR3--Activity-Monitors-Peripheral-Identification-Register-3?lang=en#reg_amu_ampidr3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-28-AMPIDR3--Activity-Monitors-Peripheral-Identification-Register-3?lang=en#reg_amu_ampidr3">AMPIDR3</a>.REVAND field, if present.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<span id="field_amu_amiidr_fieldset_1_implementer">Implementer, bits \[11:0\]</span>  
Contains the JEP106 manufacturer’s identification code of the designer of the AMU.

The code identifies the designer of the component, which might not be the same as the implementer of the device containing the component.

Zero is not a valid JEP106 identification code, meaning a value of zero for AMIIDR indicates this register is not implemented.

For an implementation designed by Arm, this field reads as `0x43B`.

Bits \[11:8\] contain the JEP106 bank identifier of the designer minus 1.

Bit 7 is <span class="small">RES0</span>.

Bits \[6:0\] contain bits \[6:0\] of the JEP106 manufacturer’s identification code of the designer.

If <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-29-AMPIDR4--Activity-Monitors-Peripheral-Identification-Register-4?lang=en#reg_amu_ampidr4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-29-AMPIDR4--Activity-Monitors-Peripheral-Identification-Register-4?lang=en#reg_amu_ampidr4">AMPIDR4</a> is implemented, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-29-AMPIDR4--Activity-Monitors-Peripheral-Identification-Register-4?lang=en#reg_amu_ampidr4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-29-AMPIDR4--Activity-Monitors-Peripheral-Identification-Register-4?lang=en#reg_amu_ampidr4">AMPIDR4</a>.DES_2 matches bits \[11:8\] of this field.

If <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-27-AMPIDR2--Activity-Monitors-Peripheral-Identification-Register-2?lang=en#reg_amu_ampidr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-27-AMPIDR2--Activity-Monitors-Peripheral-Identification-Register-2?lang=en#reg_amu_ampidr2">AMPIDR2</a> is implemented, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-27-AMPIDR2--Activity-Monitors-Peripheral-Identification-Register-2?lang=en#reg_amu_ampidr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-27-AMPIDR2--Activity-Monitors-Peripheral-Identification-Register-2?lang=en#reg_amu_ampidr2">AMPIDR2</a>.DES_1 matches bits \[6:4\] of this field.

If <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-26-AMPIDR1--Activity-Monitors-Peripheral-Identification-Register-1?lang=en#reg_amu_ampidr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-26-AMPIDR1--Activity-Monitors-Peripheral-Identification-Register-1?lang=en#reg_amu_ampidr1">AMPIDR1</a> is implemented, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-26-AMPIDR1--Activity-Monitors-Peripheral-Identification-Register-1?lang=en#reg_amu_ampidr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-26-AMPIDR1--Activity-Monitors-Peripheral-Identification-Register-1?lang=en#reg_amu_ampidr1">AMPIDR1</a>.DES_0 matches bits \[3:0\] of this field.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

###### Accessing AMIIDR

Accesses to this register use the following encodings:

**When FEAT_AMU_EXT64 is implemented**

Accessible at offset `0xE08` from the AMU block

- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Secure, and AMROOTCR().RA IN {`'001'`, `'000'`}, accesses to this register are RAZ/WI.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Realm, and AMROOTCR().RA IN {`'010'`, `'000'`}, accesses to this register are RAZ/WI.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMROOTCR().RA != `'011'`, accesses to this register are RAZ/WI.
- When FEAT_RME is not implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMSCR().NSRA == `'0'`, accesses to this register are RAZ/WI.
- Otherwise, accesses to this register are RO.

**When FEAT_AMU_EXT32 is implemented**

Accessible at offset `0xE08` from the AMU block

- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Secure, and AMROOTCR().RA IN {`'001'`, `'000'`}, accesses to this register are RAZ/WI.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Realm, and AMROOTCR().RA IN {`'010'`, `'000'`}, accesses to this register are RAZ/WI.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMROOTCR().RA != `'011'`, accesses to this register are RAZ/WI.
- When FEAT_RME is not implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMSCR().NSRA == `'0'`, accesses to this register are RAZ/WI.
- Otherwise, accesses to this register are RO.
