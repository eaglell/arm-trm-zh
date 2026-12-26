##### ​D24.7.12
PMSFCR_EL1, Sampling Filter Control Register

##### D24.7.12 PMSFCR_EL1, Sampling Filter Control Register

The PMSFCR_EL1 characteristics are:

Purpose  
Controls sample filtering. The filter is the logical AND of the filters controlled by FDS, FnE, FL, FT, and FE bits. For example, if PMSFCR_EL1.FE is 1 and PMSFCR_EL1.FT is 1, then only samples including the selected types and the selected events will be recorded.

<!-- -->

Configuration  
This register is present only when FEAT_SPE is implemented. Otherwise, direct accesses to PMSFCR_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
PMSFCR_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_pmsfcr_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a2e4?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a2e4" />

</div>

<span id="field_aarch64_pmsfcr_el1_fieldset_0_reserved">Bits \[63:53\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_pmsfcr_el1_fieldset_0_typem">TYPEm, bits \[52:48\]</span>  
<span id="fieldset_aarch64_pmsfcr_el1_fieldset_0_typem_fieldset_0">TYPEm encoding when FEAT_SPE_EFT is implemented</span>  
<div id="aarch64_pmsfcr_el1_fieldset_0_typem_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa9f?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa9f" />

</div>

<span id="field_aarch64_pmsfcr_el1_fieldset_0_typem_fieldset_0_simdm">SIMDm, bit \[4\]</span>  
SIMD filter mask.

| **SIMDm** | **Meaning**                                                                                                                                       |
|-----------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`     | PMSFCR_EL1.SIMD controls whether SIMD operations are recorded as part of a Boolean-OR filter with other masked operation type filter controls.    |
| `'1'`     | PMSFCR_EL1.SIMD controls whether SIMD operations are recorded as part of a Boolean-AND filter with other unmasked operation type filter controls. |

This field is ignored by the PE when PMSFCR_EL1.FT is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_pmsfcr_el1_fieldset_0_typem_fieldset_0_fpm">FPm, bit \[3\]</span>  
Floating-point filter mask.

| **FPm** | **Meaning**                                                                                                                                               |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | PMSFCR_EL1.FP controls whether floating-point operations are recorded as part of a Boolean-OR filter with other masked operation type filter controls.    |
| `'1'`   | PMSFCR_EL1.FP controls whether floating-point operations are recorded as part of a Boolean-AND filter with other unmasked operation type filter controls. |

This field is ignored by the PE when PMSFCR_EL1.FT is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_pmsfcr_el1_fieldset_0_typem_fieldset_0_stm">STm, bit \[2\]</span>  
Store filter mask.

| **STm** | **Meaning**                                                                                                                                      |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | PMSFCR_EL1.ST controls whether store operations are recorded as part of a Boolean-OR filter with other masked operation type filter controls.    |
| `'1'`   | PMSFCR_EL1.ST controls whether store operations are recorded as part of a Boolean-AND filter with other unmasked operation type filter controls. |

This field is ignored by the PE when PMSFCR_EL1.FT is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_pmsfcr_el1_fieldset_0_typem_fieldset_0_ldm">LDm, bit \[1\]</span>  
Load filter mask.

| **LDm** | **Meaning**                                                                                                                                     |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | PMSFCR_EL1.LD controls whether load operations are recorded as part of a Boolean-OR filter with other masked operation type filter controls.    |
| `'1'`   | PMSFCR_EL1.LD controls whether load operations are recorded as part of a Boolean-AND filter with other unmasked operation type filter controls. |

This field is ignored by the PE when PMSFCR_EL1.FT is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_pmsfcr_el1_fieldset_0_typem_fieldset_0_bm">Bm, bit \[0\]</span>  
Branch filter mask.

| **Bm** | **Meaning**                                                                                                                                      |
|--------|--------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`  | PMSFCR_EL1.B controls whether branch operations are recorded as part of a Boolean-OR filter with other masked operation type filter controls.    |
| `'1'`  | PMSFCR_EL1.B controls whether branch operations are recorded as part of a Boolean-AND filter with other unmasked operation type filter controls. |

This field is ignored by the PE when PMSFCR_EL1.FT is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="fieldset_aarch64_pmsfcr_el1_fieldset_0_typem_fieldset_1">TYPEm encoding when FEAT_SPE_EFT is not implemented</span>  
<div id="aarch64_pmsfcr_el1_fieldset_0_typem_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89c74?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89c74" />

</div>

<span id="field_aarch64_pmsfcr_el1_fieldset_0_typem_fieldset_1_reserved">Bits \[4:0\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_AArch64_PMSFCR_EL1_fieldset_0_Reserved">Bits \[47:21\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_pmsfcr_el1_fieldset_0_type">TYPE, bits \[20:16\]</span>  
<span id="fieldset_aarch64_pmsfcr_el1_fieldset_0_type_simd">SIMD, bit \[4\]</span>  
<span id="field_aarch64_pmsfcr_el1_fieldset_0_type_simd_simd">When FEAT_SPE_EFT is implemented:</span>  
SIMD filter enable.

<table>
<thead>
<tr class="header">
<th><strong>SIMD</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>If PMSFCR_EL1.SIMDm is 1, then record only operations that are not SIMD operations.</p>
<p>Otherwise, do not record SIMD operations, unless allowed by another operation type filter.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>If PMSFCR_EL1.SIMDm is 1, then record only operations that are SIMD operations.</p>
<p>Otherwise, record all SIMD operations.</p></td>
</tr>
</tbody>
</table>

This field is ignored by the PE and no records are removed by this filter when any of the following apply:

- PMSFCR_EL1.FT is 0.
- PMSFCR_EL1.SIMDm is 0 and the values of the PMSFCR_EL1.{SIMD, FP, ST, LD, B} bits for which the corresponding PMSFCR_EL1.{SIMDm, FPm, STm, LDm, Bm} bit is zero are all zero.

For filtering purposes, SIMD operations means all Advanced SIMD, SVE, and SME SIMD operations.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_pmsfcr_el1_fieldset_0_type_simd_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_pmsfcr_el1_fieldset_0_type_fp">FP, bit \[3\]</span>  
<span id="field_aarch64_pmsfcr_el1_fieldset_0_type_fp_fp">When FEAT_SPE_EFT is implemented:</span>  
Floating-point filter enable.

<table>
<thead>
<tr class="header">
<th><strong>FP</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>If PMSFCR_EL1.FPm is 1, then record only operations that are not floating-point operations.</p>
<p>Otherwise, do not record floating-point operations, unless allowed by another operation type filter.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>If PMSFCR_EL1.FPm is 1, then record only operations that are floating-point operations.</p>
<p>Otherwise, record all floating-point operations.</p></td>
</tr>
</tbody>
</table>

This field is ignored by the PE and no records are removed by this filter when any of the following apply:

- PMSFCR_EL1.FT is 0.
- PMSFCR_EL1.FPm is 0 and the values of the PMSFCR_EL1.{SIMD, FP, ST, LD, B} bits for which the corresponding PMSFCR_EL1.{SIMDm, FPm, STm, LDm, Bm} bit is zero are all zero.

For filtering purposes, floating-point operations means all scalar, Advanced SIMD, SVE, and SME floating-point operations, as defined by the FP_SPEC event.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_pmsfcr_el1_fieldset_0_type_fp_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_pmsfcr_el1_fieldset_0_type_st">ST, bit \[2\]</span>  
Store filter enable.

<table>
<thead>
<tr class="header">
<th><strong>ST</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_eft" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_eft">FEAT_SPE_EFT</a> is implemented and PMSFCR_EL1.STm is 1, then record only operations that are not store operations.</p>
<p>Otherwise, do not record store operations, unless allowed by another operation type filter.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_eft" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_eft">FEAT_SPE_EFT</a> is implemented and PMSFCR_EL1.STm is 1, then record only operations that are store operations.</p>
<p>Otherwise, record all store operations.</p></td>
</tr>
</tbody>
</table>

This field is ignored by the PE and no records are removed by this filter when any of the following apply:

- PMSFCR_EL1.FT is 0.
- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_eft" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_eft">FEAT_SPE_EFT</a> is implemented, PMSFCR_EL1.STm is 0, and the values of the PMSFCR_EL1.{SIMD, FP, ST, LD, B} bits for which the corresponding PMSFCR_EL1.{SIMDm, FPm, STm, LDm, Bm} bit is zero are all zero.

For filtering purposes, store operations includes vector stores and all atomic operations.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_pmsfcr_el1_fieldset_0_type_ld">LD, bit \[1\]</span>  
Load filter enable.

<table>
<thead>
<tr class="header">
<th><strong>LD</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_eft" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_eft">FEAT_SPE_EFT</a> is implemented and PMSFCR_EL1.LDm is 1, then record only operations that are not load operations.</p>
<p>Otherwise, do not record load operations, unless allowed by another operation type filter.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_eft" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_eft">FEAT_SPE_EFT</a> is implemented and PMSFCR_EL1.LDm is 1, then record only operations that are load operations.</p>
<p>Otherwise, record all load operations.</p></td>
</tr>
</tbody>
</table>

This field is ignored by the PE and no records are removed by this filter when any of the following apply:

- PMSFCR_EL1.FT is 0.
- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_eft" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_eft">FEAT_SPE_EFT</a> is implemented, PMSFCR_EL1.LDm is 0, and the values of the PMSFCR_EL1.{SIMD, FP, ST, LD, B} bits for which the corresponding PMSFCR_EL1.{SIMDm, FPm, STm, LDm, Bm} bit is zero are all zero.

For filtering purposes, load operations includes vector loads and atomic operations that return a value to the PE.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_pmsfcr_el1_fieldset_0_type_b">B, bit \[0\]</span>  
Branch filter enable.

<table>
<thead>
<tr class="header">
<th><strong>B</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_eft" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_eft">FEAT_SPE_EFT</a> is implemented and PMSFCR_EL1.Bm is 1, then record only operations that are not branch operations.</p>
<p>Otherwise, do not record branch operations.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_eft" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_eft">FEAT_SPE_EFT</a> is implemented and PMSFCR_EL1.Bm is 1, then record only operations that are branch operations.</p>
<p>Otherwise, record all branch operations.</p></td>
</tr>
</tbody>
</table>

This field is ignored by the PE and no records are removed by this filter when any of the following apply:

- PMSFCR_EL1.FT is 0.
- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_eft" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_eft">FEAT_SPE_EFT</a> is implemented, PMSFCR_EL1.Bm is 0, and the values of the PMSFCR_EL1.{SIMD, FP, ST, LD, B} bits for which the corresponding PMSFCR_EL1.{SIMDm, FPm, STm, LDm, Bm} bit is zero are all zero.

For filtering purposes, branch operations includes exception returns.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

Bits \[15:5\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_pmsfcr_el1_fieldset_0_fds">FDS, bit \[4\]</span>  
<span id="field_aarch64_pmsfcr_el1_fieldset_0_fds_fds">When FEAT_SPE_FDS is implemented:</span>  
Filter by Data Source.

| **FDS** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | Data Source filtering disabled.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `'1'`   | Data Source filtering enabled. Samples of load instructions reporting a Data Source not selected by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-10-PMSDSFR-EL1--Sampling-Data-Source-Filter-Register?lang=en#reg_aarch64_pmsdsfr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-10-PMSDSFR-EL1--Sampling-Data-Source-Filter-Register?lang=en#reg_aarch64_pmsdsfr_el1">PMSDSFR_EL1</a> will not be recorded. |

If PMSFCR_EL1.FDS is 1 and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-10-PMSDSFR-EL1--Sampling-Data-Source-Filter-Register?lang=en#reg_aarch64_pmsdsfr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-10-PMSDSFR-EL1--Sampling-Data-Source-Filter-Register?lang=en#reg_aarch64_pmsdsfr_el1">PMSDSFR_EL1</a> is zero, then no load operations with a Data Source will be recorded.

Load operations without a Data Source and other sampled operations are unaffected by this field.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_pmsfcr_el1_fieldset_0_fds_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_pmsfcr_el1_fieldset_0_fne">FnE, bit \[3\]</span>  
<span id="field_aarch64_pmsfcr_el1_fieldset_0_fne_fne">When FEAT_SPE_FnE is implemented:</span>  
Filter by event, inverted.

| **FnE** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | Inverted event filtering disabled.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| `'1'`   | Inverted event filtering enabled. Samples including the events selected by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-17-PMSNEVFR-EL1--Sampling-Inverted-Event-Filter-Register?lang=en#reg_aarch64_pmsnevfr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-17-PMSNEVFR-EL1--Sampling-Inverted-Event-Filter-Register?lang=en#reg_aarch64_pmsnevfr_el1">PMSNEVFR_EL1</a> will not be recorded. |

If any of the following are true, then for each sampled operation, it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether the sample is discarded or the PE behaves as if PMSFCR_EL1.FnE is 0:

- PMSFCR_EL1.FnE is 1 and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-17-PMSNEVFR-EL1--Sampling-Inverted-Event-Filter-Register?lang=en#reg_aarch64_pmsnevfr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-17-PMSNEVFR-EL1--Sampling-Inverted-Event-Filter-Register?lang=en#reg_aarch64_pmsnevfr_el1">PMSNEVFR_EL1</a> is zero.
- PMSFCR_EL1.FnE is 1, PMSFCR_EL1.FE is 1, and there exists a value x such that <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-11-PMSEVFR-EL1--Sampling-Event-Filter-Register?lang=en#reg_aarch64_pmsevfr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-11-PMSEVFR-EL1--Sampling-Event-Filter-Register?lang=en#reg_aarch64_pmsevfr_el1">PMSEVFR_EL1</a>.E\[x\] is 1 and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-17-PMSNEVFR-EL1--Sampling-Inverted-Event-Filter-Register?lang=en#reg_aarch64_pmsnevfr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-17-PMSNEVFR-EL1--Sampling-Inverted-Event-Filter-Register?lang=en#reg_aarch64_pmsnevfr_el1">PMSNEVFR_EL1</a>.E\[x\] is 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_pmsfcr_el1_fieldset_0_fne_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_pmsfcr_el1_fieldset_0_fl">FL, bit \[2\]</span>  
Filter by latency.

| **FL** | **Meaning**                                                                                                 |
|--------|-------------------------------------------------------------------------------------------------------------|
| `'0'`  | Latency filtering disabled.                                                                                 |
| `'1'`  | Latency filtering enabled. Samples with a total latency less than PMSLATFR_EL1.MINLAT will not be recorded. |

If PMSFCR_EL1.FL is 1 and PMSLATFR_EL1.MINLAT is zero, then for each sampled operation, it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether the sample is discarded or the PE behaves as if PMSFCR_EL1.FL is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_pmsfcr_el1_fieldset_0_ft">FT, bit \[1\]</span>  
Filter by type. The filter is controlled by the TYPE and, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_eft" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_eft">FEAT_SPE_EFT</a> is implemented, TYPEm fields.

| **FT** | **Meaning**                                                                         |
|--------|-------------------------------------------------------------------------------------|
| `'0'`  | Type filtering disabled.                                                            |
| `'1'`  | Type filtering enabled. Samples not one of the selected types will not be recorded. |

Type filtering filters according to the type of the sampled operation.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_eft" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_eft">FEAT_SPE_EFT</a> is not implemented, PMSFCR_EL1.FT is 1, and the PMSFCR_EL1.{ST, LD, B} bits are all zero, then for each sampled operation, it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether the sample is discarded or the PE behaves as if PMSFCR_EL1.FT is 0.

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-5-Filtering-sample-records/-D17-5-1-Filtering-by-operation-type?lang=en#filtering_by_operation_type" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-5-Filtering-sample-records/-D17-5-1-Filtering-by-operation-type?lang=en#filtering_by_operation_type">Filtering by operation type</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_pmsfcr_el1_fieldset_0_fe">FE, bit \[0\]</span>  
Filter by event.

| **FE** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|--------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`  | Event filtering disabled.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| `'1'`  | Event filtering enabled. Samples not including the events selected by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-11-PMSEVFR-EL1--Sampling-Event-Filter-Register?lang=en#reg_aarch64_pmsevfr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-11-PMSEVFR-EL1--Sampling-Event-Filter-Register?lang=en#reg_aarch64_pmsevfr_el1">PMSEVFR_EL1</a> will not be recorded. |

If any of the following are true, then for each sampled operation, it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether the sample is discarded or the PE behaves as if PMSFCR_EL1.FE is 0:

- PMSFCR_EL1.FE is 1 and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-11-PMSEVFR-EL1--Sampling-Event-Filter-Register?lang=en#reg_aarch64_pmsevfr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-11-PMSEVFR-EL1--Sampling-Event-Filter-Register?lang=en#reg_aarch64_pmsevfr_el1">PMSEVFR_EL1</a> is zero.
- FEAT_SPE_FnE is implemented, PMSFCR_EL1.FnE is 1, PMSFCR_EL1.FE is 1, and there exists a value x such that <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-11-PMSEVFR-EL1--Sampling-Event-Filter-Register?lang=en#reg_aarch64_pmsevfr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-11-PMSEVFR-EL1--Sampling-Event-Filter-Register?lang=en#reg_aarch64_pmsevfr_el1">PMSEVFR_EL1</a>.E\[x\] is 1 and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-17-PMSNEVFR-EL1--Sampling-Inverted-Event-Filter-Register?lang=en#reg_aarch64_pmsnevfr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-17-PMSNEVFR-EL1--Sampling-Inverted-Event-Filter-Register?lang=en#reg_aarch64_pmsnevfr_el1">PMSNEVFR_EL1</a>.E\[x\] is 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing PMSFCR_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, PMSFCR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1001'` | `'1001'` | `'100'` |

    if !IsFeatureImplemented(FEAT_SPE) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CheckMDCR_EL3_NSPBTrap() then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().PMSFCR_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && MDCR_EL2().TPMS == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && CheckMDCR_EL3_NSPBTrap() then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadPMSFCR_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && CheckMDCR_EL3_NSPBTrap() then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadPMSFCR_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadPMSFCR_EL1();
    end;

###### `MSR PMSFCR_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1001'` | `'1001'` | `'100'` |

    if !IsFeatureImplemented(FEAT_SPE) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CheckMDCR_EL3_NSPBTrap() then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().PMSFCR_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && MDCR_EL2().TPMS == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && CheckMDCR_EL3_NSPBTrap() then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWritePMSFCR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && CheckMDCR_EL3_NSPBTrap() then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWritePMSFCR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWritePMSFCR_EL1(X{64}(t));
    end;
