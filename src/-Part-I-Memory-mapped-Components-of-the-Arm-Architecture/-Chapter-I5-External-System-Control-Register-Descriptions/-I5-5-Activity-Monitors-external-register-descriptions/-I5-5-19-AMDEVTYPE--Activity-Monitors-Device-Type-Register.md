##### ​I5.5.19
AMDEVTYPE, Activity Monitors Device Type Register

##### I5.5.19 AMDEVTYPE, Activity Monitors Device Type Register

The AMDEVTYPE characteristics are:

Purpose  
Indicates to a debugger that this component is part of a PE’s performance monitor interface.

<!-- -->

Configuration  
It is <span class="small">IMPLEMENTATION DEFINED</span> whether AMDEVTYPE is implemented in the Core power domain or in the Debug power domain.

This register is present only when FEAT_AMUv1 is implemented, FEAT_AMU_EXT is implemented, and FEAT_AMU_PIDR is implemented. Otherwise, direct accesses to AMDEVTYPE are <span class="small">RES0</span>.

<!-- -->

Attributes  
AMDEVTYPE is a 32-bit register.

###### Field descriptions

<div id="amu_amdevtype_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b044?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b044" />

</div>

<span id="field_amu_amdevtype_fieldset_0_reserved">Bits \[31:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_amu_amdevtype_fieldset_0_sub">SUB, bits \[7:4\]</span>  
Subtype.

| **SUB**  | **Meaning**            |
|----------|------------------------|
| `'0001'` | Component within a PE. |

Access to this field is RO.

<!-- -->

<span id="field_amu_amdevtype_fieldset_0_major">MAJOR, bits \[3:0\]</span>  
Major type.

| **MAJOR** | **Meaning**                    |
|-----------|--------------------------------|
| `'0110'`  | Performance monitor component. |

Access to this field is RO.

###### Accessing AMDEVTYPE

Accesses to this register use the following encodings:

**When FEAT_AMU_EXT64 is implemented**

Accessible at offset `0xFCC` from the AMU block

- When ImpDefBool(“AMU CoreSight management registers ignore access controls”), accesses to this register are RO.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Secure, and AMROOTCR().RA IN {`'001'`, `'000'`}, accesses to this register are RAZ/WI.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Realm, and AMROOTCR().RA IN {`'010'`, `'000'`}, accesses to this register are RAZ/WI.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMROOTCR().RA != `'011'`, accesses to this register are RAZ/WI.
- When FEAT_RME is not implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMSCR().NSRA == `'0'`, accesses to this register are RAZ/WI.
- Otherwise, accesses to this register are RO.

**When FEAT_AMU_EXT32 is implemented**

Accessible at offset `0xFCC` from the AMU block

- When ImpDefBool(“AMU CoreSight management registers ignore access controls”), accesses to this register are RO.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Secure, and AMROOTCR().RA IN {`'001'`, `'000'`}, accesses to this register are RAZ/WI.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Realm, and AMROOTCR().RA IN {`'010'`, `'000'`}, accesses to this register are RAZ/WI.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMROOTCR().RA != `'011'`, accesses to this register are RAZ/WI.
- When FEAT_RME is not implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMSCR().NSRA == `'0'`, accesses to this register are RAZ/WI.
- Otherwise, accesses to this register are RO.
