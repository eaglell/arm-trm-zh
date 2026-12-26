##### ​D24.2.230
VTCR_EL2, Virtualization Translation Control Register

##### D24.2.230 VTCR_EL2, Virtualization Translation Control Register

The VTCR_EL2 characteristics are:

Purpose  
The control register for stage 2 of the EL1&0 translation regime.

<!-- -->

Configuration  
AArch64 System register VTCR_EL2 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-172-VTCR--Virtualization-Translation-Control-Register?lang=en#reg_aarch32_vtcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-172-VTCR--Virtualization-Translation-Control-Register?lang=en#reg_aarch32_vtcr">VTCR[31:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to VTCR_EL2 are <span class="small">UNDEFINED</span>.

If EL2 is not implemented and accesses to this register are not <span class="small">UNDEFINED</span>, this register is <span class="small">RES0</span> from EL3.

This register has no effect if EL2 is not enabled in the current Security state.

<!-- -->

Attributes  
VTCR_EL2 is a 64-bit register.

###### Field descriptions

<div id="aarch64_vtcr_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a1d2?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a1d2" />

</div>

Unless stated otherwise, any of the bits in VTCR_EL2 are permitted to be cached in a TLB.

<span id="field_aarch64_vtcr_el2_fieldset_0_reserved">Bits \[63:46\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_vtcr_el2_fieldset_0_hdbss">HDBSS, bit \[45\]</span>  
<span id="field_aarch64_vtcr_el2_fieldset_0_hdbss_hdbss">When FEAT_HDBSS is implemented:</span>  
Enable use of HDBSS.

| **HDBSS** | **Meaning**                                             |
|-----------|---------------------------------------------------------|
| `'0'`     | Hardware tracking of Dirty state Structure is disabled. |
| `'1'`     | Hardware tracking of Dirty state Structure is enabled.  |

If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.{HA, HD} is not {1, 1}, the Effective value of this field is 0.

If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.HDBSSEn is 0, then this field behaves as 0 for all purposes other than a direct read of the value of this bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_vtcr_el2_fieldset_0_hdbss_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_vtcr_el2_fieldset_0_haft">HAFT, bit \[44\]</span>  
<span id="field_aarch64_vtcr_el2_fieldset_0_haft_haft">When FEAT_HAFT is implemented:</span>  
Hardware managed Access Flag for Table descriptors.

Enables the Hardware managed Access Flag for Table descriptors.

| **HAFT** | **Meaning**                                                     |
|----------|-----------------------------------------------------------------|
| `'0'`    | Hardware managed Access Flag for Table descriptors is disabled. |
| `'1'`    | Hardware managed Access Flag for Table descriptors is enabled.  |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_vtcr_el2_fieldset_0_haft_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_AArch64_VTCR_EL2_fieldset_0_Reserved">Bits \[43:42\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_vtcr_el2_fieldset_0_tl0">TL0, bit \[41\]</span>  
<span id="field_aarch64_vtcr_el2_fieldset_0_tl0_tl0">When FEAT_THE is implemented:</span>  
Control bit to check for presence of MMU TopLevel0 permission attribute.

| **TL0** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | This bit does not have any effect on stage 2 translations.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `'1'`   | Enables MMU TopLevel0 permission attribute check for <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-215-TTBR0-EL1--Translation-Table-Base-Register-0--EL1-?lang=en#reg_aarch64_ttbr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-215-TTBR0-EL1--Translation-Table-Base-Register-0--EL1-?lang=en#reg_aarch64_ttbr0_el1">TTBR0_EL1</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-218-TTBR1-EL1--Translation-Table-Base-Register-1--EL1-?lang=en#reg_aarch64_ttbr1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-218-TTBR1-EL1--Translation-Table-Base-Register-1--EL1-?lang=en#reg_aarch64_ttbr1_el1">TTBR1_EL1</a> translations. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_vtcr_el2_fieldset_0_tl0_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_vtcr_el2_fieldset_0_gcsh">GCSH, bit \[40\]</span>  
<span id="field_aarch64_vtcr_el2_fieldset_0_gcsh_gcsh">When FEAT_THE is implemented and FEAT_GCS is implemented:</span>  
Assured stage 1 translations for Guarded Control Stacks. Enforces use of the AssuredOnly attribute in stage 2 for the memory accessed by privileged Guarded Control Stack data accesses.

| **GCSH** | **Meaning**                                                                                                                                |
|----------|--------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | For the memory accessed by privileged Guarded Control Stack data accesses, the AssuredOnly attribute in stage 2 is not required to be set. |
| `'1'`    | For the memory accessed by privileged Guarded Control Stack data accesses, the AssuredOnly attribute in stage 2 is required to be set.     |

This bit is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_vtcr_el2_fieldset_0_gcsh_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bit \[39\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_vtcr_el2_fieldset_0_d128">D128, bit \[38\]</span>  
<span id="field_aarch64_vtcr_el2_fieldset_0_d128_d128">When FEAT_D128 is implemented:</span>  
Enables VMSAv9-128 translation system for stage 2 translation.

| **D128** | **Meaning**                                                |
|----------|------------------------------------------------------------|
| `'0'`    | Translation system follows VMSAv8-64 translation process.  |
| `'1'`    | Translation system follows VMSAv9-128 translation process. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_vtcr_el2_fieldset_0_d128_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_vtcr_el2_fieldset_0_s2poe">S2POE, bit \[37\]</span>  
<span id="field_aarch64_vtcr_el2_fieldset_0_s2poe_s2poe">When FEAT_S2POE is implemented:</span>  
Enable Permission Overlay. Enables permission overlay in stage 2 Permission model.

| **S2POE** | **Meaning**       |
|-----------|-------------------|
| `'0'`     | Overlay disabled. |
| `'1'`     | Overlay enabled.  |

This bit is not permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_vtcr_el2_fieldset_0_s2poe_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_vtcr_el2_fieldset_0_s2pie">S2PIE, bit \[36\]</span>  
<span id="field_aarch64_vtcr_el2_fieldset_0_s2pie_s2pie">When FEAT_S2PIE is implemented:</span>  
Select Permission Model. Enables usage of permission indirection in stage 2 Permission model.

| **S2PIE** | **Meaning**                |
|-----------|----------------------------|
| `'0'`     | Direct permission model.   |
| `'1'`     | Indirect permission model. |

This field is <span class="small">RES1</span> when VTCR_EL2.D128 is set.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_vtcr_el2_fieldset_0_s2pie_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_vtcr_el2_fieldset_0_tl1">TL1, bit \[35\]</span>  
<span id="field_aarch64_vtcr_el2_fieldset_0_tl1_tl1">When FEAT_THE is implemented:</span>  
Control bit to check for presence of MMU TopLevel1 permission attribute.

| **TL1** | **Meaning**                                                                                |
|---------|--------------------------------------------------------------------------------------------|
| `'0'`   | This bit does not have any effect on stage 2 translations.                                 |
| `'1'`   | Enables MMU TopLevel1 permission attribute check for TTBR0_EL1 and TTBR1_EL1 translations. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_vtcr_el2_fieldset_0_tl1_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_vtcr_el2_fieldset_0_assuredonly">AssuredOnly, bit \[34\]</span>  
<span id="field_aarch64_vtcr_el2_fieldset_0_assuredonly_assuredonly">When FEAT_THE is implemented:</span>  
AssuredOnly attribute enable for VMSAv8-64. Configures use of bit\[58\] of the stage 2 translation table Block or Page descriptor.

| **AssuredOnly** | **Meaning**                                                                                             |
|-----------------|---------------------------------------------------------------------------------------------------------|
| `'0'`           | Bit\[58\] of each stage 2 translation Block or Page descriptor does not indicate AssuredOnly attribute. |
| `'1'`           | Bit\[58\] of each stage 2 translation Block or Page descriptor indicates AssuredOnly attribute.         |

This field is <span class="small">RES0</span> when VTCR_EL2.D128 is 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_vtcr_el2_fieldset_0_assuredonly_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_vtcr_el2_fieldset_0_sl2">SL2, bit \[33\]</span>  
<span id="field_aarch64_vtcr_el2_fieldset_0_sl2_sl2">When FEAT_LPA2 is implemented and (FEAT_D128 is not implemented or VTCR_EL2.D128 == `'0'`):</span>  
Starting level of the stage 2 translation lookup controlled by VTCR_EL2.

If VTCR_EL2.DS == 1, then VTCR_EL2.SL2, in combination with VTCR_EL2.SL0, gives encodings for the stage 2 translation table walk initial lookup level.

If VTCR_EL2.DS == 0, then VTCR_EL2.SL2 is <span class="small">RES0</span>.

If the translation granule size is not 4KB, then this field is <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_vtcr_el2_fieldset_0_sl2_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_vtcr_el2_fieldset_0_ds">DS, bit \[32\]</span>  
<span id="field_aarch64_vtcr_el2_fieldset_0_ds_ds">When FEAT_LPA2 is implemented and (FEAT_D128 is not implemented or VTCR_EL2.D128 == `'0'`):</span>  
This field affects:

- Whether a 52-bit output address can be described by the translation tables of the 4KB or 16KB translation granules.

- The minimum value of VTCR_EL2.T0SZ and VSTCR_EL2.T0SZ.

- How and where shareability for Block and Page descriptors are encoded.

<table>
<thead>
<tr class="header">
<th><strong>DS</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>Bits[49:48] of translation descriptors are <span class="small">RES0</span>.</p>
<p>Bits[9:8] in Block and Page descriptors encode shareability information in the SH[1:0] field. Bits[9:8] in Table descriptors are ignored by hardware.</p>
<p>If 52-bit PA is supported, the effective minimum value of VTCR_EL2.T0SZ and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-228-VSTCR-EL2--Virtualization-Secure-Translation-Control-Register?lang=en#reg_aarch64_vstcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-228-VSTCR-EL2--Virtualization-Secure-Translation-Control-Register?lang=en#reg_aarch64_vstcr_el2">VSTCR_EL2</a>.T0SZ for 4KB and 16KB granule is 16. Any memory access using a smaller value generates a stage 2 level 0 translation table fault.</p>
<p>Output address[51:48] is <code>'0000'</code>.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>Bits[49:48] of translation descriptors hold output address[49:48].</p>
<p>Bits[9:8] in translation descriptors hold output address[51:50].</p>
<p>The shareability information of Block and Page descriptors for cacheable locations is determined by VTCR_EL2.SH0.</p>
<p>If 52-bit PA is supported, the effective minimum value of VTCR_EL2.T0SZ and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-228-VSTCR-EL2--Virtualization-Secure-Translation-Control-Register?lang=en#reg_aarch64_vstcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-228-VSTCR-EL2--Virtualization-Secure-Translation-Control-Register?lang=en#reg_aarch64_vstcr_el2">VSTCR_EL2</a>.T0SZ for 4KB and 16KB granule is 12. Any memory access using a smaller value generates a stage 2 level 0 translation table fault.</p>
<p>For the TLBI range instructions affecting IPA, the format of the argument is changed so that bits[36:0] hold BaseADDR[52:16]. For the 4KB translation granule, bits[15:12] of BaseADDR are treated as <code>'0000'</code>. For the 16KB translation granule, bits[15:14] of BaseADDR are treated as <code>'00'</code>.</p>
<blockquote>
<h4 id="note">Note</h4>
<p>This forces alignment of the ranges used by the TLBI range instructions.</p>
</blockquote></td>
</tr>
</tbody>
</table>

See also <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-10-Intermediate-physical-address-size-configuration?lang=en#mdsec_intermediate_physical_address_size_configuration" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-10-Intermediate-physical-address-size-configuration?lang=en#mdsec_intermediate_physical_address_size_configuration">‘Intermediate physical address size configuration’</a>.

This field is <span class="small">RES0</span> for a 64KB translation granule.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_vtcr_el2_fieldset_0_ds_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bit \[31\]  
Reserved, <span class="small">RES1</span>.

<!-- -->

<span id="fieldset_aarch64_vtcr_el2_fieldset_0_nsa">NSA, bit \[30\]</span>  
<span id="field_aarch64_vtcr_el2_fieldset_0_nsa_nsa">When FEAT_SEL2 is implemented:</span>  
Non-secure stage 2 translation output address space for the Secure EL1&0 translation regime.

| **NSA** | **Meaning**                                                                                                                  |
|---------|------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | All stage 2 translations for the Non-secure IPA space of the Secure EL1&0 translation regime access the Secure PA space.     |
| `'1'`   | All stage 2 translations for the Non-secure IPA space of the Secure EL1&0 translation regime access the Non-secure PA space. |

This bit behaves as 1 for all purposes other than reading back the value of the bit when one of the following is true:

- The value of VTCR_EL2.NSW is 1.
- The value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-228-VSTCR-EL2--Virtualization-Secure-Translation-Control-Register?lang=en#reg_aarch64_vstcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-228-VSTCR-EL2--Virtualization-Secure-Translation-Control-Register?lang=en#reg_aarch64_vstcr_el2">VSTCR_EL2</a>.SA is 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_vtcr_el2_fieldset_0_nsa_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_vtcr_el2_fieldset_0_nsw">NSW, bit \[29\]</span>  
<span id="field_aarch64_vtcr_el2_fieldset_0_nsw_nsw">When FEAT_SEL2 is implemented:</span>  
Non-secure stage 2 translation table address space for the Secure EL1&0 translation regime.

| **NSW** | **Meaning**                                                                                                                             |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | All stage 2 translation table walks for the Non-secure IPA space of the Secure EL1&0 translation regime are to the Secure PA space.     |
| `'1'`   | All stage 2 translation table walks for the Non-secure IPA space of the Secure EL1&0 translation regime are to the Non-secure PA space. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_vtcr_el2_fieldset_0_nsw_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_vtcr_el2_fieldset_0_hwu62">HWU62, bit \[28\]</span>  
<span id="field_aarch64_vtcr_el2_fieldset_0_hwu62_hwu62">When FEAT_HPDS2 is implemented:</span>  
Hardware Use. Indicates <span class="small">IMPLEMENTATION DEFINED</span> hardware use of bit\[62\] of the stage 2 translation table Block or Page entry.

| **HWU62** | **Meaning**                                                                                                                                                  |
|-----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`     | Bit\[62\] of each stage 2 translation table Block or Page entry cannot be used by hardware for an <span class="small">IMPLEMENTATION DEFINED</span> purpose. |
| `'1'`     | Bit\[62\] of each stage 2 translation table Block or Page entry can be used by hardware for an <span class="small">IMPLEMENTATION DEFINED</span> purpose.    |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_vtcr_el2_fieldset_0_hwu62_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_vtcr_el2_fieldset_0_hwu61">HWU61, bit \[27\]</span>  
<span id="field_aarch64_vtcr_el2_fieldset_0_hwu61_hwu61">When FEAT_HPDS2 is implemented:</span>  
Hardware Use. Indicates <span class="small">IMPLEMENTATION DEFINED</span> hardware use of bit\[61\] of the stage 2 translation table Block or Page entry.

| **HWU61** | **Meaning**                                                                                                                                                  |
|-----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`     | Bit\[61\] of each stage 2 translation table Block or Page entry cannot be used by hardware for an <span class="small">IMPLEMENTATION DEFINED</span> purpose. |
| `'1'`     | Bit\[61\] of each stage 2 translation table Block or Page entry can be used by hardware for an <span class="small">IMPLEMENTATION DEFINED</span> purpose.    |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_vtcr_el2_fieldset_0_hwu61_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_vtcr_el2_fieldset_0_hwu60">HWU60, bit \[26\]</span>  
<span id="field_aarch64_vtcr_el2_fieldset_0_hwu60_hwu60">When FEAT_HPDS2 is implemented:</span>  
Hardware Use. Indicates <span class="small">IMPLEMENTATION DEFINED</span> hardware use of bit\[60\] of the stage 2 translation table Block or Page entry.

| **HWU60** | **Meaning**                                                                                                                                                  |
|-----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`     | Bit\[60\] of each stage 2 translation table Block or Page entry cannot be used by hardware for an <span class="small">IMPLEMENTATION DEFINED</span> purpose. |
| `'1'`     | Bit\[60\] of each stage 2 translation table Block or Page entry can be used by hardware for an <span class="small">IMPLEMENTATION DEFINED</span> purpose.    |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_vtcr_el2_fieldset_0_hwu60_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_vtcr_el2_fieldset_0_hwu59">HWU59, bit \[25\]</span>  
<span id="field_aarch64_vtcr_el2_fieldset_0_hwu59_hwu59">When FEAT_HPDS2 is implemented:</span>  
Hardware Use. Indicates <span class="small">IMPLEMENTATION DEFINED</span> hardware use of bit\[59\] of the stage 2 translation table Block or Page entry.

| **HWU59** | **Meaning**                                                                                                                                                  |
|-----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`     | Bit\[59\] of each stage 2 translation table Block or Page entry cannot be used by hardware for an <span class="small">IMPLEMENTATION DEFINED</span> purpose. |
| `'1'`     | Bit\[59\] of each stage 2 translation table Block or Page entry can be used by hardware for an <span class="small">IMPLEMENTATION DEFINED</span> purpose.    |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_vtcr_el2_fieldset_0_hwu59_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bits \[24:23\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_vtcr_el2_fieldset_0_hd">HD, bit \[22\]</span>  
<span id="field_aarch64_vtcr_el2_fieldset_0_hd_hd">When FEAT_HAFDBS is implemented:</span>  
Hardware management of dirty state in stage 2 translations when EL2 is enabled in the current Security state.

| **HD** | **Meaning**                                          |
|--------|------------------------------------------------------|
| `'0'`  | Stage 2 hardware management of dirty state disabled. |
| `'1'`  | Stage 2 hardware management of dirty state enabled.  |

When the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of VTCR_EL2.HA is 0, this field behaves as 0 for all purposes other than a direct read of the value of this field.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_vtcr_el2_fieldset_0_hd_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_vtcr_el2_fieldset_0_ha">HA, bit \[21\]</span>  
<span id="field_aarch64_vtcr_el2_fieldset_0_ha_ha">When FEAT_HAF is implemented:</span>  
Hardware Access flag update in stage 2 translations when EL2 is enabled in the current Security state.

| **HA** | **Meaning**                          |
|--------|--------------------------------------|
| `'0'`  | Stage 2 Access flag update disabled. |
| `'1'`  | Stage 2 Access flag update enabled.  |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_vtcr_el2_fieldset_0_ha_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bit \[20\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_vtcr_el2_fieldset_0_vs">VS, bit \[19\]</span>  
<span id="field_aarch64_vtcr_el2_fieldset_0_vs_vs">When FEAT_VMID16 is implemented:</span>  
VMID Size.

| **VS** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|--------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`  | 8-bit VMID. The upper 8 bits of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-233-VTTBR-EL2--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch64_vttbr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-233-VTTBR-EL2--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch64_vttbr_el2">VTTBR_EL2</a> are ignored by the hardware, and treated as if they are all zeros, for every purpose except when reading back the register. |
| `'1'`  | 16-bit VMID. The upper 8 bits of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-233-VTTBR-EL2--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch64_vttbr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-233-VTTBR-EL2--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch64_vttbr_el2">VTTBR_EL2</a> are used for allocation and matching in the TLB.                                                                           |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_vtcr_el2_fieldset_0_vs_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_vtcr_el2_fieldset_0_ps">PS, bits \[18:16\]</span>  
Physical address Size for the second stage of translation.

| **PS**  | **Meaning**     |
|---------|-----------------|
| `'000'` | 32 bits, 4GB.   |
| `'001'` | 36 bits, 64GB.  |
| `'010'` | 40 bits, 1TB.   |
| `'011'` | 42 bits, 4TB.   |
| `'100'` | 44 bits, 16TB.  |
| `'101'` | 48 bits, 256TB. |
| `'110'` | 52 bits, 4PB.   |
| `'111'` | 56 bits, 64PB.  |

The values `'110'` and `'111'` represent different output address sizes depending on implementation choices and translation configuration.

The following table captures the output address size represented by the value `'110'`:

| Descriptor Format | ID_AA64MMFR0_EL1.PARange | Translation Granule | DS<sup>1</sup> | Represented OA size |
|-------------------|--------------------------|---------------------|----------------|---------------------|
| Any               | `'0101'`                 | Any                 | Any            | 48 bits, 256TB      |
| VMSAv8-64         | `'011x'`                 | 4KB or 16KB         | 0              | 48 bits, 256TB      |
| VMSAv8-64         | `'011x'`                 | 4KB or 16KB         | 1              | 52 bits, 4PB        |
| VMSAv8-64         | `'011x'`                 | 64KB                | N/A            | 52 bits, 4PB        |
| VMSAv9-128        | `'011x'`                 | Any                 | N/A            | 52 bits, 4PB        |

<sup>1</sup> This column represents the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.DS.

The following table captures the output address size represented by the value `'111'`:

| Descriptor Format | ID_AA64MMFR0_EL1.PARange | Translation Granule | Represented OA size            |
|-------------------|--------------------------|---------------------|--------------------------------|
| Any               | `'0110'`                 | Any                 | OA size represented by `'110'` |
| VMSAv8-64         | `'0111'`                 | Any                 | OA size represented by `'110'` |
| VMSAv9-128        | `'0111'`                 | Any                 | 56 bits, 64PB                  |

If 52-bit PA is supported, and the translation table descriptors cannot express an OA larger than 48-bits, then bits\[51:48\] of every translation table base address are treated as `'0000'` for the stage of translation controlled by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.

If 56-bit PA is supported, and the translation table descriptors cannot express an OA larger than 52-bits, then bits\[55:52\] of every translation table base address are treated as `'0000'` for the stage of translation controlled by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_vtcr_el2_fieldset_0_tg0">TG0, bits \[15:14\]</span>  
Granule size for the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-233-VTTBR-EL2--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch64_vttbr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-233-VTTBR-EL2--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch64_vttbr_el2">VTTBR_EL2</a>.

| **TG0** | **Meaning** |
|---------|-------------|
| `'00'`  | 4KB.        |
| `'01'`  | 64KB.       |
| `'10'`  | 16KB.       |

Other values are reserved.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_gtg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_gtg">FEAT_GTG</a> is implemented, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1">ID_AA64MMFR0_EL1</a>.{TGran4_2, TGran16_2, TGran64_2} indicate which granule sizes are supported for stage 2 translation.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_gtg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_gtg">FEAT_GTG</a> is not implemented, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1">ID_AA64MMFR0_EL1</a>.{TGran4, TGran16, TGran64} indicate which granule sizes are supported.

If the value is programmed to either a reserved value or a size that has not been implemented, then the hardware will treat the field as if it has been programmed to an <span class="small">IMPLEMENTATION DEFINED</span> choice of the sizes that has been implemented for all purposes other than the value read back from this register.

It is <span class="small">IMPLEMENTATION DEFINED</span> whether the value read back is the value programmed or the value that corresponds to the size chosen.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_vtcr_el2_fieldset_0_sh0">SH0, bits \[13:12\]</span>  
Shareability attribute for memory associated with translation table walks using <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-233-VTTBR-EL2--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch64_vttbr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-233-VTTBR-EL2--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch64_vttbr_el2">VTTBR_EL2</a> or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-229-VSTTBR-EL2--Virtualization-Secure-Translation-Table-Base-Register?lang=en#reg_aarch64_vsttbr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-229-VSTTBR-EL2--Virtualization-Secure-Translation-Table-Base-Register?lang=en#reg_aarch64_vsttbr_el2">VSTTBR_EL2</a>.

| **SH0** | **Meaning**      |
|---------|------------------|
| `'00'`  | Non-shareable.   |
| `'10'`  | Outer Shareable. |
| `'11'`  | Inner Shareable. |

Other values are reserved. The effect of programming this field to a Reserved value is that behavior is <span class="small">CONSTRAINED UNPREDICTABLE</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_vtcr_el2_fieldset_0_orgn0">ORGN0, bits \[11:10\]</span>  
Outer Cacheability attribute for memory associated with translation table walks using <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-233-VTTBR-EL2--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch64_vttbr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-233-VTTBR-EL2--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch64_vttbr_el2">VTTBR_EL2</a> or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-229-VSTTBR-EL2--Virtualization-Secure-Translation-Table-Base-Register?lang=en#reg_aarch64_vsttbr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-229-VSTTBR-EL2--Virtualization-Secure-Translation-Table-Base-Register?lang=en#reg_aarch64_vsttbr_el2">VSTTBR_EL2</a>.

| **ORGN0** | **Meaning**                                                                   |
|-----------|-------------------------------------------------------------------------------|
| `'00'`    | Normal memory, Outer Non-cacheable.                                           |
| `'01'`    | Normal memory, Outer Write-Back Read-Allocate Write-Allocate Cacheable.       |
| `'10'`    | Normal memory, Outer Write-Through Read-Allocate No Write-Allocate Cacheable. |
| `'11'`    | Normal memory, Outer Write-Back Read-Allocate No Write-Allocate Cacheable.    |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_vtcr_el2_fieldset_0_irgn0">IRGN0, bits \[9:8\]</span>  
Inner Cacheability attribute for memory associated with translation table walks using <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-233-VTTBR-EL2--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch64_vttbr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-233-VTTBR-EL2--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch64_vttbr_el2">VTTBR_EL2</a> or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-229-VSTTBR-EL2--Virtualization-Secure-Translation-Table-Base-Register?lang=en#reg_aarch64_vsttbr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-229-VSTTBR-EL2--Virtualization-Secure-Translation-Table-Base-Register?lang=en#reg_aarch64_vsttbr_el2">VSTTBR_EL2</a>.

| **IRGN0** | **Meaning**                                                                   |
|-----------|-------------------------------------------------------------------------------|
| `'00'`    | Normal memory, Inner Non-cacheable.                                           |
| `'01'`    | Normal memory, Inner Write-Back Read-Allocate Write-Allocate Cacheable.       |
| `'10'`    | Normal memory, Inner Write-Through Read-Allocate No Write-Allocate Cacheable. |
| `'11'`    | Normal memory, Inner Write-Back Read-Allocate No Write-Allocate Cacheable.    |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="fieldset_aarch64_vtcr_el2_fieldset_0_sl0">SL0, bits \[7:6\]</span>  
<span id="field_aarch64_vtcr_el2_fieldset_0_sl0_sl0">When FEAT_TTST is implemented and (FEAT_D128 is not implemented or VTCR_EL2.D128 == `'0'`):</span>  
Starting level of the stage 2 translation lookup, controlled by VTCR_EL2. The meaning of this field depends on the value of VTCR_EL2.TG0.

<table>
<thead>
<tr class="header">
<th><strong>SL0</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'00'</code></p></td>
<td><p>If VTCR_EL2.TG0 is <code>'00'</code> (4KB granule):</p>
<ul>
<li><p>If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_lpa2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_lpa2">FEAT_LPA2</a> is not implemented, start at level 2.</p></li>
<li><p>If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_lpa2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_lpa2">FEAT_LPA2</a> is implemented and VTCR_EL2.SL2 is 0, start at level 2.</p></li>
<li><p>If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_lpa2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_lpa2">FEAT_LPA2</a> is implemented and VTCR_EL2.SL2 is 1, start at level -1.</p></li>
</ul>
<p>If VTCR_EL2.TG0 is <code>'10'</code> (16KB granule) or <code>'01'</code> (64KB granule), start at level 3.</p></td>
</tr>
<tr class="even">
<td><p><code>'01'</code></p></td>
<td><p>If VTCR_EL2.TG0 is <code>'00'</code> (4KB granule):</p>
<ul>
<li><p>If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_lpa2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_lpa2">FEAT_LPA2</a> is not implemented, start at level 1.</p></li>
<li><p>If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_lpa2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_lpa2">FEAT_LPA2</a> is implemented and VTCR_EL2.SL2 is 0, start at level 1.</p></li>
<li><p>If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_lpa2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_lpa2">FEAT_LPA2</a> is implemented, the combination of VTCR_EL2.SL0 == 01 and VTCR_EL2.SL2 == 1 is reserved.</p></li>
</ul>
<p>If VTCR_EL2.TG0 is <code>'10'</code> (16KB granule) or <code>'01'</code> (64KB granule), start at level 2.</p></td>
</tr>
<tr class="odd">
<td><p><code>'10'</code></p></td>
<td><p>If VTCR_EL2.TG0 is <code>'00'</code> (4KB granule):</p>
<ul>
<li><p>If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_lpa2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_lpa2">FEAT_LPA2</a> is not implemented, start at level 0.</p></li>
<li><p>If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_lpa2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_lpa2">FEAT_LPA2</a> is implemented and VTCR_EL2.SL2 is 0, start at level 0.</p></li>
<li><p>If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_lpa2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_lpa2">FEAT_LPA2</a> is implemented, the combination of VTCR_EL2.SL0 == 10 and VTCR_EL2.SL2 == 1 is reserved.</p></li>
</ul>
<p>If VTCR_EL2.TG0 is <code>'10'</code> (16KB granule) or <code>'01'</code> (64KB granule), start at level 1.</p></td>
</tr>
<tr class="even">
<td><p><code>'11'</code></p></td>
<td><p>If VTCR_EL2.TG0 is <code>'00'</code> (4KB granule):</p>
<ul>
<li><p>If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_lpa2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_lpa2">FEAT_LPA2</a> is not implemented, start at level 3.</p></li>
<li><p>If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_lpa2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_lpa2">FEAT_LPA2</a> is implemented and VTCR_EL2.SL2 is 0, start at level 3.</p></li>
<li><p>If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_lpa2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_lpa2">FEAT_LPA2</a> is implemented, the combination of VTCR_EL2.SL0 == 11 and VTCR_EL2.SL2 == 1 is reserved.</p></li>
</ul>
<p>If VTCR_EL2.TG0 is <code>'10'</code> (16KB granule) and <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_lpa2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_lpa2">FEAT_LPA2</a> is implemented, start at level 0.</p></td>
</tr>
</tbody>
</table>

If this field is programmed to a value that is not consistent with the programming of VTCR_EL2.T0SZ, then a stage 2 level 0 Translation fault is generated.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch64_VTCR_EL2_fieldset_0_SL0_SL0">When FEAT_TTST is not implemented and (FEAT_D128 is not implemented or VTCR_EL2.D128 == `'0'`):</span>  
Starting level of the stage 2 translation lookup, controlled by VTCR_EL2. The meaning of this field depends on the value of VTCR_EL2.TG0.

| **SL0** | **Meaning**                                                                                                                                     |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| `'00'`  | If VTCR_EL2.TG0 is `'00'` (4KB granule), start at level 2. If VTCR_EL2.TG0 is `'10'` (16KB granule) or `'01'` (64KB granule), start at level 3. |
| `'01'`  | If VTCR_EL2.TG0 is `'00'` (4KB granule), start at level 1. If VTCR_EL2.TG0 is `'10'` (16KB granule) or `'01'` (64KB granule), start at level 2. |
| `'10'`  | If VTCR_EL2.TG0 is `'00'` (4KB granule), start at level 0. If VTCR_EL2.TG0 is `'10'` (16KB granule) or `'01'` (64KB granule), start at level 1. |

All other values are reserved. If this field is programmed to a reserved value, or to a value that is not consistent with the programming of VTCR_EL2.T0SZ, then a stage 2 level 0 Translation fault is generated.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_vtcr_el2_fieldset_0_sl0_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_vtcr_el2_fieldset_0_t0sz">T0SZ, bits \[5:0\]</span>  
The size offset of the memory region addressed by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-233-VTTBR-EL2--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch64_vttbr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-233-VTTBR-EL2--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch64_vttbr_el2">VTTBR_EL2</a>. The region size is 2<sup>(64-T0SZ)</sup> bytes.

The maximum and minimum possible values for T0SZ depend on the level of translation table and the memory translation granule size, as described in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture?lang=en#caciiijc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture?lang=en#caciiijc">‘The AArch64 Virtual Memory System Architecture’</a>.

If this field is programmed to a value that is not consistent with the programming of SL0, then a stage 2 level 0 Translation fault is generated.

> #### Note
>
> For the 4KB translation granule, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_lpa2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_lpa2">FEAT_LPA2</a> is implemented, VTCR_EL2.DS is 1, and this field is less than 16, the translation table walk begins with a level -1 initial lookup.
>
> For the 16KB translation granule, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_lpa2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_lpa2">FEAT_LPA2</a> is implemented, VTCR_EL2.DS is 1, and this field is less than 17, the translation table walk begins with a level 0 initial lookup.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing VTCR_EL2

Unless stated otherwise, any of the bits in VTCR_EL2 are permitted to be cached in a TLB.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, VTCR_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0010'` | `'0001'` | `'010'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'1x1'} then
            X{64}(t) = NVMem(0x040);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        X{64}(t) = DirectReadVTCR_EL2();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadVTCR_EL2();
    end;

###### `MSR VTCR_EL2, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0010'` | `'0001'` | `'010'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'1x1'} then
            NVMem(0x040) = X{64}(t);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        DirectWriteVTCR_EL2(X{64}(t));
    elsif PSTATE.EL == EL3 then
        DirectWriteVTCR_EL2(X{64}(t));
    end;
