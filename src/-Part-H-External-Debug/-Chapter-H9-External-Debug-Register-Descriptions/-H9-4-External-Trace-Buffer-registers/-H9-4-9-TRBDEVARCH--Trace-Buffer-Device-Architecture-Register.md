##### ​H9.4.9
TRBDEVARCH, Trace Buffer Device Architecture Register

##### H9.4.9 TRBDEVARCH, Trace Buffer Device Architecture Register

The TRBDEVARCH characteristics are:

Purpose  
Provides discovery information for the component.

<!-- -->

Configuration  
TRBDEVARCH is in the Core power domain.

This register is present only when FEAT_TRBE_EXT is implemented. Otherwise, direct accesses to TRBDEVARCH are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRBDEVARCH is a 32-bit register.

###### Field descriptions

<div id="ext_trbdevarch_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ac77?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ac77" />

</div>

<span id="field_ext_trbdevarch_fieldset_0_architect">ARCHITECT, bits \[31:21\]</span>  
Defines the architect of the component. For Trace Buffer, this is Arm Limited.

Bits \[31:28\] are the JEP106 continuation code, `'0100'`.

Bits \[27:21\] are the JEP106 identification code, `'0111011'`.

Reads as `'01000111011'`.

Access to this field is RO.

<!-- -->

<span id="field_ext_trbdevarch_fieldset_0_present">PRESENT, bit \[20\]</span>  
DEVARCH presence. Indicates that the TRBDEVARCH register provides architecture information.

Reads as `'1'`.

Access to this field is RO.

<!-- -->

<span id="field_ext_trbdevarch_fieldset_0_revision">REVISION, bits \[19:16\]</span>  
Revision. Defines the architecture revision of the component.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

<table>
<thead>
<tr class="header">
<th><strong>REVISION</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0000'</code></p></td>
<td><p>First revision.</p></td>
</tr>
<tr class="even">
<td><p><code>'0001'</code></p></td>
<td><p>As <code>'0000'</code>, and adds:</p>
<ul>
<li>If EL2 and FEAT_FGT are implemented, a fine-grained trap on the <code>TSB CSYNC</code> instruction.</li>
<li>If EL2 is implemented, an EL2 control to override <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-3-TRBLIMITR-EL1--Trace-Buffer-Limit-Address-Register?lang=en#reg_aarch64_trblimitr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-3-TRBLIMITR-EL1--Trace-Buffer-Limit-Address-Register?lang=en#reg_aarch64_trblimitr_el1">TRBLIMITR_EL1</a>.nVM.</li>
<li>The TRBE Profiling exception extension, FEAT_TRBE_EXC.</li>
</ul></td>
</tr>
</tbody>
</table>

All other values are reserved.

FEAT_TRBE implements the functionality identified by the value `'0000'`.

FEAT_TRBEv1p1 implements the functionality identified by the value `'0001'`.

From Armv9.6, the value `'0000'` is not permitted.

Access to this field is RO.

<!-- -->

<span id="field_ext_trbdevarch_fieldset_0_archver">ARCHVER, bits \[15:12\]</span>  
Architecture Version. Defines the architecture version of the component.

| **ARCHVER** | **Meaning**                       |
|-------------|-----------------------------------|
| `'0000'`    | Trace Buffer Extension version 1. |

All other values are reserved.

TRBDEVARCH.ARCHVER and TRBDEVARCH.ARCHPART are also defined as a single field, TRBDEVARCH.ARCHID, so that TRBDEVARCH.ARCHVER is TRBDEVARCH.ARCHID\[15:12\].

Access to this field is RO.

<!-- -->

<span id="field_ext_trbdevarch_fieldset_0_archpart">ARCHPART, bits \[11:0\]</span>  
Architecture Part. Defines the architecture of the component.

| **ARCHPART** | **Meaning**                     |
|--------------|---------------------------------|
| `0xA18`      | Armv9-A Trace Buffer Extension. |

TRBDEVARCH.ARCHVER and TRBDEVARCH.ARCHPART are also defined as a single field, TRBDEVARCH.ARCHID, so that TRBDEVARCH.ARCHPART is TRBDEVARCH.ARCHID\[11:0\].

Access to this field is RO.

###### Accessing TRBDEVARCH

TRBDEVARCH can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| TRBE          | `0xFBC`    | TRBDEVARCH   |

Accessible as follows:

- When DoubleLockStatus() or !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
