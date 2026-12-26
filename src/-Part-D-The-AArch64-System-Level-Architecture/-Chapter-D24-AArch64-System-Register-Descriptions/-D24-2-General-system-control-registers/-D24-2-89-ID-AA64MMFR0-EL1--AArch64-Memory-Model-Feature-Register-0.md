##### ​D24.2.89 ID_AA64MMFR0_EL1, AArch64 Memory
Model Feature Register 0

##### D24.2.89 ID_AA64MMFR0_EL1, AArch64 Memory Model Feature Register 0

The ID_AA64MMFR0_EL1 characteristics are:

Purpose  
Provides information about the implemented memory model and memory management support in AArch64 state.

For general information about the interpretation of the ID registers, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi">‘Principles of the ID scheme for fields in ID registers’</a>.

<!-- -->

Configuration  
This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ID_AA64MMFR0_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
ID_AA64MMFR0_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_id_aa64mmfr0_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a1ae?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a1ae" />

</div>

<span id="field_aarch64_id_aa64mmfr0_el1_fieldset_0_ecv">ECV, bits \[63:60\]</span>  
Indicates presence of Enhanced Counter Virtualization.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **ECV**  | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'` | Enhanced Counter Virtualization is not implemented.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| `'0001'` | Enhanced Counter Virtualization is implemented. Supports <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-2-CNTHCTL-EL2--Counter-timer-Hypervisor-Control-Register?lang=en#reg_aarch64_cnthctl_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-2-CNTHCTL-EL2--Counter-timer-Hypervisor-Control-Register?lang=en#reg_aarch64_cnthctl_el2">CNTHCTL_EL2</a>.{EL1TVT, EL1TVCT, EL1NVPCT, EL1NVVCT, EVNTIS}, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-15-CNTKCTL-EL1--Counter-timer-Kernel-Control-Register?lang=en#reg_aarch64_cntkctl_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-15-CNTKCTL-EL1--Counter-timer-Kernel-Control-Register?lang=en#reg_aarch64_cntkctl_el1">CNTKCTL_EL1</a>.EVNTIS, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-20-CNTPCTSS-EL0--Counter-timer-Self-Synchronized-Physical-Count-Register?lang=en#reg_aarch64_cntpctss_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-20-CNTPCTSS-EL0--Counter-timer-Self-Synchronized-Physical-Count-Register?lang=en#reg_aarch64_cntpctss_el0">CNTPCTSS_EL0</a> counter views, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-29-CNTVCTSS-EL0--Counter-timer-Self-Synchronized-Virtual-Count-Register?lang=en#reg_aarch64_cntvctss_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-29-CNTVCTSS-EL0--Counter-timer-Self-Synchronized-Virtual-Count-Register?lang=en#reg_aarch64_cntvctss_el0">CNTVCTSS_EL0</a> counter views. Extends the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-8-PMSCR-EL1--Statistical-Profiling-Control-Register--EL1-?lang=en#reg_aarch64_pmscr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-8-PMSCR-EL1--Statistical-Profiling-Control-Register--EL1-?lang=en#reg_aarch64_pmscr_el1">PMSCR_EL1</a>.PCT, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-9-PMSCR-EL2--Statistical-Profiling-Control-Register--EL2-?lang=en#reg_aarch64_pmscr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-9-PMSCR-EL2--Statistical-Profiling-Control-Register--EL2-?lang=en#reg_aarch64_pmscr_el2">PMSCR_EL2</a>.PCT, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-73-TRFCR-EL1--Trace-Filter-Control-Register--EL1-?lang=en#reg_aarch64_trfcr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-73-TRFCR-EL1--Trace-Filter-Control-Register--EL1-?lang=en#reg_aarch64_trfcr_el1">TRFCR_EL1</a>.TS, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-74-TRFCR-EL2--Trace-Filter-Control-Register--EL2-?lang=en#reg_aarch64_trfcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-74-TRFCR-EL2--Trace-Filter-Control-Register--EL2-?lang=en#reg_aarch64_trfcr_el2">TRFCR_EL2</a>.TS fields. |
| `'0010'` | As `'0001'`, and the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-21-CNTPOFF-EL2--Counter-timer-Physical-Offset-Register?lang=en#reg_aarch64_cntpoff_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-21-CNTPOFF-EL2--Counter-timer-Physical-Offset-Register?lang=en#reg_aarch64_cntpoff_el2">CNTPOFF_EL2</a> register and the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-2-CNTHCTL-EL2--Counter-timer-Hypervisor-Control-Register?lang=en#reg_aarch64_cnthctl_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-2-CNTHCTL-EL2--Counter-timer-Hypervisor-Control-Register?lang=en#reg_aarch64_cnthctl_el2">CNTHCTL_EL2</a>.ECV and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.ECVEn fields are implemented.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_ecv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_ecv">FEAT_ECV</a> implements the functionality identified by the value `'0001'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_ecv_poff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_ecv_poff">FEAT_ECV_POFF</a> implements the functionality identified by the value `'0010'`.

From Armv8.6, the value `'0000'` is not permitted.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64mmfr0_el1_fieldset_0_fgt">FGT, bits \[59:56\]</span>  
Indicates presence of the Fine-Grained Trap controls.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

<table>
<thead>
<tr class="header">
<th><strong>FGT</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0000'</code></p></td>
<td><p>Fine-grained trap controls are not implemented.</p></td>
</tr>
<tr class="even">
<td><p><code>'0001'</code></p></td>
<td><p>Fine-grained trap controls are implemented. Supports:</p>
<ul>
<li>If EL2 is implemented, the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-60-HAFGRTR-EL2--Hypervisor-Activity-Monitors-Fine-Grained-Read-Trap-Register?lang=en#reg_aarch64_hafgrtr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-60-HAFGRTR-EL2--Hypervisor-Activity-Monitors-Fine-Grained-Read-Trap-Register?lang=en#reg_aarch64_hafgrtr_el2">HAFGRTR_EL2</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-68-HDFGRTR-EL2--Hypervisor-Debug-Fine-Grained-Read-Trap-Register?lang=en#reg_aarch64_hdfgrtr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-68-HDFGRTR-EL2--Hypervisor-Debug-Fine-Grained-Read-Trap-Register?lang=en#reg_aarch64_hdfgrtr_el2">HDFGRTR_EL2</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-70-HDFGWTR-EL2--Hypervisor-Debug-Fine-Grained-Write-Trap-Register?lang=en#reg_aarch64_hdfgwtr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-70-HDFGWTR-EL2--Hypervisor-Debug-Fine-Grained-Write-Trap-Register?lang=en#reg_aarch64_hdfgwtr_el2">HDFGWTR_EL2</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-74-HFGRTR-EL2--Hypervisor-Fine-Grained-Read-Trap-Register?lang=en#reg_aarch64_hfgrtr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-74-HFGRTR-EL2--Hypervisor-Fine-Grained-Read-Trap-Register?lang=en#reg_aarch64_hfgrtr_el2">HFGRTR_EL2</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-72-HFGITR-EL2--Hypervisor-Fine-Grained-Instruction-Trap-Register?lang=en#reg_aarch64_hfgitr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-72-HFGITR-EL2--Hypervisor-Fine-Grained-Instruction-Trap-Register?lang=en#reg_aarch64_hfgitr_el2">HFGITR_EL2</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-76-HFGWTR-EL2--Hypervisor-Fine-Grained-Write-Trap-Register?lang=en#reg_aarch64_hfgwtr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-76-HFGWTR-EL2--Hypervisor-Fine-Grained-Write-Trap-Register?lang=en#reg_aarch64_hfgwtr_el2">HFGWTR_EL2</a> registers, and their associated traps.</li>
<li>If EL2 is implemented, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-17-MDCR-EL2--Monitor-Debug-Configuration-Register--EL2-?lang=en#reg_aarch64_mdcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-17-MDCR-EL2--Monitor-Debug-Configuration-Register--EL2-?lang=en#reg_aarch64_mdcr_el2">MDCR_EL2</a>.TDCC.</li>
<li>If EL3 is implemented, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-18-MDCR-EL3--Monitor-Debug-Configuration-Register--EL3-?lang=en#reg_aarch64_mdcr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-18-MDCR-EL3--Monitor-Debug-Configuration-Register--EL3-?lang=en#reg_aarch64_mdcr_el3">MDCR_EL3</a>.TDCC.</li>
<li>If both EL2 and EL3 are implemented, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.FGTEn.</li>
</ul></td>
</tr>
<tr class="odd">
<td><p><code>'0010'</code></p></td>
<td><p>As <code>'0001'</code>, and also includes support for:</p>
<ul>
<li>If EL2 is implemented, the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-67-HDFGRTR2-EL2--Hypervisor-Debug-Fine-Grained-Read-Trap-Register-2?lang=en#reg_aarch64_hdfgrtr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-67-HDFGRTR2-EL2--Hypervisor-Debug-Fine-Grained-Read-Trap-Register-2?lang=en#reg_aarch64_hdfgrtr2_el2">HDFGRTR2_EL2</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-69-HDFGWTR2-EL2--Hypervisor-Debug-Fine-Grained-Write-Trap-Register-2?lang=en#reg_aarch64_hdfgwtr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-69-HDFGWTR2-EL2--Hypervisor-Debug-Fine-Grained-Write-Trap-Register-2?lang=en#reg_aarch64_hdfgwtr2_el2">HDFGWTR2_EL2</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-71-HFGITR2-EL2--Hypervisor-Fine-Grained-Instruction-Trap-Register-2?lang=en#reg_aarch64_hfgitr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-71-HFGITR2-EL2--Hypervisor-Fine-Grained-Instruction-Trap-Register-2?lang=en#reg_aarch64_hfgitr2_el2">HFGITR2_EL2</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-73-HFGRTR2-EL2--Hypervisor-Fine-Grained-Read-Trap-Register-2?lang=en#reg_aarch64_hfgrtr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-73-HFGRTR2-EL2--Hypervisor-Fine-Grained-Read-Trap-Register-2?lang=en#reg_aarch64_hfgrtr2_el2">HFGRTR2_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-75-HFGWTR2-EL2--Hypervisor-Fine-Grained-Write-Trap-Register-2?lang=en#reg_aarch64_hfgwtr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-75-HFGWTR2-EL2--Hypervisor-Fine-Grained-Write-Trap-Register-2?lang=en#reg_aarch64_hfgwtr2_el2">HFGWTR2_EL2</a> registers, and their associated traps.</li>
<li>If both EL2 and EL3 are implemented, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.FGTEn2.</li>
</ul></td>
</tr>
</tbody>
</table>

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_fgt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_fgt">FEAT_FGT</a> implements the functionality identified by the value `'0001'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_fgt2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_fgt2">FEAT_FGT2</a> implements the functionality identified by the value `'0010'`.

From Armv8.6, the value `'0000'` is not permitted.

From Armv8.9, the value `'0001'` is not permitted.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64mmfr0_el1_fieldset_0_reserved">Bits \[55:48\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_id_aa64mmfr0_el1_fieldset_0_exs">ExS, bits \[47:44\]</span>  
Indicates support for disabling context synchronizing exception entry and exit.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **ExS**  | **Meaning**                                                         |
|----------|---------------------------------------------------------------------|
| `'0000'` | All exception entries and exits are context synchronization events. |
| `'0001'` | Non-context synchronizing exception entry and exit are supported.   |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_exs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_exs">FEAT_ExS</a> implements the functionality identified by the value `'0001'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64mmfr0_el1_fieldset_0_tgran4_2">TGran4_2, bits \[43:40\]</span>  
Indicates support for 4KB memory granule size at stage 2.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **TGran4_2** | **Meaning**                                                                                      | **Applies when**              |
|--------------|--------------------------------------------------------------------------------------------------|-------------------------------|
| `'0000'`     | Support for 4KB granule at stage 2 is identified in the ID_AA64MMFR0_EL1.TGran4 field.           |                               |
| `'0001'`     | 4KB granule not supported at stage 2.                                                            |                               |
| `'0010'`     | 4KB granule supported at stage 2.                                                                |                               |
| `'0011'`     | 4KB granule at stage 2 supports 52-bit input addresses and can describe 52-bit output addresses. | When FEAT_LPA2 is implemented |

All other values are reserved.

The value of `'0010'` is not permitted if any of the following apply:

- ID_AA64MMFR0_EL1.TGran4 is `'0001'`.
- ID_AA64MMFR0_EL1.TGran16 is `'0010'`.
- ID_AA64MMFR0_EL1.TGran16_2 is `'0011'`.

The value of `'0011'` is not permitted if any of the following apply:

- ID_AA64MMFR0_EL1.TGran4 is `'0000'`.
- ID_AA64MMFR0_EL1.TGran16 is `'0001'`.
- ID_AA64MMFR0_EL1.TGran16_2 is `'0010'`.

If EL2 is not implemented, this field is `'0000'`. Otherwise, the value `'0000'` is deprecated.

> #### Note
>
> This field does not follow the standard ID scheme. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babjbifai1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babjbifai1">Alternative ID scheme used for ID_AA64MMFR0_EL1 stage 2 granule sizes</a> for more information.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64mmfr0_el1_fieldset_0_tgran64_2">TGran64_2, bits \[39:36\]</span>  
Indicates support for 64KB memory granule size at stage 2.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **TGran64_2** | **Meaning**                                                                              |
|---------------|------------------------------------------------------------------------------------------|
| `'0000'`      | Support for 64KB granule at stage 2 is identified in the ID_AA64MMFR0_EL1.TGran64 field. |
| `'0001'`      | 64KB granule not supported at stage 2.                                                   |
| `'0010'`      | 64KB granule supported at stage 2.                                                       |

All other values are reserved.

If EL2 is not implemented, this field is `'0000'`. Otherwise, the value `'0000'` is deprecated.

> #### Note
>
> This field does not follow the standard ID scheme. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babjbifai1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babjbifai1">Alternative ID scheme used for ID_AA64MMFR0_EL1 stage 2 granule sizes</a> for more information.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64mmfr0_el1_fieldset_0_tgran16_2">TGran16_2, bits \[35:32\]</span>  
Indicates support for 16KB memory granule size at stage 2.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **TGran16_2** | **Meaning**                                                                                       | **Applies when**              |
|---------------|---------------------------------------------------------------------------------------------------|-------------------------------|
| `'0000'`      | Support for 16KB granule at stage 2 is identified in the ID_AA64MMFR0_EL1.TGran16 field.          |                               |
| `'0001'`      | 16KB granule not supported at stage 2.                                                            |                               |
| `'0010'`      | 16KB granule supported at stage 2.                                                                |                               |
| `'0011'`      | 16KB granule at stage 2 supports 52-bit input addresses and can describe 52-bit output addresses. | When FEAT_LPA2 is implemented |

All other values are reserved.

The value of `'0010'` is not permitted if any of the following apply:

- ID_AA64MMFR0_EL1.TGran4 is `'0001'`.
- ID_AA64MMFR0_EL1.TGran4_2 is `'0011'`.
- ID_AA64MMFR0_EL1.TGran16 is `'0010'`.

The value of `'0011'` is not permitted if any of the following apply:

- ID_AA64MMFR0_EL1.TGran4 is `'0000'`.
- ID_AA64MMFR0_EL1.TGran4_2 is `'0010'`.
- ID_AA64MMFR0_EL1.TGran16 is `'0001'`.

If EL2 is not implemented, this field is `'0000'`. Otherwise, the value `'0000'` is deprecated.

> #### Note
>
> This field does not follow the standard ID scheme. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babjbifai1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babjbifai1">Alternative ID scheme used for ID_AA64MMFR0_EL1 stage 2 granule sizes</a> for more information.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64mmfr0_el1_fieldset_0_tgran4">TGran4, bits \[31:28\]</span>  
Indicates support for 4KB memory translation granule size.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **TGran4** | **Meaning**                                                                           | **Applies when**              |
|------------|---------------------------------------------------------------------------------------|-------------------------------|
| `'0000'`   | 4KB granule supported.                                                                |                               |
| `'0001'`   | 4KB granule supports 52-bit input addresses and can describe 52-bit output addresses. | When FEAT_LPA2 is implemented |
| `'1111'`   | 4KB granule not supported.                                                            |                               |

All other values are reserved.

The value of `'0000'` is not permitted if any of the following apply:

- ID_AA64MMFR0_EL1.TGran4_2 is `'0011'`.
- ID_AA64MMFR0_EL1.TGran16 is `'0010'`.
- ID_AA64MMFR0_EL1.TGran16_2 is `'0011'`.

The value of `'0001'` is not permitted if any of the following apply:

- ID_AA64MMFR0_EL1.TGran4_2 is `'0010'`.
- ID_AA64MMFR0_EL1.TGran16 is `'0001'`.
- ID_AA64MMFR0_EL1.TGran16_2 is `'0010'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64mmfr0_el1_fieldset_0_tgran64">TGran64, bits \[27:24\]</span>  
Indicates support for 64KB memory translation granule size.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **TGran64** | **Meaning**                 |
|-------------|-----------------------------|
| `'0000'`    | 64KB granule supported.     |
| `'1111'`    | 64KB granule not supported. |

All other values are reserved.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64mmfr0_el1_fieldset_0_tgran16">TGran16, bits \[23:20\]</span>  
Indicates support for 16KB memory translation granule size.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **TGran16** | **Meaning**                                                                            | **Applies when**              |
|-------------|----------------------------------------------------------------------------------------|-------------------------------|
| `'0000'`    | 16KB granule not supported.                                                            |                               |
| `'0001'`    | 16KB granule supported.                                                                |                               |
| `'0010'`    | 16KB granule supports 52-bit input addresses and can describe 52-bit output addresses. | When FEAT_LPA2 is implemented |

All other values are reserved.

The value of `'0001'` is not permitted if any of the following apply:

- ID_AA64MMFR0_EL1.TGran4 is `'0001'`.
- ID_AA64MMFR0_EL1.TGran4_2 is `'0011'`.
- ID_AA64MMFR0_EL1.TGran16_2 is `'0011'`.

The value of `'0010'` is not permitted if any of the following apply:

- ID_AA64MMFR0_EL1.TGran4 is `'0000'`.
- ID_AA64MMFR0_EL1.TGran4_2 is `'0010'`.
- ID_AA64MMFR0_EL1.TGran16_2 is `'0010'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64mmfr0_el1_fieldset_0_bigendel0">BigEndEL0, bits \[19:16\]</span>  
Indicates support for mixed-endian at EL0 only.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **BigEndEL0** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
|---------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`      | No mixed-endian support at EL0. The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-181-SCTLR-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-181-SCTLR-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr_el1">SCTLR_EL1</a>.E0E bit has a fixed value. |
| `'0001'`      | Mixed-endian support at EL0. The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-181-SCTLR-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-181-SCTLR-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr_el1">SCTLR_EL1</a>.E0E bit can be configured.    |

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_mixedendel0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_mixedendel0">FEAT_MixedEndEL0</a> implements the functionality identified by the value `'0001'`.

All other values are reserved.

This field is invalid and is <span class="small">RES0</span> if ID_AA64MMFR0_EL1.BigEnd is not `'0000'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64mmfr0_el1_fieldset_0_snsmem">SNSMem, bits \[15:12\]</span>  
Indicates support for a distinction between Secure and Non-secure Memory.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SNSMem** | **Meaning**                                                          |
|------------|----------------------------------------------------------------------|
| `'0000'`   | Does not support a distinction between Secure and Non-secure Memory. |
| `'0001'`   | Does support a distinction between Secure and Non-secure Memory.     |

> #### Note
>
> If EL3 is implemented, the value `'0000'` is not permitted.

All other values are reserved.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64mmfr0_el1_fieldset_0_bigend">BigEnd, bits \[11:8\]</span>  
Indicates support for mixed-endian configuration.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **BigEnd** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
|------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`   | No mixed-endian support. The <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.EE bits have a fixed value. See the BigEndEL0 field, bits\[19:16\], for whether EL0 supports mixed-endian.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `'0001'`   | Mixed-endian support. The <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.EE and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-181-SCTLR-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-181-SCTLR-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr_el1">SCTLR_EL1</a>.E0E bits can be configured. |

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_mixedend" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_mixedend">FEAT_MixedEnd</a> implements the functionality identified by the value `'0001'`.

If this field is `'0001'`, <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_mixedendel0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_mixedendel0">FEAT_MixedEndEL0</a> is also implemented.

All other values are reserved.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64mmfr0_el1_fieldset_0_asidbits">ASIDBits, bits \[7:4\]</span>  
Number of ASID bits.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **ASIDBits** | **Meaning** | **Applies when**                |
|--------------|-------------|---------------------------------|
| `'0000'`     | 8 bits.     |                                 |
| `'0010'`     | 16 bits.    | When FEAT_ASID16 is implemented |

All other values are reserved.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64mmfr0_el1_fieldset_0_parange">PARange, bits \[3:0\]</span>  
Physical Address range supported.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **PARange** | **Meaning**     | **Applies when**              |
|-------------|-----------------|-------------------------------|
| `'0000'`    | 32 bits, 4GB.   |                               |
| `'0001'`    | 36 bits, 64GB.  |                               |
| `'0010'`    | 40 bits, 1TB.   |                               |
| `'0011'`    | 42 bits, 4TB.   |                               |
| `'0100'`    | 44 bits, 16TB.  |                               |
| `'0101'`    | 48 bits, 256TB. |                               |
| `'0110'`    | 52 bits, 4PB.   | When FEAT_LPA is implemented  |
| `'0111'`    | 56 bits, 64PB.  | When FEAT_D128 is implemented |

All other values are reserved.

Access to this field is RO.

###### Accessing ID_AA64MMFR0_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, ID_AA64MMFR0_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0000'` | `'0111'` | `'000'` |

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
            X{64}(t) = DirectReadID_AA64MMFR0_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadID_AA64MMFR0_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadID_AA64MMFR0_EL1();
    end;
