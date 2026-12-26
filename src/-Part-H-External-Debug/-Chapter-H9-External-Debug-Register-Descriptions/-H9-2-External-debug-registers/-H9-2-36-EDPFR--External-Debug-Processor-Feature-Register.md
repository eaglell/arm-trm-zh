##### ​H9.2.36 EDPFR,
External Debug Processor Feature Register

##### H9.2.36 EDPFR, External Debug Processor Feature Register

The EDPFR characteristics are:

Purpose  
Provides information about implemented PE features.

For general information about the interpretation of the ID registers, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi">‘Principles of the ID scheme for fields in ID registers’</a>.

<!-- -->

Configuration  
There are no configuration notes.

<!-- -->

Attributes  
EDPFR is a 64-bit register.

###### Field descriptions

<div id="ext_edpfr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a30a?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a30a" />

</div>

<span id="field_ext_edpfr_fieldset_0_reserved">Bits \[63:48\]</span>  
Reserved, <span class="small">UNKNOWN</span>.

<!-- -->

<span id="field_ext_edpfr_fieldset_0_amu">AMU, bits \[47:44\]</span>  
Indicates support for Activity Monitors Extension.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **AMU**  | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'` | Activity Monitors Extension is not implemented.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| `'0001'` | <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_amuv1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_amuv1">FEAT_AMUv1</a> is implemented.                                                                                               |
| `'0010'` | <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_amuv1p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_amuv1p1">FEAT_AMUv1p1</a> is implemented. As `'0001'` and adds support for virtualization of the activity monitor event counters. |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_amuv1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_amuv1">FEAT_AMUv1</a> implements the functionality identified by the value `'0001'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_amuv1p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_amuv1p1">FEAT_AMUv1p1</a> implements the functionality identified by the value `'0010'`.

In Armv8.0, the only permitted value is `'0000'`.

In Armv8.4, the permitted values are `'0000'` and `'0001'`.

From Armv8.6, the permitted values are `'0000'`, `'0001'`, and `'0010'`.

Access to this field is RO.

<!-- -->

<span id="field_ext_EDPFR_fieldset_0_Reserved">Bits \[43:40\]</span>  
Reserved, <span class="small">UNKNOWN</span>.

<!-- -->

<span id="field_ext_edpfr_fieldset_0_sel2">SEL2, bits \[39:36\]</span>  
Secure EL2.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SEL2** | **Meaning**                    |
|----------|--------------------------------|
| `'0000'` | Secure EL2 is not implemented. |
| `'0001'` | Secure EL2 is implemented.     |

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_sel2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_sel2">FEAT_SEL2</a> implements the functionality identified by the value `'0001'`

All other values are reserved.

Access to this field is RO.

<!-- -->

<span id="field_ext_edpfr_fieldset_0_sve">SVE, bits \[35:32\]</span>  
Scalable Vector Extension.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SVE**  | **Meaning**             |
|----------|-------------------------|
| `'0000'` | SVE is not implemented. |
| `'0001'` | SVE is implemented.     |

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sve" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sve">FEAT_SVE</a> implements the functionality identified by the value `'0001'`.

All other values are reserved.

Access to this field is RO.

<!-- -->

Bits \[31:28\]  
Reserved, <span class="small">UNKNOWN</span>.

<!-- -->

<span id="field_ext_edpfr_fieldset_0_gic">GIC, bits \[27:24\]</span>  
System register GIC interface support.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **GIC**  | **Meaning**                                                                              |
|----------|------------------------------------------------------------------------------------------|
| `'0000'` | GIC CPU interface System registers not implemented.                                      |
| `'0001'` | System register interface to versions 3.0 and 4.0 of the GIC CPU interface is supported. |
| `'0011'` | System register interface to version 4.1 of the GIC CPU interface is supported.          |

All other values are reserved.

In an implementation that supports AArch64, this field returns the value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-94-ID-AA64PFR0-EL1--AArch64-Processor-Feature-Register-0?lang=en#reg_aarch64_id_aa64pfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-94-ID-AA64PFR0-EL1--AArch64-Processor-Feature-Register-0?lang=en#reg_aarch64_id_aa64pfr0_el1">ID_AA64PFR0_EL1</a>.GIC.

Access to this field is RO.

<!-- -->

<span id="field_ext_edpfr_fieldset_0_advsimd">AdvSIMD, bits \[23:20\]</span>  
Advanced SIMD.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_fp16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_fp16">FEAT_FP16</a> is implemented, indicates support for the half-precision floating-point arithmetic instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

<table>
<thead>
<tr class="header">
<th><strong>AdvSIMD</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0000'</code></p></td>
<td><p>Advanced SIMD is implemented, including support for the following SISD and SIMD operations:</p>
<ul>
<li>Integer byte, halfword, word and doubleword element operations.</li>
<li>Single-precision and double-precision floating-point arithmetic.</li>
<li>Conversions between single-precision and half-precision data types, and double-precision and half-precision data types.</li>
</ul></td>
</tr>
<tr class="even">
<td><p><code>'0001'</code></p></td>
<td><p>As <code>'0000'</code>, and adds support for half-precision floating-point arithmetic.</p></td>
</tr>
<tr class="odd">
<td><p><code>'1111'</code></p></td>
<td><p>Advanced SIMD is not implemented.</p></td>
</tr>
</tbody>
</table>

All other values are reserved.

This field must have the same value as the FP field.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_advsimd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_advsimd">FEAT_AdvSIMD</a> implements the functionality identified by the value `'0000'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_fp16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_fp16">FEAT_FP16</a> implements the functionality identified by the value `'0001'`.

In an implementation that supports AArch64, this field returns the value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-94-ID-AA64PFR0-EL1--AArch64-Processor-Feature-Register-0?lang=en#reg_aarch64_id_aa64pfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-94-ID-AA64PFR0-EL1--AArch64-Processor-Feature-Register-0?lang=en#reg_aarch64_id_aa64pfr0_el1">ID_AA64PFR0_EL1</a>.AdvSIMD.

Access to this field is RO.

<!-- -->

<span id="field_ext_edpfr_fieldset_0_fp">FP, bits \[19:16\]</span>  
If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_fp16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_fp16">FEAT_FP16</a> is implemented, indicates support for the half-precision floating-point arithmetic instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

<table>
<thead>
<tr class="header">
<th><strong>FP</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0000'</code></p></td>
<td><p>Floating-point is implemented, and includes support for:</p>
<ul>
<li>Single-precision and double-precision floating-point types.</li>
<li>Conversions between single-precision and half-precision data types, and double-precision and half-precision data types.</li>
</ul></td>
</tr>
<tr class="even">
<td><p><code>'0001'</code></p></td>
<td><p>As <code>'0000'</code>, and adds support for half-precision floating-point arithmetic.</p></td>
</tr>
<tr class="odd">
<td><p><code>'1111'</code></p></td>
<td><p>Floating-point is not implemented.</p></td>
</tr>
</tbody>
</table>

All other values are reserved.

This field must have the same value as the AdvSIMD field.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_fp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_fp">FEAT_FP</a> implements the functionality identified by the value `'0000'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_fp16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_fp16">FEAT_FP16</a> implements the functionality identified by the value `'0001'`.

In an implementation that supports AArch64, this field returns the value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-94-ID-AA64PFR0-EL1--AArch64-Processor-Feature-Register-0?lang=en#reg_aarch64_id_aa64pfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-94-ID-AA64PFR0-EL1--AArch64-Processor-Feature-Register-0?lang=en#reg_aarch64_id_aa64pfr0_el1">ID_AA64PFR0_EL1</a>.FP.

Access to this field is RO.

<!-- -->

<span id="field_ext_edpfr_fieldset_0_el3">EL3, bits \[15:12\]</span>  
AArch64 EL3 Exception level handling.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **EL3**  | **Meaning**                                                    |
|----------|----------------------------------------------------------------|
| `'0000'` | EL3 is not implemented or cannot be executed in AArch64 state. |
| `'0001'` | EL3 can be executed in AArch64 state only.                     |
| `'0010'` | EL3 can be executed in both Execution states.                  |

When the value of <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-10-EDAA32PFR--External-Debug-Auxiliary-Processor-Feature-Register?lang=en#reg_ext_edaa32pfr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-10-EDAA32PFR--External-Debug-Auxiliary-Processor-Feature-Register?lang=en#reg_ext_edaa32pfr">EDAA32PFR</a>.EL3 is nonzero, this field must be `'0000'`.

All other values are reserved.

In an Armv8-A implementation that supports AArch64, this field returns the value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-94-ID-AA64PFR0-EL1--AArch64-Processor-Feature-Register-0?lang=en#reg_aarch64_id_aa64pfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-94-ID-AA64PFR0-EL1--AArch64-Processor-Feature-Register-0?lang=en#reg_aarch64_id_aa64pfr0_el1">ID_AA64PFR0_EL1</a>.EL3.

Access to this field is RO.

<!-- -->

<span id="field_ext_edpfr_fieldset_0_el2">EL2, bits \[11:8\]</span>  
AArch64 EL2 Exception level handling.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **EL2**  | **Meaning**                                                    |
|----------|----------------------------------------------------------------|
| `'0000'` | EL2 is not implemented or cannot be executed in AArch64 state. |
| `'0001'` | EL2 can be executed in AArch64 state only.                     |
| `'0010'` | EL2 can be executed in both Execution states.                  |

When the value of <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-10-EDAA32PFR--External-Debug-Auxiliary-Processor-Feature-Register?lang=en#reg_ext_edaa32pfr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-10-EDAA32PFR--External-Debug-Auxiliary-Processor-Feature-Register?lang=en#reg_ext_edaa32pfr">EDAA32PFR</a>.EL2 is nonzero, this field must be `'0000'`.

All other values are reserved.

In an Armv8-A implementation that supports AArch64, this field returns the value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-94-ID-AA64PFR0-EL1--AArch64-Processor-Feature-Register-0?lang=en#reg_aarch64_id_aa64pfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-94-ID-AA64PFR0-EL1--AArch64-Processor-Feature-Register-0?lang=en#reg_aarch64_id_aa64pfr0_el1">ID_AA64PFR0_EL1</a>.EL2.

Access to this field is RO.

<!-- -->

<span id="field_ext_edpfr_fieldset_0_el1">EL1, bits \[7:4\]</span>  
AArch64 EL1 Exception level handling.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

<table>
<thead>
<tr class="header">
<th><strong>EL1</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0000'</code></p></td>
<td><p>EL1 cannot be executed in AArch64 state.</p>
<p>EL1 can be executed in AArch32 state only.</p></td>
</tr>
<tr class="even">
<td><p><code>'0001'</code></p></td>
<td><p>EL1 can be executed in AArch64 state only.</p></td>
</tr>
<tr class="odd">
<td><p><code>'0010'</code></p></td>
<td><p>EL1 can be executed in both Execution states.</p></td>
</tr>
</tbody>
</table>

All other values are reserved.

In an Armv8-A implementation that supports AArch64, this field returns the value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-94-ID-AA64PFR0-EL1--AArch64-Processor-Feature-Register-0?lang=en#reg_aarch64_id_aa64pfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-94-ID-AA64PFR0-EL1--AArch64-Processor-Feature-Register-0?lang=en#reg_aarch64_id_aa64pfr0_el1">ID_AA64PFR0_EL1</a>.EL1.

Access to this field is RO.

<!-- -->

<span id="field_ext_edpfr_fieldset_0_el0">EL0, bits \[3:0\]</span>  
AArch64 EL0 Exception level handling.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

<table>
<thead>
<tr class="header">
<th><strong>EL0</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0000'</code></p></td>
<td><p>EL0 cannot be executed in AArch64 state.</p>
<p>EL0 can be executed in AArch32 state only.</p></td>
</tr>
<tr class="even">
<td><p><code>'0001'</code></p></td>
<td><p>EL0 can be executed in AArch64 state only.</p></td>
</tr>
<tr class="odd">
<td><p><code>'0010'</code></p></td>
<td><p>EL0 can be executed in both Execution states.</p></td>
</tr>
</tbody>
</table>

All other values are reserved.

In an Armv8-A implementation that supports AArch64, this field returns the value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-94-ID-AA64PFR0-EL1--AArch64-Processor-Feature-Register-0?lang=en#reg_aarch64_id_aa64pfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-94-ID-AA64PFR0-EL1--AArch64-Processor-Feature-Register-0?lang=en#reg_aarch64_id_aa64pfr0_el1">ID_AA64PFR0_EL1</a>.EL0.

Access to this field is RO.

###### Accessing EDPFR

EDPFR can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| Debug         | `0xD20`    | EDPFR        |

Accessible as follows:

- When IsCorePowered() and !DoubleLockStatus(), accesses to this register are RO.
- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are <span class="small">IMPLEMENTATION DEFINED</span>.
