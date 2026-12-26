##### ​I5.5.33
AMROOTCR, Activity Monitors Root Control Register

##### I5.5.33 AMROOTCR, Activity Monitors Root Control Register

The AMROOTCR characteristics are:

Purpose  
Control register for Root, Realm, Secure, and Non-secure access to External AMU registers.

<!-- -->

Configuration  
It is <span class="small">IMPLEMENTATION DEFINED</span> whether AMROOTCR is implemented in the Core power domain or in the Debug power domain.

This register is present only when FEAT_AMU_EXTACR is implemented and FEAT_RME is implemented. Otherwise, direct accesses to AMROOTCR are <span class="small">RES0</span>.

<!-- -->

Attributes  
AMROOTCR is a 64-bit register.

###### Field descriptions

<div id="amu_amrootcr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a216?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a216" />

</div>

<span id="field_amu_amrootcr_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_amu_amrootcr_fieldset_0_impl">IMPL, bit \[31\]</span>  
| **IMPL** | **Meaning**                    |
|----------|--------------------------------|
| `'1'`    | Indicates AMROOTCR is present. |

Access to this field is RAO/WI.

<!-- -->

<span id="field_AMU_AMROOTCR_fieldset_0_Reserved">Bits \[30:7\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_amu_amrootcr_fieldset_0_ra">RA, bits \[6:4\]</span>  
Register Access to all External Activity Monitors registers.

| **RA**  | **Meaning**                                                                                                                                          |
|---------|------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'000'` | Root register access is enabled. Access from other address spaces is disabled, meaning accesses to all External AMU registers are RAZ/WI.            |
| `'001'` | Root and Realm register access is enabled. Access from other address spaces is disabled, meaning accesses to all External AMU registers are RAZ/WI.  |
| `'010'` | Root and Secure register access is enabled. Access from other address spaces is disabled, meaning accesses to all External AMU registers are RAZ/WI. |
| `'011'` | Root, Secure, Non-secure and Realm register access is enabled.                                                                                       |

Other values are reserved.

For the CoreSight management registers, `0xFA8` to `0xFFC`, it is <span class="small">IMPLEMENTATION DEFINED</span> whether these registers are RO or RAZ/WI when register access is disabled by this field.

<!-- -->

Bits \[3:0\]  
Reserved, <span class="small">RES0</span>.

###### Accessing AMROOTCR

Accesses to this register use the following encodings:

Accessible at offset `0xE48` from the AMU block

- When an access is Root, accesses to this register are RW.
- Otherwise, accesses to this register are RAZ/WI.
