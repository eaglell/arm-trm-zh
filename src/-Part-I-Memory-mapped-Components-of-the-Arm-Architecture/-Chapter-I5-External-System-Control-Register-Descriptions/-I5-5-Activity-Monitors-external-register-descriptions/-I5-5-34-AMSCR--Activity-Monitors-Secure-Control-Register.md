##### ​I5.5.34 AMSCR,
Activity Monitors Secure Control Register

##### I5.5.34 AMSCR, Activity Monitors Secure Control Register

The AMSCR characteristics are:

Purpose  
Control register for Secure, and Non-secure access to External AMU registers.

<!-- -->

Configuration  
It is <span class="small">IMPLEMENTATION DEFINED</span> whether AMSCR is implemented in the Core power domain or in the Debug power domain.

This register is present only when FEAT_AMU_EXTACR is implemented and FEAT_RME is not implemented. Otherwise, direct accesses to AMSCR are <span class="small">RES0</span>.

<!-- -->

Attributes  
AMSCR is a 64-bit register.

###### Field descriptions

<div id="amu_amscr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b082?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b082" />

</div>

<span id="field_amu_amscr_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_amu_amscr_fieldset_0_impl">IMPL, bit \[31\]</span>  
| **IMPL** | **Meaning**                 |
|----------|-----------------------------|
| `'1'`    | Indicates AMSCR is present. |

Access to this field is RAO/WI.

<!-- -->

<span id="field_AMU_AMSCR_fieldset_0_Reserved">Bits \[30:2\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_amu_amscr_fieldset_0_nsra">NSRA, bit \[1\]</span>  
Register Access to all External Activity Monitors registers.

| **NSRA** | **Meaning**                            |
|----------|----------------------------------------|
| `'0'`    | Non-secure access is disabled, RAZ/WI. |
| `'1'`    | Non-Secure access is enabled.          |

<!-- -->

Bit \[0\]  
Reserved, <span class="small">RES0</span>.

###### Accessing AMSCR

Accesses to this register use the following encodings:

Accessible at offset `0xE40` from the AMU block

- When an access is Secure, accesses to this register are RW.
- Otherwise, accesses to this register are RAZ/WI.
