##### ​G8.2.96
ID_MMFR3, Memory Model Feature Register 3

##### G8.2.96 ID_MMFR3, Memory Model Feature Register 3

The ID_MMFR3 characteristics are:

Purpose  
Provides information about the implemented memory model and memory management support in AArch32 state.

For general information about the interpretation of the ID registers see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#chdidagf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#chdidagf">‘Principles of the ID scheme for fields in ID registers’</a>.

<!-- -->

Configuration  
AArch32 System register ID_MMFR3 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-112-ID-MMFR3-EL1--AArch32-Memory-Model-Feature-Register-3?lang=en#reg_aarch64_id_mmfr3_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-112-ID-MMFR3-EL1--AArch32-Memory-Model-Feature-Register-3?lang=en#reg_aarch64_id_mmfr3_el1">ID_MMFR3_EL1[31:0]</a>.

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to ID_MMFR3 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
ID_MMFR3 is a 32-bit register.

###### Field descriptions

<div id="aarch32_id_mmfr3_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89fbc?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89fbc" />

</div>

<span id="field_aarch32_id_mmfr3_fieldset_0_supersec">Supersec, bits \[31:28\]</span>  
Supersections. On a VMSA implementation, indicates whether Supersections are supported.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **Supersec** | **Meaning**                  |
|--------------|------------------------------|
| `'0000'`     | Supersections supported.     |
| `'1111'`     | Supersections not supported. |

All other values are reserved.

In Armv8, the permitted values are `'0000'` and `'1111'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_mmfr3_fieldset_0_cmemsz">CMemSz, bits \[27:24\]</span>  
Cached Memory Size. Indicates the physical memory size supported by the caches.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **CMemSz** | **Meaning**                                                              |
|------------|--------------------------------------------------------------------------|
| `'0000'`   | 4GB, corresponding to a 32-bit physical address range.                   |
| `'0001'`   | 64GB, corresponding to a 36-bit physical address range.                  |
| `'0010'`   | 1TB or more, corresponding to a 40-bit or larger physical address range. |

All other values are reserved.

In Armv8, the permitted values are `'0000'`, `'0001'`, and `'0010'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_mmfr3_fieldset_0_cohwalk">CohWalk, bits \[23:20\]</span>  
Coherent Walk. Indicates whether Translation table updates require a clean to the Point of Unification.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **CohWalk** | **Meaning**                                                                                                                                      |
|-------------|--------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`    | Updates to the translation tables require a clean to the Point of Unification to ensure visibility by subsequent translation table walks.        |
| `'0001'`    | Updates to the translation tables do not require a clean to the Point of Unification to ensure visibility by subsequent translation table walks. |

All other values are reserved.

In Armv8, the only permitted value is `'0001'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_mmfr3_fieldset_0_pan">PAN, bits \[19:16\]</span>  
Privileged Access Never. Indicates support for the PAN bit in <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-34-CPSR--Current-Program-Status-Register?lang=en#reg_aarch32_cpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-34-CPSR--Current-Program-Status-Register?lang=en#reg_aarch32_cpsr">CPSR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-128-SPSR--Saved-Program-Status-Register?lang=en#reg_aarch32_spsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-128-SPSR--Saved-Program-Status-Register?lang=en#reg_aarch32_spsr">SPSR</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-30-DSPSR--Debug-Saved-Program-Status-Register?lang=en#reg_aarch32_dspsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-30-DSPSR--Debug-Saved-Program-Status-Register?lang=en#reg_aarch32_dspsr">DSPSR</a> in AArch32 state.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **PAN**  | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'` | PAN not supported.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| `'0001'` | PAN supported.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| `'0010'` | PAN supported and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-14-ATS1CPRP--Address-Translate-Stage-1-Current-state-PL1-Read-PAN?lang=en#reg_aarch32_ats1cprp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-14-ATS1CPRP--Address-Translate-Stage-1-Current-state-PL1-Read-PAN?lang=en#reg_aarch32_ats1cprp">ATS1CPRP</a> and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-16-ATS1CPWP--Address-Translate-Stage-1-Current-state-PL1-Write-PAN?lang=en#reg_aarch32_ats1cpwp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-16-ATS1CPWP--Address-Translate-Stage-1-Current-state-PL1-Write-PAN?lang=en#reg_aarch32_ats1cpwp">ATS1CPWP</a> instructions supported. |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_pan" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_pan">FEAT_PAN</a> implements the functionality identified by the value `'0001'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_pan2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_pan2">FEAT_PAN2</a> implements the functionality added by the value `'0010'`.

From Armv8.1, the value `'0000'` is not permitted.

From Armv8.2, the value `'0001'` is not permitted.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_mmfr3_fieldset_0_maintbcst">MaintBcst, bits \[15:12\]</span>  
Maintenance Broadcast. Indicates whether Cache, TLB, and branch predictor operations are broadcast.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **MaintBcst** | **Meaning**                                                                                                                                                          |
|---------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`      | Cache, TLB, and branch predictor operations only affect local structures.                                                                                            |
| `'0001'`      | Cache and branch predictor operations affect structures according to shareability and defined behavior of instructions. TLB operations only affect local structures. |
| `'0010'`      | Cache, TLB, and branch predictor operations affect structures according to shareability and defined behavior of instructions.                                        |

All other values are reserved.

In Armv8, the only permitted value is `'0010'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_mmfr3_fieldset_0_bpmaint">BPMaint, bits \[11:8\]</span>  
Branch Predictor Maintenance. Indicates the supported branch predictor maintenance operations in an implementation with hierarchical cache maintenance operations.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

<table>
<thead>
<tr class="header">
<th><strong>BPMaint</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0000'</code></p></td>
<td><p>None supported.</p></td>
</tr>
<tr class="even">
<td><p><code>'0001'</code></p></td>
<td><p>Supported branch predictor maintenance operations are:</p>
<ul>
<li>Invalidate all branch predictors.</li>
</ul></td>
</tr>
<tr class="odd">
<td><p><code>'0010'</code></p></td>
<td><p>As for <code>'0001'</code>, and adds:</p>
<ul>
<li>Invalidate branch predictors by VA.</li>
</ul></td>
</tr>
</tbody>
</table>

All other values are reserved.

In Armv8, the only permitted value is `'0010'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_mmfr3_fieldset_0_cmaintsw">CMaintSW, bits \[7:4\]</span>  
Cache Maintenance by Set/Way. Indicates the supported cache maintenance operations by set/way, in an implementation with hierarchical caches.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

<table>
<thead>
<tr class="header">
<th><strong>CMaintSW</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0000'</code></p></td>
<td><p>None supported.</p></td>
</tr>
<tr class="even">
<td><p><code>'0001'</code></p></td>
<td><p>Supported hierarchical cache maintenance instructions by set/way are:</p>
<ul>
<li>Invalidate data cache by set/way.</li>
<li>Clean data cache by set/way.</li>
<li>Clean and invalidate data cache by set/way.</li>
</ul></td>
</tr>
</tbody>
</table>

All other values are reserved.

In Armv8, the only permitted value is `'0001'`.

In a unified cache implementation, the data cache maintenance operations apply to the unified caches.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_mmfr3_fieldset_0_cmaintva">CMaintVA, bits \[3:0\]</span>  
Cache Maintenance by Virtual Address. Indicates the supported cache maintenance operations by VA, in an implementation with hierarchical caches.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

<table>
<thead>
<tr class="header">
<th><strong>CMaintVA</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0000'</code></p></td>
<td><p>None supported.</p></td>
</tr>
<tr class="even">
<td><p><code>'0001'</code></p></td>
<td><p>Supported hierarchical cache maintenance operations by VA are:</p>
<ul>
<li>Invalidate data cache by VA.</li>
<li>Clean data cache by VA.</li>
<li>Clean and invalidate data cache by VA.</li>
<li>Invalidate instruction cache by VA.</li>
<li>Invalidate all instruction cache entries.</li>
</ul></td>
</tr>
</tbody>
</table>

All other values are reserved.

In Armv8, the only permitted value is `'0001'`.

In a unified cache implementation, data cache maintenance operations apply to the unified caches, and the instruction cache maintenance instructions are not implemented.

Access to this field is RO.

###### Accessing ID_MMFR3

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0000'` | `'0001'` | `'111'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T0 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T0 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TID3 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TID3 == '1' then
            AArch32_TakeHypTrapException(0x03);
        else
            R(t) = DirectReadID_MMFR3();
        end;
    elsif PSTATE.EL == EL2 then
        R(t) = DirectReadID_MMFR3();
    elsif PSTATE.EL == EL3 then
        R(t) = DirectReadID_MMFR3();
    end;
