##### ​G8.2.121
PAR, Physical Address Register

##### G8.2.121 PAR, Physical Address Register

The PAR characteristics are:

Purpose  
Returns the output address (OA) from an Address translation instruction that executed successfully, or fault information if the instruction did not execute successfully.

<!-- -->

Configuration  
This register is banked between PAR and PAR_S and PAR_NS.

AArch32 System register PAR bits \[63:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-147-PAR-EL1--Physical-Address-Register?lang=en#reg_aarch64_par_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-147-PAR-EL1--Physical-Address-Register?lang=en#reg_aarch64_par_el1">PAR_EL1[63:0]</a>.

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to PAR are <span class="small">UNDEFINED</span>.

PAR is a 64-bit register that can also be accessed as a 32-bit value. If it is accessed as a 32-bit register, accesses read and write bits\[31:0\] and do not modify bits\[63:32\].

The Configurations section specifies the cases where each PAR format is used.

PAR is accessed as a 32-bit value:

- When the PE is not in Hyp mode and is using the Short-descriptor translation table format.
- When the PE is in Hyp mode and executes an <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-9-ATS12NSOPR--Address-Translate-Stages-1-and-2-Non-secure-Only-PL1-Read?lang=en#reg_aarch32_ats12nsopr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-9-ATS12NSOPR--Address-Translate-Stages-1-and-2-Non-secure-Only-PL1-Read?lang=en#reg_aarch32_ats12nsopr">ATS12NSOPR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-10-ATS12NSOPW--Address-Translate-Stages-1-and-2-Non-secure-Only-PL1-Write?lang=en#reg_aarch32_ats12nsopw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-10-ATS12NSOPW--Address-Translate-Stages-1-and-2-Non-secure-Only-PL1-Write?lang=en#reg_aarch32_ats12nsopw">ATS12NSOPW</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-11-ATS12NSOUR--Address-Translate-Stages-1-and-2-Non-secure-Only-Unprivileged-Read?lang=en#reg_aarch32_ats12nsour" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-11-ATS12NSOUR--Address-Translate-Stages-1-and-2-Non-secure-Only-Unprivileged-Read?lang=en#reg_aarch32_ats12nsour">ATS12NSOUR</a>, or <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-12-ATS12NSOUW--Address-Translate-Stages-1-and-2-Non-secure-Only-Unprivileged-Write?lang=en#reg_aarch32_ats12nsouw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-12-ATS12NSOUW--Address-Translate-Stages-1-and-2-Non-secure-Only-Unprivileged-Write?lang=en#reg_aarch32_ats12nsouw">ATS12NSOUW</a> instruction and the value of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.VM is 0 and the value of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-165-TTBCR--Translation-Table-Base-Control-Register?lang=en#reg_aarch32_ttbcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-165-TTBCR--Translation-Table-Base-Control-Register?lang=en#reg_aarch32_ttbcr">TTBCR</a>.EAE is 0.

In these cases, PAR\[63:32\] is <span class="small">RES0</span>.

Otherwise, the PAR is accessed as a 64-bit value, if any of the following is true:

- When using the Long-descriptor translation table format.
- If the stage 1 address translation is disabled and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-165-TTBCR--Translation-Table-Base-Control-Register?lang=en#reg_aarch32_ttbcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-165-TTBCR--Translation-Table-Base-Control-Register?lang=en#reg_aarch32_ttbcr">TTBCR</a>.EAE is set to 1.
- In an implementation that includes EL2, for the result of an ATS1Cxx instruction performed from Hyp mode.

For PL1&0 stage 1 translations, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-165-TTBCR--Translation-Table-Base-Control-Register?lang=en#reg_aarch32_ttbcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-165-TTBCR--Translation-Table-Base-Control-Register?lang=en#reg_aarch32_ttbcr">TTBCR</a>.EAE selects the translation table format.

<!-- -->

Attributes  
PAR is a 64-bit register.

This register has the following instances:

- PAR, when EL3 is not implemented or FEAT_AA64 is implemented.
- PAR_S, when FEAT_AA32EL3 is implemented.
- PAR_NS, when FEAT_AA32EL3 is implemented.

###### Field descriptions

<span id="fieldset_aarch32_par_f0_32">F0_32 variant used when GetPAR_LPAE() == `'0'` and GetPAR_F() == `'0'`:</span>  
<div id="aarch32_par_f0_32_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b0f0?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b0f0" />

</div>

This section describes the register value returned by the successful execution of an Address translation instruction. Software might subsequently write a different value to the register, and that write does not affect the operation of the PE.

On a successful conversion, the PAR can return a value that indicates the resulting attributes, rather than the values that appear in the Translation table descriptors. More precisely:

- Memory attribute fields are permitted to report the resulting attributes, as determined by any permitted implementation choices and any applicable configuration bits, instead of reporting the values that appear in the Translation table descriptors. This applies to the NOS, SH, Inner, and Outer fields.
- See the NS bit description for constraints on the value it returns.

<span id="field_aarch32_par_f0_32_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_par_f0_32_pa">PA, bits \[31:12\] (F0_32 variant)</span>  
Output address. The output address (OA) corresponding to the supplied input address. This field returns address bits\[31:12\].

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_par_f0_32_lpae">LPAE, bit \[11\]</span>  
When updating the PAR with the result of the translation operation, this bit is set as follows:

| **LPAE** | **Meaning**                                                                                 |
|----------|---------------------------------------------------------------------------------------------|
| `'0'`    | Short-descriptor translation table format used. This means the PAR returned a 32-bit value. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_par_f0_32_nos">NOS, bit \[10\]</span>  
Not Outer Shareable. When the returned value of PAR.SH is 1, indicates the Shareability attribute for the physical memory region:

| **NOS** | **Meaning**                       |
|---------|-----------------------------------|
| `'0'`   | Memory region is Outer Shareable. |
| `'1'`   | Memory region is Inner Shareable. |

When the returned value of PAR.SH is 0 the value returned to this field is <span class="small">UNKNOWN</span>.

The value returned in this field can be the resulting attribute, as determined by any permitted implementation choices and any applicable configuration bits, instead of the value that appears in the Translation table descriptor.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_par_f0_32_ns">NS, bit \[9\]</span>  
Non-secure. The NS attribute for a translation table entry from a Secure translation regime.

For a result from a Secure translation regime, this bit reflects the Security state of the physical address space of the translation. This means it reflects the effect of the NSTable bits of earlier levels of the translation table walk if those NSTable bits have an effect on the translation.

For a result from a Non-secure translation regime, this bit is <span class="small">UNKNOWN</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_par_f0_32_implementation_defined"><span class="small">IMPLEMENTATION DEFINED</span>, bit \[8\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_par_f0_32_sh">SH, bit \[7\] (F0_32 variant)</span>  
Shareability. Indicates whether the physical memory region is Non-shareable:

| **SH** | **Meaning**                                                                                          |
|--------|------------------------------------------------------------------------------------------------------|
| `'0'`  | Memory is Non-shareable.                                                                             |
| `'1'`  | Memory is shareable, and PAR.NOS indicates whether the region is Outer Shareable or Inner Shareable. |

The value returned in this field can be the resulting attribute, as determined by any permitted implementation choices and any applicable configuration bits, instead of the value that appears in the Translation table descriptor.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_par_f0_32_inner2_0">Inner\[2:0\], bits \[6:4\]</span>  
Inner Cacheability attribute for the region. Permitted values are:

| **Inner\[2:0\]** | **Meaning**                    |
|------------------|--------------------------------|
| `'000'`          | Non-cacheable.                 |
| `'001'`          | Device-nGnRnE.                 |
| `'011'`          | Device-nGnRE.                  |
| `'101'`          | Write-Back, Write-Allocate.    |
| `'110'`          | Write-Through.                 |
| `'111'`          | Write-Back, no Write-Allocate. |

The values `'010'` and `'100'` are reserved.

The value returned in this field can be the resulting attribute, as determined by any permitted implementation choices and any applicable configuration bits, instead of the value that appears in the Translation table descriptor.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_par_f0_32_outer1_0">Outer\[1:0\], bits \[3:2\]</span>  
Outer Cacheability attribute for the region. Permitted values are:

| **Outer\[1:0\]** | **Meaning**                       |
|------------------|-----------------------------------|
| `'00'`           | Non-cacheable.                    |
| `'01'`           | Write-Back, Write-Allocate.       |
| `'10'`           | Write-Through, no Write-Allocate. |
| `'11'`           | Write-Back, no Write-Allocate.    |

The value returned in this field can be the resulting attribute, as determined by any permitted implementation choices and any applicable configuration bits, instead of the value that appears in the Translation table descriptor.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_par_f0_32_ss">SS, bit \[1\]</span>  
Supersection. Used to indicate if the result is a Supersection:

<table>
<thead>
<tr class="header">
<th><strong>SS</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>Result is not a Supersection. PAR[31:12] contains OA[31:12].</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>Result is a Supersection, and:</p>
<ul>
<li>PAR[31:24] contains OA[31:24].</li>
<li>PAR[23:16] contains OA[39:32].</li>
<li>PAR[15:12] contains <code>'0000'</code>.</li>
</ul>
<p>If an implementation supports less than 40 bits of physical address, the bits in the PAR field that correspond to physical address bits that are not implemented are <span class="small">UNKNOWN</span>.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_par_f0_32_f">F, bit \[0\]</span>  
Indicates whether the instruction performed a successful address translation.

| **F** | **Meaning**                                 |
|-------|---------------------------------------------|
| `'0'` | Address translation completed successfully. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="fieldset_aarch32_par_fieldset_1">When GetPAR_LPAE() == `'0'` and GetPAR_F() == `'1'`:</span>  
<div id="aarch32_par_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8afd6?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8afd6" />

</div>

This section describes the register value returned by a fault on the execution of an Address translation instruction. Software might subsequently write a different value to the register, and that write does not affect the operation of the PE.

<span id="field_aarch32_par_fieldset_1_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_par_fieldset_1_implementation_defined"><span class="small">IMPLEMENTATION DEFINED</span>, bits \[31:16\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch32_PAR_fieldset_1_Reserved">Bits \[15:12\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_par_fieldset_1_lpae">LPAE, bit \[11\]</span>  
When updating the PAR with the result of the translation operation, this bit is set as follows:

| **LPAE** | **Meaning**                                                                                 |
|----------|---------------------------------------------------------------------------------------------|
| `'0'`    | Short-descriptor translation table format used. This means the PAR returned a 32-bit value. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bits \[10:7\]  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_par_fieldset_1_fs5">FS\[5\], bit \[6\]</span>  
Fault status bits, External abort type. Provides an <span class="small">IMPLEMENTATION DEFINED</span> classification of an External abort. Values are as in the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-47-DFSR--Data-Fault-Status-Register?lang=en#reg_aarch32_dfsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-47-DFSR--Data-Fault-Status-Register?lang=en#reg_aarch32_dfsr">DFSR</a>.ExT field when using the Short-descriptor translation table format.

In an implementation that does not provide any classification of External aborts, this bit is <span class="small">RES0</span>.

For aborts other than External aborts this bit always returns 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_par_fieldset_1_fs4_0">FS\[4:0\], bits \[5:1\]</span>  
Fault status bits. Values are as in the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-47-DFSR--Data-Fault-Status-Register?lang=en#reg_aarch32_dfsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-47-DFSR--Data-Fault-Status-Register?lang=en#reg_aarch32_dfsr">DFSR</a>.FS field when using the Short-descriptor translation table format.

| **FS\[4:0\]** | **Meaning**                                                                      | **Applies when**                 |
|---------------|----------------------------------------------------------------------------------|----------------------------------|
| `'00001'`     | Alignment fault.                                                                 |                                  |
| `'00011'`     | Access flag fault, level 1.                                                      |                                  |
| `'00100'`     | Fault on instruction cache maintenance.                                          |                                  |
| `'00101'`     | Translation fault, level 1.                                                      |                                  |
| `'00110'`     | Access flag fault, level 2.                                                      |                                  |
| `'00111'`     | Translation fault, level 2.                                                      |                                  |
| `'01001'`     | Domain fault, level 1.                                                           |                                  |
| `'01011'`     | Domain fault, level 2.                                                           |                                  |
| `'01100'`     | Synchronous External abort, on translation table walk, level 1.                  |                                  |
| `'01101'`     | Permission fault, level 1.                                                       |                                  |
| `'01110'`     | Synchronous External abort, on translation table walk, level 2.                  |                                  |
| `'01111'`     | Permission fault, level 2.                                                       |                                  |
| `'10000'`     | TLB conflict abort.                                                              |                                  |
| `'11001'`     | Synchronous parity or ECC error on memory access, not on translation table walk. | When FEAT_RAS is not implemented |
| `'11100'`     | Synchronous parity or ECC error on translation table walk, level 1.              | When FEAT_RAS is not implemented |
| `'11110'`     | Synchronous parity or ECC error on translation table walk, level 2.              | When FEAT_RAS is not implemented |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_par_fieldset_1_f">F, bit \[0\]</span>  
Indicates whether the instruction performed a successful address translation.

| **F** | **Meaning**                  |
|-------|------------------------------|
| `'1'` | Address translation aborted. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="fieldset_aarch32_par_f0_64">F0_64 variant used when GetPAR_LPAE() == `'1'` and GetPAR_F() == `'0'`:</span>  
<div id="aarch32_par_f0_64_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa7e?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa7e" />

</div>

This section describes the register value returned by the successful execution of an Address translation instruction. Software might subsequently write a different value to the register, and that write does not affect the operation of the PE.

On a successful conversion, the PAR can return a value that indicates the resulting attributes, rather than the values that appear in the Translation table descriptors. More precisely:

- Memory attribute fields are permitted to report the resulting attributes, as determined by any permitted implementation choices and any applicable configuration bits, instead of reporting the values that appear in the Translation table descriptors. This applies to the ATTR and SH fields.
- See the NS bit description for constraints on the value it returns.

<span id="field_aarch32_par_f0_64_attr">ATTR, bits \[63:56\]</span>  
Memory attributes for the returned output address. This field uses the same encoding as the Attr\<n\> fields in <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-111-MAIR0--Memory-Attribute-Indirection-Register-0?lang=en#reg_aarch32_mair0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-111-MAIR0--Memory-Attribute-Indirection-Register-0?lang=en#reg_aarch32_mair0">MAIR0</a> and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-112-MAIR1--Memory-Attribute-Indirection-Register-1?lang=en#reg_aarch32_mair1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-112-MAIR1--Memory-Attribute-Indirection-Register-1?lang=en#reg_aarch32_mair1">MAIR1</a>.

The value returned in this field can be the resulting attribute, as determined by any permitted implementation choices and any applicable configuration bits, instead of the value that appears in the Translation table descriptor.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_par_f0_64_reserved">Bits \[55:40\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_par_f0_64_pa">PA, bits \[39:12\] (F0_64 variant)</span>  
Output address. The output address (OA) corresponding to the supplied input address. This field returns address bits\[39:12\].

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_par_f0_64_lpae">LPAE, bit \[11\]</span>  
When updating the PAR with the result of the translation operation, this bit is set as follows:

| **LPAE** | **Meaning**                                                                                |
|----------|--------------------------------------------------------------------------------------------|
| `'1'`    | Long-descriptor translation table format used. This means the PAR returned a 64-bit value. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_par_f0_64_implementation_defined"><span class="small">IMPLEMENTATION DEFINED</span>, bit \[10\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_par_f0_64_ns">NS, bit \[9\]</span>  
Non-secure. The NS attribute for a translation table entry from a Secure translation regime.

For a result from a Secure translation regime, this bit reflects the Security state of the physical address space of the translation. This means it reflects the effect of the NSTable bits of earlier levels of the translation table walk if those NSTable bits have an effect on the translation.

For a result from a Non-secure translation regime, this bit is <span class="small">UNKNOWN</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_par_f0_64_sh">SH, bits \[8:7\] (F0_64 variant)</span>  
Shareability attribute, for the returned output address. Permitted values are:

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

<span id="field_AArch32_PAR_F0_64_Reserved">Bits \[6:1\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_par_f0_64_f">F, bit \[0\]</span>  
Indicates whether the instruction performed a successful address translation.

| **F** | **Meaning**                                 |
|-------|---------------------------------------------|
| `'0'` | Address translation completed successfully. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="fieldset_aarch32_par_fieldset_3">When GetPAR_LPAE() == `'1'` and GetPAR_F() == `'1'`:</span>  
<div id="aarch32_par_fieldset_3_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b2b3?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b2b3" />

</div>

This section describes the register value returned by a fault on the execution of an Address translation instruction. Software might subsequently write a different value to the register, and that write does not affect the operation of the PE.

<span id="field_aarch32_par_fieldset_3_implementation_defined"><span class="small">IMPLEMENTATION DEFINED</span>, bits \[63:56\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch32_PAR_fieldset_3_IMPLEMENTATION_DEFINED"><span class="small">IMPLEMENTATION DEFINED</span>, bits \[55:52\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span class="small">IMPLEMENTATION DEFINED</span>, bits \[51:48\]  
<span class="small">IMPLEMENTATION DEFINED</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_par_fieldset_3_reserved">Bits \[47:12\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_par_fieldset_3_lpae">LPAE, bit \[11\]</span>  
When updating the PAR with the result of the translation operation, this bit is set as follows:

| **LPAE** | **Meaning**                                                                                |
|----------|--------------------------------------------------------------------------------------------|
| `'1'`    | Long-descriptor translation table format used. This means the PAR returned a 64-bit value. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch32_PAR_fieldset_3_Reserved">Bit \[10\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_par_fieldset_3_fstage">FSTAGE, bit \[9\]</span>  
Indicates the translation stage at which the translation aborted:

| **FSTAGE** | **Meaning**                                                        |
|------------|--------------------------------------------------------------------|
| `'0'`      | Translation aborted because of a fault in the stage 1 translation. |
| `'1'`      | Translation aborted because of a fault in the stage 2 translation. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_par_fieldset_3_s2wlk">S2WLK, bit \[8\]</span>  
If this bit is set to 1, it indicates the translation aborted because of a stage 2 fault during a stage 1 translation table walk.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bit \[7\]  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_par_fieldset_3_fst">FST, bits \[6:1\]</span>  
Fault status field. Values are as in the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-47-DFSR--Data-Fault-Status-Register?lang=en#reg_aarch32_dfsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-47-DFSR--Data-Fault-Status-Register?lang=en#reg_aarch32_dfsr">DFSR</a>.STATUS and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-103-IFSR--Instruction-Fault-Status-Register?lang=en#reg_aarch32_ifsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-103-IFSR--Instruction-Fault-Status-Register?lang=en#reg_aarch32_ifsr">IFSR</a>.STATUS fields when using the Long-descriptor translation table format.

| **FST**    | **Meaning**                                                                          | **Applies when**                 |
|------------|--------------------------------------------------------------------------------------|----------------------------------|
| `'000000'` | Address size fault in translation table base register.                               |                                  |
| `'000001'` | Address size fault, level 1.                                                         |                                  |
| `'000010'` | Address size fault, level 2.                                                         |                                  |
| `'000011'` | Address size fault, level 3.                                                         |                                  |
| `'000101'` | Translation fault, level 1.                                                          |                                  |
| `'000110'` | Translation fault, level 2.                                                          |                                  |
| `'000111'` | Translation fault, level 3.                                                          |                                  |
| `'001001'` | Access flag fault, level 1.                                                          |                                  |
| `'001010'` | Access flag fault, level 2.                                                          |                                  |
| `'001011'` | Access flag fault, level 3.                                                          |                                  |
| `'001101'` | Permission fault, level 1.                                                           |                                  |
| `'001110'` | Permission fault, level 2.                                                           |                                  |
| `'001111'` | Permission fault, level 3.                                                           |                                  |
| `'010101'` | Synchronous External abort on translation table walk, level 1.                       |                                  |
| `'010110'` | Synchronous External abort on translation table walk, level 2.                       |                                  |
| `'010111'` | Synchronous External abort on translation table walk, level 3.                       |                                  |
| `'011101'` | Synchronous parity or ECC error on memory access on translation table walk, level 1. | When FEAT_RAS is not implemented |
| `'011110'` | Synchronous parity or ECC error on memory access on translation table walk, level 2. | When FEAT_RAS is not implemented |
| `'011111'` | Synchronous parity or ECC error on memory access on translation table walk, level 3. | When FEAT_RAS is not implemented |
| `'110000'` | TLB conflict abort.                                                                  |                                  |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_par_fieldset_3_f">F, bit \[0\]</span>  
Indicates whether the instruction performed a successful address translation.

| **F** | **Meaning**                  |
|-------|------------------------------|
| `'1'` | Address translation aborted. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing PAR

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0111'` | `'0100'` | `'000'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T7 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T7 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
            R(t) = DirectReadPAR_NS()[31:0];
        else
            R(t) = DirectReadPAR()[31:0];
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && ELUsingAArch32(EL3) then
            R(t) = DirectReadPAR_NS()[31:0];
        else
            R(t) = DirectReadPAR()[31:0];
        end;
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' then
            R(t) = DirectReadPAR_S()[31:0];
        else
            R(t) = DirectReadPAR_NS()[31:0];
        end;
    end;

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0111'` | `'0100'` | `'000'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T7 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T7 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
            DirectWritePAR_NS{32}(R(t));
        else
            DirectWritePAR{32}(R(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && ELUsingAArch32(EL3) then
            DirectWritePAR_NS{32}(R(t));
        else
            DirectWritePAR{32}(R(t));
        end;
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' then
            DirectWritePAR_S{32}(R(t));
        else
            DirectWritePAR_NS{32}(R(t));
        end;
    end;

###### `MRRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <Rt2>, <CRm>`

| **coproc** | **CRm**  | **opc1** |
|------------|----------|----------|
| `'1111'`   | `'0111'` | `'0000'` |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T7 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x04);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T7 == '1' then
            AArch32_TakeHypTrapException(0x04);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
            R(t, t2) = DirectReadPAR_NS();
        else
            R(t, t2) = DirectReadPAR();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && ELUsingAArch32(EL3) then
            R(t, t2) = DirectReadPAR_NS();
        else
            R(t, t2) = DirectReadPAR();
        end;
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' then
            R(t, t2) = DirectReadPAR_S();
        else
            R(t, t2) = DirectReadPAR_NS();
        end;
    end;

###### `MCRR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <Rt2>, <CRm>`

| **coproc** | **CRm**  | **opc1** |
|------------|----------|----------|
| `'1111'`   | `'0111'` | `'0000'` |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T7 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x04);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T7 == '1' then
            AArch32_TakeHypTrapException(0x04);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
            DirectWritePAR_NS{64}(R(t, t2));
        else
            DirectWritePAR{64}(R(t, t2));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && ELUsingAArch32(EL3) then
            DirectWritePAR_NS{64}(R(t, t2));
        else
            DirectWritePAR{64}(R(t, t2));
        end;
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' then
            DirectWritePAR_S{64}(R(t, t2));
        else
            DirectWritePAR_NS{64}(R(t, t2));
        end;
    end;
