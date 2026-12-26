##### ​D24.2.55
GPCCR_EL3, Granule Protection Check Control Register
(EL3)

##### D24.2.55 GPCCR_EL3, Granule Protection Check Control Register (EL3)

The GPCCR_EL3 characteristics are:

Purpose  
The control register for Granule Protection Checks.

<!-- -->

Configuration  
This register is present only when FEAT_RME is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to GPCCR_EL3 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
GPCCR_EL3 is a 64-bit register.

###### Field descriptions

<div id="aarch64_gpccr_el3_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa2c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa2c" />

</div>

<span id="field_aarch64_gpccr_el3_fieldset_0_reserved">Bits \[63:30\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_gpccr_el3_fieldset_0_gpcbw">GPCBW, bit \[29\]</span>  
<span id="field_aarch64_gpccr_el3_fieldset_0_gpcbw_gpcbw">When FEAT_RME_GPC3 is implemented:</span>  
GPC Bypass Window Enable.

This field governs the behavior of the GPC bypass windows.

| **GPCBW** | **Meaning**                      |
|-----------|----------------------------------|
| `'0'`     | GPC bypass windows are disabled. |
| `'1'`     | GPC bypass windows are enabled.  |

This bit is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_gpccr_el3_fieldset_0_gpcbw_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_gpccr_el3_fieldset_0_na7">NA7, bit \[28\]</span>  
<span id="field_aarch64_gpccr_el3_fieldset_0_na7_na7">When FEAT_RME_GDI is implemented:</span>  
No access 7.

This field governs the behavior of the GPI encoding for NA7.

| **NA7** | **Meaning**                                               |
|---------|-----------------------------------------------------------|
| `'0'`   | GPI encoding value of `'0111'` is reserved.               |
| `'1'`   | GPI encoding value of `'0111'` is No access from this PE. |

This bit is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_gpccr_el3_fieldset_0_na7_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_gpccr_el3_fieldset_0_na6">NA6, bit \[27\]</span>  
<span id="field_aarch64_gpccr_el3_fieldset_0_na6_na6">When FEAT_RME_GDI is implemented:</span>  
No access 6.

This field governs the behavior of the GPI encoding for NA6.

| **NA6** | **Meaning**                                               |
|---------|-----------------------------------------------------------|
| `'0'`   | GPI encoding value of `'0110'` is reserved.               |
| `'1'`   | GPI encoding value of `'0110'` is No access from this PE. |

This bit is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_gpccr_el3_fieldset_0_na6_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_gpccr_el3_fieldset_0_nsp">NSP, bit \[26\]</span>  
<span id="field_aarch64_gpccr_el3_fieldset_0_nsp_nsp">When FEAT_RME_GDI is implemented:</span>  
Non-secure Protected.

This field governs the behavior of the GPI encoding for NSP.

| **NSP** | **Meaning**                                               |
|---------|-----------------------------------------------------------|
| `'0'`   | GPI encoding value of `'0101'` is reserved.               |
| `'1'`   | GPI encoding value of `'0101'` is No access from this PE. |

This bit is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_gpccr_el3_fieldset_0_nsp_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_gpccr_el3_fieldset_0_sa">SA, bit \[25\]</span>  
<span id="field_aarch64_gpccr_el3_fieldset_0_sa_sa">When FEAT_RME_GDI is implemented:</span>  
System Agent.

This field governs the behavior of the GPI encoding for SA.

| **SA** | **Meaning**                                               |
|--------|-----------------------------------------------------------|
| `'0'`  | GPI encoding value of `'0100'` is reserved.               |
| `'1'`  | GPI encoding value of `'0100'` is No access from this PE. |

This bit is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_gpccr_el3_fieldset_0_sa_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_gpccr_el3_fieldset_0_appsaa">APPSAA, bit \[24\]</span>  
<span id="field_aarch64_gpccr_el3_fieldset_0_appsaa_appsaa">When FEAT_RME_GPC2 is implemented:</span>  
Above PPS All Access. This field governs the behavior of memory accesses to Secure, Realm and Root PA space, for physical addresses above the range configured by GPCCR_EL3.PPS.

| **APPSAA** | **Meaning**                                                                                                              |
|------------|--------------------------------------------------------------------------------------------------------------------------|
| `'0'`      | Accesses to addresses above the configured PPS must be to Non-secure PA space, otherwise they generate a GPF at level 0. |
| `'1'`      | Accesses to addresses above the configured PPS, to any PA space, do not generate a GPF because of this control.          |

This bit is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_gpccr_el3_fieldset_0_appsaa_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_gpccr_el3_fieldset_0_l0gptsz">L0GPTSZ, bits \[23:20\]</span>  
Level 0 GPT entry size.

This field advertises the number of least-significant address bits protected by each entry in the level 0 GPT.

| **L0GPTSZ** | **Meaning**                                        |
|-------------|----------------------------------------------------|
| `'0000'`    | 30-bits. Each entry covers 1GB of address space.   |
| `'0100'`    | 34-bits. Each entry covers 16GB of address space.  |
| `'0110'`    | 36-bits. Each entry covers 64GB of address space.  |
| `'1001'`    | 39-bits. Each entry covers 512GB of address space. |

All other values are reserved.

Access to this field is RO.

<!-- -->

<span id="fieldset_aarch64_gpccr_el3_fieldset_0_nso">NSO, bit \[19\]</span>  
<span id="field_aarch64_gpccr_el3_fieldset_0_nso_nso">When FEAT_RME_GPC2 is implemented:</span>  
Non-secure Only. This field governs the behavior of the GPI encoding for NSO.

| **NSO** | **Meaning**                                 |
|---------|---------------------------------------------|
| `'0'`   | GPI encoding value of `'1101'` is reserved. |
| `'1'`   | GPI encoding value of `'1101'` is NSO.      |

This bit is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_gpccr_el3_fieldset_0_nso_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_gpccr_el3_fieldset_0_tbgpcd">TBGPCD, bit \[18\]</span>  
<span id="field_aarch64_gpccr_el3_fieldset_0_tbgpcd_tbgpcd">When FEAT_TRBE_EXT is implemented:</span>  
Trace Buffer Granule Protection Check Disabled. Controls whether the Trace Buffer Unit accepts or rejects trace when Granule Protection Checks are disabled.

| **TBGPCD** | **Meaning**                                                  |
|------------|--------------------------------------------------------------|
| `'0'`      | The Trace Buffer Unit rejects trace when GPCCR_EL3.GPC is 0. |
| `'1'`      | The Trace Buffer Unit accepts trace when GPCCR_EL3.GPC is 0. |

When the Trace Buffer Unit rejects trace, the trace might remain buffered by the trace unit until the Trace Buffer Unit is able to accept trace. When the Trace Buffer Unit accepts trace, the Trace Buffer Unit writes the trace to memory.

> #### Note
>
> Setting GPCCR_EL3.{TBGPCD, GPC} to {1, 0} means that the Trace Buffer Unit might write to memory without any Granule Protection Checks. The addresses that the Trace Buffer Unit writes to can be programmed by an external agent. The physical address spaces the Trace Buffer Unit can address are restricted by an <span class="small">IMPLEMENTATION DEFINED</span> debug authentication interface.
>
> Setting GPCCR_EL3.{TBGPCD, GPC} to {1, 1} means that GPCCR_EL3.{TBGPCD, GPC} will become {1, 0} on a Warm reset.

This field is ignored by the PE and treated as one when any of the following are true:

- GPCCR_EL3.GPC == 1.
- `ExternalRootInvasiveDebugEnabled()` == TRUE.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

<span id="field_aarch64_gpccr_el3_fieldset_0_tbgpcd_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_gpccr_el3_fieldset_0_gpcp">GPCP, bit \[17\]</span>  
Granule Protection Check Priority.

This control governs behavior of granule protection checks on fetches of stage 2 Table descriptors.

<table>
<thead>
<tr class="header">
<th><strong>GPCP</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>GPC faults are all reported with a priority that is consistent with the GPC being performed on any access to physical address space.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>A GPC fault for the fetch of a Table descriptor for a stage 2 translation table walk might not be generated or reported.</p>
<p>All other GPC faults are reported with a priority consistent with the GPC being performed on all accesses to physical address spaces.</p></td>
</tr>
</tbody>
</table>

This bit is permitted to be cached in a TLB.

An implementation is permitted to treat this field as <span class="small">RES0</span>, with an Effective value of 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_gpccr_el3_fieldset_0_gpc">GPC, bit \[16\]</span>  
Granule Protection Check Enable.

| **GPC** | **Meaning**                                                                                                                                                                  |
|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | Granule protection checks are disabled. Accesses are not prevented by this mechanism.                                                                                        |
| `'1'`   | All accesses to physical address spaces are subject to granule protection checks, except for fetches of GPT information and accesses governed by the GPCCR_EL3.GPCP control. |

If any stage of translation is enabled, this bit is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

<!-- -->

<span id="field_aarch64_gpccr_el3_fieldset_0_pgs">PGS, bits \[15:14\]</span>  
Physical Granule size.

| **PGS** | **Meaning** |
|---------|-------------|
| `'00'`  | 4KB.        |
| `'01'`  | 64KB.       |
| `'10'`  | 16KB.       |

All other values are reserved.

The value of this field is permitted to be cached in a TLB.

Granule sizes not supported for stage 1 and not supported for stage 2, as defined in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1">ID_AA64MMFR0_EL1</a>, are reserved. For example, if <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1">ID_AA64MMFR0_EL1</a>.TGran16 == `'0000'` and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1">ID_AA64MMFR0_EL1</a>.TGran16_2 == `'0001'`, then the PGS encoding `'10'` is reserved.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_gpccr_el3_fieldset_0_sh">SH, bits \[13:12\]</span>  
GPT fetch Shareability attribute

| **SH** | **Meaning**      |
|--------|------------------|
| `'00'` | Non-shareable.   |
| `'10'` | Outer Shareable. |
| `'11'` | Inner Shareable. |

All other values are reserved.

Fetches of GPT information are made with the Shareability attribute that is configured in this field.

If both ORGN and IRGN are configured with Non-cacheable attributes, it is invalid to configure this field to any value other than `'10'`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_gpccr_el3_fieldset_0_orgn">ORGN, bits \[11:10\]</span>  
GPT fetch Outer Cacheability attribute.

| **ORGN** | **Meaning**                                                                   |
|----------|-------------------------------------------------------------------------------|
| `'00'`   | Normal memory, Outer Non-cacheable.                                           |
| `'01'`   | Normal memory, Outer Write-Back Read-Allocate Write-Allocate Cacheable.       |
| `'10'`   | Normal memory, Outer Write-Through Read-Allocate No Write-Allocate Cacheable. |
| `'11'`   | Normal memory, Outer Write-Back Read-Allocate No Write-Allocate Cacheable.    |

Fetches of GPT information are made with the Outer Cacheability attributes configured in this field.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_gpccr_el3_fieldset_0_irgn">IRGN, bits \[9:8\]</span>  
GPT fetch Inner Cacheability attribute.

| **IRGN** | **Meaning**                                                                   |
|----------|-------------------------------------------------------------------------------|
| `'00'`   | Normal memory, Inner Non-cacheable.                                           |
| `'01'`   | Normal memory, Inner Write-Back Read-Allocate Write-Allocate Cacheable.       |
| `'10'`   | Normal memory, Inner Write-Through Read-Allocate No Write-Allocate Cacheable. |
| `'11'`   | Normal memory, Inner Write-Back Read-Allocate No Write-Allocate Cacheable.    |

Fetches of GPT information are made with the Inner Cacheability attributes configured in this field.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="fieldset_aarch64_gpccr_el3_fieldset_0_spad">SPAD, bit \[7\]</span>  
<span id="field_aarch64_gpccr_el3_fieldset_0_spad_spad">When FEAT_RME_GPC2 is implemented:</span>  
Secure PA space Disable. This field controls access to the Secure PA space.

| **SPAD** | **Meaning**                                                                                                                   |
|----------|-------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | This control has no effect on accesses.                                                                                       |
| `'1'`    | When granule protection checks are enabled, access to the Secure Physical Address space generates a Granule Protection fault. |

This bit is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_gpccr_el3_fieldset_0_spad_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_gpccr_el3_fieldset_0_nspad">NSPAD, bit \[6\]</span>  
<span id="field_aarch64_gpccr_el3_fieldset_0_nspad_nspad">When FEAT_RME_GPC2 is implemented:</span>  
Non-secure PA space Disable. This field controls access to the Non-secure PA space.

| **NSPAD** | **Meaning**                                                                                                                       |
|-----------|-----------------------------------------------------------------------------------------------------------------------------------|
| `'0'`     | This control has no effect on accesses.                                                                                           |
| `'1'`     | When granule protection checks are enabled, access to the Non-secure Physical Address space generates a Granule Protection fault. |

This bit is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_gpccr_el3_fieldset_0_nspad_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_gpccr_el3_fieldset_0_rlpad">RLPAD, bit \[5\]</span>  
<span id="field_aarch64_gpccr_el3_fieldset_0_rlpad_rlpad">When FEAT_RME_GPC2 is implemented:</span>  
Realm PA space Disable. This field controls access to the Realm PA space.

| **RLPAD** | **Meaning**                                                                                                                  |
|-----------|------------------------------------------------------------------------------------------------------------------------------|
| `'0'`     | This control has no effect on accesses.                                                                                      |
| `'1'`     | When granule protection checks are enabled, access to the Realm Physical Address space generates a Granule Protection fault. |

This bit is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_gpccr_el3_fieldset_0_rlpad_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_AArch64_GPCCR_EL3_fieldset_0_Reserved">Bit \[4\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_gpccr_el3_fieldset_0_pps3">PPS3, bit \[3\]</span>  
<span id="field_aarch64_gpccr_el3_fieldset_0_pps3_pps3">When FEAT_RME_GPC3 is implemented:</span>  
This field extends GPCCR_EL3.PPS\[2:0\], creating a GPCCR_EL3.PPS\[3:0\] field.

For a description of the values derived by evaluating PPS, see GPCCR_EL3.PPS\[2:0\].

The value of this field is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_gpccr_el3_fieldset_0_pps3_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_gpccr_el3_fieldset_0_pps">PPS, bits \[2:0\]</span>  
<span id="field_aarch64_gpccr_el3_fieldset_0_pps_pps">When FEAT_RME_GPC3 is implemented:</span>  
Protected Physical Address Size.

The size of the memory region protected by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-56-GPTBR-EL3--Granule-Protection-Table-Base-Register?lang=en#reg_aarch64_gptbr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-56-GPTBR-EL3--Granule-Protection-Table-Base-Register?lang=en#reg_aarch64_gptbr_el3">GPTBR_EL3</a>, in terms of the number of least-significant address bits.

This field is evaluated with PPS3, as {PPS3, PPS} to give PPS\[3:0\], interpreted as:

| PPS\[3:0\] | Meaning                                 |
|------------|-----------------------------------------|
| `'0000'`   | 32 bits, 4GB protected address space.   |
| `'0001'`   | 36 bits, 64GB protected address space.  |
| `'0010'`   | 40 bits, 1TB protected address space.   |
| `'0011'`   | 42 bits, 4TB protected address space.   |
| `'0100'`   | 44 bits, 16TB protected address space.  |
| `'1000'`   | 46 bits, 64TB protected address space.  |
| `'1001'`   | 47 bits, 128TB protected address space. |
| `'0101'`   | 48 bits, 256TB protected address space. |
| `'0110'`   | 52 bits, 4PB protected address space.   |
| `'0111'`   | 56 bits, 64PB protected address space.  |

All other values are reserved.

Configuration of this field to a value exceeding the implemented physical address size is invalid.

The value of this field is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch64_GPCCR_EL3_fieldset_0_PPS_PPS">Otherwise:</span>  
Protected Physical Address Size.

The size of the memory region protected by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-56-GPTBR-EL3--Granule-Protection-Table-Base-Register?lang=en#reg_aarch64_gptbr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-56-GPTBR-EL3--Granule-Protection-Table-Base-Register?lang=en#reg_aarch64_gptbr_el3">GPTBR_EL3</a>, in terms of the number of least-significant address bits.

| **PPS** | **Meaning**                             |
|---------|-----------------------------------------|
| `'000'` | 32 bits, 4GB protected address space.   |
| `'001'` | 36 bits, 64GB protected address space.  |
| `'010'` | 40 bits, 1TB protected address space.   |
| `'011'` | 42 bits, 4TB protected address space.   |
| `'100'` | 44 bits, 16TB protected address space.  |
| `'101'` | 48 bits, 256TB protected address space. |
| `'110'` | 52 bits, 4PB protected address space.   |

All other values are reserved.

Configuration of this field to a value exceeding the implemented physical address size is invalid.

The value of this field is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing GPCCR_EL3

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, GPCCR_EL3`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'0010'` | `'0001'` | `'110'` |

    if !(IsFeatureImplemented(FEAT_RME) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadGPCCR_EL3();
    end;

###### `MSR GPCCR_EL3, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'0010'` | `'0001'` | `'110'` |

    if !(IsFeatureImplemented(FEAT_RME) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        if IsFeatureImplemented(FEAT_FGWTE3) && FGWTE3_EL3().GPCCR_EL3 == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        else
            DirectWriteGPCCR_EL3(X{64}(t));
        end;
    end;
