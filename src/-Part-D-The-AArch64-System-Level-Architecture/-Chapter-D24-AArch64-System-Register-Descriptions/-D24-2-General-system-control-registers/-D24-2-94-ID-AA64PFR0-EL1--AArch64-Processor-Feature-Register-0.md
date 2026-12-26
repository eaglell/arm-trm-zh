##### ​D24.2.94 ID_AA64PFR0_EL1, AArch64 Processor
Feature Register 0

##### D24.2.94 ID_AA64PFR0_EL1, AArch64 Processor Feature Register 0

The ID_AA64PFR0_EL1 characteristics are:

Purpose  
Provides additional information about implemented PE features in AArch64 state.

For general information about the interpretation of the ID registers, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi">‘Principles of the ID scheme for fields in ID registers’</a>.

<!-- -->

Configuration  
This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ID_AA64PFR0_EL1 are <span class="small">UNDEFINED</span>.

The external register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-36-EDPFR--External-Debug-Processor-Feature-Register?lang=en#reg_ext_edpfr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-36-EDPFR--External-Debug-Processor-Feature-Register?lang=en#reg_ext_edpfr">EDPFR</a> gives information from this register.

<!-- -->

Attributes  
ID_AA64PFR0_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_id_aa64pfr0_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a73a?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a73a" />

</div>

<span id="field_aarch64_id_aa64pfr0_el1_fieldset_0_csv3">CSV3, bits \[63:60\]</span>  
Speculative use of faulting data.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **CSV3** | **Meaning**                                                                                                                                                                                                                                                                                                                                        |
|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'` | This PE does not disclose whether data loaded or read from a register under speculation where the data load or register read would not be permitted architecturally, can be used by instructions newer than the load or register read in a manner that allows the value of the inaccessible data to be recovered by code architecturally executed. |
| `'0001'` | Data loaded or read from a register under speculation where the data load or register read would not be permitted architecturally, cannot be used by instructions newer than the load or register read in a manner that allows the value of the inaccessible data to be recovered by code architecturally executed.                                |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_csv3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_csv3">FEAT_CSV3</a> implements the functionality identified by the value `'0001'`.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_e0pd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_e0pd">FEAT_E0PD</a> is implemented, <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_csv3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_csv3">FEAT_CSV3</a> must be implemented.

From Armv8.5, the value `'0000'` is not permitted.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64pfr0_el1_fieldset_0_csv2">CSV2, bits \[59:56\]</span>  
Speculative use of out of context prediction resources.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

<table>
<thead>
<tr class="header">
<th><strong>CSV2</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0000'</code></p></td>
<td><p>The implementation does not disclose whether <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2">FEAT_CSV2</a> is implemented.</p></td>
</tr>
<tr class="even">
<td><p><code>'0001'</code></p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2">FEAT_CSV2</a> is implemented, but <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2_2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2_2">FEAT_CSV2_2</a> and <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2_3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2_3">FEAT_CSV2_3</a> are not implemented.</p>
<p><a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-95-ID-AA64PFR1-EL1--AArch64-Processor-Feature-Register-1?lang=en#reg_aarch64_id_aa64pfr1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-95-ID-AA64PFR1-EL1--AArch64-Processor-Feature-Register-1?lang=en#reg_aarch64_id_aa64pfr1_el1">ID_AA64PFR1_EL1</a>.CSV2_frac determines whether either or both of <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2_1p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2_1p1">FEAT_CSV2_1p1</a> or <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2_1p2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2_1p2">FEAT_CSV2_1p2</a> are implemented.</p></td>
</tr>
<tr class="odd">
<td><p><code>'0010'</code></p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2_2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2_2">FEAT_CSV2_2</a> is implemented, but <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2_3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2_3">FEAT_CSV2_3</a> is not implemented.</p></td>
</tr>
<tr class="even">
<td><p><code>'0011'</code></p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2_3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2_3">FEAT_CSV2_3</a> is implemented.</p></td>
</tr>
</tbody>
</table>

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2">FEAT_CSV2</a> implements the functionality identified by the value `'0001'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2_2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2_2">FEAT_CSV2_2</a> implements the functionality identified by the value `'0010'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2_3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2_3">FEAT_CSV2_3</a> implements the functionality identified by the feature `'0011'`.

From Armv8.5, the value `'0000'` is not permitted.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64pfr0_el1_fieldset_0_rme">RME, bits \[55:52\]</span>  
Realm Management Extension (RME).

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **RME**  | **Meaning**                                           |
|----------|-------------------------------------------------------|
| `'0000'` | Realm Management Extension not implemented.           |
| `'0001'` | RMEv1 is implemented.                                 |
| `'0010'` | As `'0001'`, and adds support for the GPC2 Extension. |
| `'0011'` | As `'0010'`, and adds support for the GPC3 Extension. |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a> implements the functionality identified by the value `'0001'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_rme_gpc2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_rme_gpc2">FEAT_RME_GPC2</a> implements the functionality identified by the value `'0010'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_rme_gpc3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_rme_gpc3">FEAT_RME_GPC3</a> implements the functionality identified by the value `'0011'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64pfr0_el1_fieldset_0_dit">DIT, bits \[51:48\]</span>  
Data Independent Timing.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **DIT**  | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'` | AArch64 does not guarantee constant execution time of any instructions.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `'0001'` | AArch64 provides the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a>.DIT mechanism to guarantee constant execution time of certain instructions.                                                     |
| `'0010'` | As `'0001'` and adds support for <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_fdit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_fdit">FEAT_FDIT</a>. |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_dit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_dit">FEAT_DIT</a> implements the functionality identified by the value `'0001'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_fdit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_fdit">FEAT_FDIT</a> implements the functionality identified by the value `'0010'`.

From Armv8.4, the value `'0000'` is not permitted.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64pfr0_el1_fieldset_0_amu">AMU, bits \[47:44\]</span>  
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

<span id="field_aarch64_id_aa64pfr0_el1_fieldset_0_mpam">MPAM, bits \[43:40\]</span>  
Indicates the major version number of support for the MPAM Extension.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **MPAM** | **Meaning**                                          |
|----------|------------------------------------------------------|
| `'0000'` | The major version number of the MPAM extension is 0. |
| `'0001'` | The major version number of the MPAM extension is 1. |

All other values are reserved.

When combined with the minor version number from <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-95-ID-AA64PFR1-EL1--AArch64-Processor-Feature-Register-1?lang=en#reg_aarch64_id_aa64pfr1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-95-ID-AA64PFR1-EL1--AArch64-Processor-Feature-Register-1?lang=en#reg_aarch64_id_aa64pfr1_el1">ID_AA64PFR1_EL1</a>.MPAM_frac, the “major.minor” version is:

| MPAM Extension version | MPAM     | MPAM_frac |
|------------------------|----------|-----------|
| Not implemented.       | `'0000'` | `'0000'`  |
| v0.1 is implemented.   | `'0000'` | `'0001'`  |
| v1.0 is implemented.   | `'0001'` | `'0000'`  |
| v1.1 is implemented.   | `'0001'` | `'0001'`  |

If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-96-ID-AA64PFR2-EL1--AArch64-Processor-Feature-Register-2?lang=en#reg_aarch64_id_aa64pfr2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-96-ID-AA64PFR2-EL1--AArch64-Processor-Feature-Register-2?lang=en#reg_aarch64_id_aa64pfr2_el1">ID_AA64PFR2_EL1</a>.MPAM2 is not `'0000'`, then this field is `'0000'`.

For more information, see ‘The Memory Partitioning and Monitoring (MPAM) Extension’.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64pfr0_el1_fieldset_0_sel2">SEL2, bits \[39:36\]</span>  
Secure EL2.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SEL2** | **Meaning**                    |
|----------|--------------------------------|
| `'0000'` | Secure EL2 is not implemented. |
| `'0001'` | Secure EL2 is implemented.     |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_sel2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_sel2">FEAT_SEL2</a> implements the functionality identified by the value `'0001'`.

From Armv8.4, if Secure state and EL2 are implemented, the value `'0000'` is not permitted.

From Armv8.4, if Secure state is not implemented, or if EL2 is not implemented, the only permitted value is `'0000'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64pfr0_el1_fieldset_0_sve">SVE, bits \[35:32\]</span>  
Scalable Vector Extension.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SVE**  | **Meaning**                                                         |
|----------|---------------------------------------------------------------------|
| `'0000'` | SVE architectural state and programmers’ model are not implemented. |
| `'0001'` | SVE architectural state and programmers’ model are implemented.     |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sve" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sve">FEAT_SVE</a> implements the functionality identified by the value `'0001'`.

If implemented, refer to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-98-ID-AA64ZFR0-EL1--SVE-Feature-ID-Register-0?lang=en#reg_aarch64_id_aa64zfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-98-ID-AA64ZFR0-EL1--SVE-Feature-ID-Register-0?lang=en#reg_aarch64_id_aa64zfr0_el1">ID_AA64ZFR0_EL1</a> for information about which SVE instructions are available.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64pfr0_el1_fieldset_0_ras">RAS, bits \[31:28\]</span>  
RAS Extension version.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

<table>
<thead>
<tr class="header">
<th><strong>RAS</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0000'</code></p></td>
<td><p>No RAS Extension.</p></td>
</tr>
<tr class="even">
<td><p><code>'0001'</code></p></td>
<td><p>Support for the Reliability, Availability, and Serviceability Extension is implemented. The ESB instruction and the Error synchronization event are supported.</p></td>
</tr>
<tr class="odd">
<td><p><code>'0010'</code></p></td>
<td><p>As <code>'0001'</code>, and adds support for:</p>
<ul>
<li>If EL3 is implemented, <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_doublefault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_doublefault">FEAT_DoubleFault</a>.</li>
<li>Additional ERXMISC&lt;m&gt;_EL1 System registers.</li>
<li>Additional System registers <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-12-ERXPFGCDN-EL1--Selected-Pseudo-fault-Generation-Countdown-Register?lang=en#reg_aarch64_erxpfgcdn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-12-ERXPFGCDN-EL1--Selected-Pseudo-fault-Generation-Countdown-Register?lang=en#reg_aarch64_erxpfgcdn_el1">ERXPFGCDN_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-13-ERXPFGCTL-EL1--Selected-Pseudo-fault-Generation-Control-Register?lang=en#reg_aarch64_erxpfgctl_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-13-ERXPFGCTL-EL1--Selected-Pseudo-fault-Generation-Control-Register?lang=en#reg_aarch64_erxpfgctl_el1">ERXPFGCTL_EL1</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-14-ERXPFGF-EL1--Selected-Pseudo-fault-Generation-Feature-Register?lang=en#reg_aarch64_erxpfgf_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-14-ERXPFGF-EL1--Selected-Pseudo-fault-Generation-Feature-Register?lang=en#reg_aarch64_erxpfgf_el1">ERXPFGF_EL1</a>, and the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.FIEN and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.FIEN trap controls, to support the optional RAS Common Fault Injection Model Extension.</li>
</ul>
<p>Error records accessed through System registers conform to RAS System Architecture v1.1, which includes simplifications to ERR&lt;n&gt;STATUS and support for the optional RAS Timestamp and RAS Common Fault Injection Model Extensions.</p></td>
</tr>
<tr class="even">
<td><p><code>'0011'</code></p></td>
<td><p>As <code>'0010'</code> and adds support for:</p>
<ul>
<li>The error group status register, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-7-ERXGSR-EL1--Selected-Error-Record-Group-Status-Register?lang=en#reg_aarch64_erxgsr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-7-ERXGSR-EL1--Selected-Error-Record-Group-Status-Register?lang=en#reg_aarch64_erxgsr_el1">ERXGSR_EL1</a>.</li>
<li>The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.TWERR write trap control for error record System registers.</li>
<li>Additional fields in <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx">ESR_ELx</a>.ISS for error exceptions.</li>
</ul>
<p>Error records accessed through System registers conform to either RAS System Architecture v1.1 or RAS System Architecture v2.</p></td>
</tr>
</tbody>
</table>

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_ras" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_ras">FEAT_RAS</a> implements the functionality identified by the value `'0001'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_doublefault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_doublefault">FEAT_DoubleFault</a> implements the functionality identified by the value `'0010'`.

When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-2-ERRIDR-EL1--Error-Record-ID-Register?lang=en#reg_aarch64_erridr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-2-ERRIDR-EL1--Error-Record-ID-Register?lang=en#reg_aarch64_erridr_el1">ERRIDR_EL1</a>.NUM is zero:

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_doublefault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_doublefault">FEAT_DoubleFault</a> is not implemented, then this field is permitted to have the value `'0001'`, regardless of whether <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_rasv1p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_rasv1p1">FEAT_RASv1p1</a> or <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_rasv2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_rasv2">FEAT_RASv2</a> are implemented.
- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_doublefault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_doublefault">FEAT_DoubleFault</a> is implemented, then this field is permitted to have the value `'0010'`, regardless of whether <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_rasv2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_rasv2">FEAT_RASv2</a> is implemented.

When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-2-ERRIDR-EL1--Error-Record-ID-Register?lang=en#reg_aarch64_erridr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-2-ERRIDR-EL1--Error-Record-ID-Register?lang=en#reg_aarch64_erridr_el1">ERRIDR_EL1</a>.NUM is nonzero:

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_rasv1p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_rasv1p1">FEAT_RASv1p1</a> implements the functionality identified by the value `'0010'`.
- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_rasv2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_rasv2">FEAT_RASv2</a> implements the functionality identified by the value `'0011'`.

From Armv8.2, the value `'0000'` is not permitted.

From Armv8.4, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_doublefault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_doublefault">FEAT_DoubleFault</a> is implemented or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-2-ERRIDR-EL1--Error-Record-ID-Register?lang=en#reg_aarch64_erridr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-2-ERRIDR-EL1--Error-Record-ID-Register?lang=en#reg_aarch64_erridr_el1">ERRIDR_EL1</a>.NUM is nonzero, the value `'0001'` is not permitted.

> #### Note
>
> When the value of this field is `'0001'`, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-95-ID-AA64PFR1-EL1--AArch64-Processor-Feature-Register-1?lang=en#reg_aarch64_id_aa64pfr1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-95-ID-AA64PFR1-EL1--AArch64-Processor-Feature-Register-1?lang=en#reg_aarch64_id_aa64pfr1_el1">ID_AA64PFR1_EL1</a>.RAS_frac indicates whether <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_rasv1p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_rasv1p1">FEAT_RASv1p1</a> is implemented.

From Armv8.9, if <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-2-ERRIDR-EL1--Error-Record-ID-Register?lang=en#reg_aarch64_erridr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-2-ERRIDR-EL1--Error-Record-ID-Register?lang=en#reg_aarch64_erridr_el1">ERRIDR_EL1</a>.NUM is nonzero, the value `'0010'` is not permitted.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64pfr0_el1_fieldset_0_gic">GIC, bits \[27:24\]</span>  
System register GIC CPU interface.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **GIC**  | **Meaning**                                                                              |
|----------|------------------------------------------------------------------------------------------|
| `'0000'` | GIC CPU interface System registers not implemented.                                      |
| `'0001'` | System register interface to versions 3.0 and 4.0 of the GIC CPU interface is supported. |
| `'0011'` | System register interface to version 4.1 of the GIC CPU interface is supported.          |

All other values are reserved.

FEAT_GICv3 implements the functionality identified by the value `'0001'`.

FEAT_GICv4p1 implements the functionality identified by the value `'0011'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64pfr0_el1_fieldset_0_advsimd">AdvSIMD, bits \[23:20\]</span>  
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

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64pfr0_el1_fieldset_0_fp">FP, bits \[19:16\]</span>  
Indicates floating-point support.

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

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64pfr0_el1_fieldset_0_el3">EL3, bits \[15:12\]</span>  
EL3 Exception level handling.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **EL3**  | **Meaning**                                             |
|----------|---------------------------------------------------------|
| `'0000'` | EL3 is not implemented.                                 |
| `'0001'` | EL3 can be executed in AArch64 state only.              |
| `'0010'` | EL3 can be executed in either AArch64 or AArch32 state. |

All other values are reserved.

The value `'0010'` is not permitted in Armv9-A implementations.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64pfr0_el1_fieldset_0_el2">EL2, bits \[11:8\]</span>  
EL2 Exception level handling.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **EL2**  | **Meaning**                                             |
|----------|---------------------------------------------------------|
| `'0000'` | EL2 is not implemented.                                 |
| `'0001'` | EL2 can be executed in AArch64 state only.              |
| `'0010'` | EL2 can be executed in either AArch64 or AArch32 state. |

All other values are reserved.

The value `'0010'` is not permitted in Armv9-A implementations.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64pfr0_el1_fieldset_0_el1">EL1, bits \[7:4\]</span>  
EL1 Exception level handling.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **EL1**  | **Meaning**                                             |
|----------|---------------------------------------------------------|
| `'0001'` | EL1 can be executed in AArch64 state only.              |
| `'0010'` | EL1 can be executed in either AArch64 or AArch32 state. |

All other values are reserved.

The value `'0010'` is not permitted in Armv9-A implementations.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64pfr0_el1_fieldset_0_el0">EL0, bits \[3:0\]</span>  
EL0 Exception level handling.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **EL0**  | **Meaning**                                             |
|----------|---------------------------------------------------------|
| `'0001'` | EL0 can be executed in AArch64 state only.              |
| `'0010'` | EL0 can be executed in either AArch64 or AArch32 state. |

All other values are reserved.

Access to this field is RO.

###### Accessing ID_AA64PFR0_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, ID_AA64PFR0_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0000'` | `'0100'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        UnimplementedIDRegister();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if IsFeatureImplemented(FEAT_IDST) then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TID3 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadID_AA64PFR0_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadID_AA64PFR0_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadID_AA64PFR0_EL1();
    end;
