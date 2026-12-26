##### ​I5.5.18
AMDEVARCH, Activity Monitors Device Architecture
Register

##### I5.5.18 AMDEVARCH, Activity Monitors Device Architecture Register

The AMDEVARCH characteristics are:

Purpose  
Identifies the programmers’ model architecture of the AMU component.

<!-- -->

Configuration  
It is <span class="small">IMPLEMENTATION DEFINED</span> whether AMDEVARCH is implemented in the Core power domain or in the Debug power domain.

This register is present only when FEAT_AMUv1 is implemented and FEAT_AMU_EXT is implemented. Otherwise, direct accesses to AMDEVARCH are <span class="small">RES0</span>.

<!-- -->

Attributes  
AMDEVARCH is a 32-bit register.

###### Field descriptions

<span id="fieldset_amu_amdevarch_fieldset_0">When FEAT_AMU_PIDR is implemented:</span>  
<div id="amu_amdevarch_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89db2?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89db2" />

</div>

<span id="field_amu_amdevarch_fieldset_0_architect">ARCHITECT, bits \[31:21\]</span>  
Defines the architect of the component. For Activity Monitors, this is Arm Limited.

Bits \[31:28\] are the JEP106 continuation code, `'0100'`.

Bits \[27:21\] are the JEP106 identification code, `'0111011'`.

Reads as `'01000111011'`.

Access to this field is RO.

<span id="field_amu_amdevarch_fieldset_0_present">PRESENT, bit \[20\]</span>  
DEVARCH presence. Indicates that the AMDEVARCH register provides architecture information.

Reads as `'1'`.

Access to this field is RO.

<span id="field_amu_amdevarch_fieldset_0_revision">REVISION, bits \[19:16\]</span>  
Defines the architecture revision. For architectures defined by Arm this is the minor revision.

| **REVISION** | **Meaning**                     |
|--------------|---------------------------------|
| `'0000'`     | Architecture revision is AMUv1. |

All other values are reserved.

Access to this field is RO.

<span id="field_amu_amdevarch_fieldset_0_archid">ARCHID, bits \[15:0\]</span>  
Defines this part to be an AMU component. For architectures defined by Arm this is further subdivided.

For AMU:

- Bits \[15:12\] are the architecture version, also identified as AMDEVARCH.ARCHVER.
- Bits \[11:0\] are the architecture part number, also identified as AMDEVARCH.ARCHPART.

AMDEVARCH.ARCHVER = `0x0`, which corresponds to AMU architecture version AMUv1.

If FEAT_AMU_EXT32 is implemented, AMDEVARCH is `0xA66`.

If FEAT_AMU_EXT64 is implemented, AMDEVARCH is `0xA67`.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **ARCHID** | **Meaning**                             |
|------------|-----------------------------------------|
| `0x0A66`   | AMUv1, with FEAT_AMU_EXT32 implemented. |
| `0x0A67`   | AMUv1, with FEAT_AMU_EXT64 implemented. |

Access to this field is RO.

<!-- -->

<span id="fieldset_amu_amdevarch_fieldset_1">Otherwise:</span>  
<div id="amu_amdevarch_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a071?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a071" />

</div>

<span id="field_amu_amdevarch_fieldset_1_reserved">Bits \[31:21\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_amu_amdevarch_fieldset_1_present">PRESENT, bit \[20\]</span>  
DEVARCH presence. Indicates that the AMDEVARCH register does not provide architecture information.

Reads as `'0'`.

Access to this field is RO.

<span id="field_AMU_AMDEVARCH_fieldset_1_Reserved">Bits \[19:0\]</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing AMDEVARCH

Accesses to this register use the following encodings:

**When FEAT_AMU_EXT64 is implemented**

Accessible at offset `0xFBC` from the AMU block

- When ImpDefBool(“AMU CoreSight management registers ignore access controls”), accesses to this register are RO.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Secure, and AMROOTCR().RA IN {`'001'`, `'000'`}, accesses to this register are RAZ/WI.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Realm, and AMROOTCR().RA IN {`'010'`, `'000'`}, accesses to this register are RAZ/WI.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMROOTCR().RA != `'011'`, accesses to this register are RAZ/WI.
- When FEAT_RME is not implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMSCR().NSRA == `'0'`, accesses to this register are RAZ/WI.
- Otherwise, accesses to this register are RO.

**When FEAT_AMU_EXT32 is implemented**

Accessible at offset `0xFBC` from the AMU block

- When ImpDefBool(“AMU CoreSight management registers ignore access controls”), accesses to this register are RO.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Secure, and AMROOTCR().RA IN {`'001'`, `'000'`}, accesses to this register are RAZ/WI.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Realm, and AMROOTCR().RA IN {`'010'`, `'000'`}, accesses to this register are RAZ/WI.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMROOTCR().RA != `'011'`, accesses to this register are RAZ/WI.
- When FEAT_RME is not implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMSCR().NSRA == `'0'`, accesses to this register are RAZ/WI.
- Otherwise, accesses to this register are RO.
