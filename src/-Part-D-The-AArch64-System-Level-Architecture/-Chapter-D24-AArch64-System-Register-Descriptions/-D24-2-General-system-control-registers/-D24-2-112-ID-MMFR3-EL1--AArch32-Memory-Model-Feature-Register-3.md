##### ​D24.2.112
ID_MMFR3_EL1, AArch32 Memory Model Feature Register 3

##### D24.2.112 ID_MMFR3_EL1, AArch32 Memory Model Feature Register 3

The ID_MMFR3_EL1 characteristics are:

Purpose  
Provides information about the implemented memory model and memory management support in AArch32 state.

For general information about the interpretation of the ID registers see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi">‘Principles of the ID scheme for fields in ID registers’</a>.

<!-- -->

Configuration  
AArch64 System register ID_MMFR3_EL1 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-96-ID-MMFR3--Memory-Model-Feature-Register-3?lang=en#reg_aarch32_id_mmfr3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-96-ID-MMFR3--Memory-Model-Feature-Register-3?lang=en#reg_aarch32_id_mmfr3">ID_MMFR3[31:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ID_MMFR3_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
ID_MMFR3_EL1 is a 64-bit register.

###### Field descriptions

<span id="fieldset_aarch64_id_mmfr3_el1_fieldset_0">When FEAT_AA32 is implemented:</span>  
<div id="aarch64_id_mmfr3_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b26e?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b26e" />

</div>

<span id="field_aarch64_id_mmfr3_el1_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_id_mmfr3_el1_fieldset_0_supersec">Supersec, bits \[31:28\]</span>  
Supersections. On a VMSA implementation, indicates whether Supersections are supported.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **Supersec** | **Meaning**                  |
|--------------|------------------------------|
| `'0000'`     | Supersections supported.     |
| `'1111'`     | Supersections not supported. |

All other values are reserved.

In Armv8-A, the permitted values are `'0000'` and `'1111'`.

Access to this field is RO.

<span id="field_aarch64_id_mmfr3_el1_fieldset_0_cmemsz">CMemSz, bits \[27:24\]</span>  
Cached Memory Size. Indicates the physical memory size supported by the caches.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **CMemSz** | **Meaning**                                                              |
|------------|--------------------------------------------------------------------------|
| `'0000'`   | 4GB, corresponding to a 32-bit physical address range.                   |
| `'0001'`   | 64GB, corresponding to a 36-bit physical address range.                  |
| `'0010'`   | 1TB or more, corresponding to a 40-bit or larger physical address range. |

All other values are reserved.

In Armv8-A, the permitted values are `'0000'`, `'0001'`, and `'0010'`.

Access to this field is RO.

<span id="field_aarch64_id_mmfr3_el1_fieldset_0_cohwalk">CohWalk, bits \[23:20\]</span>  
Coherent Walk. Indicates whether Translation table updates require a clean to the Point of Unification.:

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **CohWalk** | **Meaning**                                                                                                                                      |
|-------------|--------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`    | Updates to the translation tables require a clean to the Point of Unification to ensure visibility by subsequent translation table walks.        |
| `'0001'`    | Updates to the translation tables do not require a clean to the Point of Unification to ensure visibility by subsequent translation table walks. |

All other values are reserved.

In Armv8-A, the only permitted value is `'0001'`.

Access to this field is RO.

<span id="field_aarch64_id_mmfr3_el1_fieldset_0_pan">PAN, bits \[19:16\]</span>  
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

<span id="field_aarch64_id_mmfr3_el1_fieldset_0_maintbcst">MaintBcst, bits \[15:12\]</span>  
Maintenance Broadcast. Indicates whether Cache, TLB, and branch predictor operations are broadcast.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **MaintBcst** | **Meaning**                                                                                                                                                          |
|---------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`      | Cache, TLB, and branch predictor operations only affect local structures.                                                                                            |
| `'0001'`      | Cache and branch predictor operations affect structures according to shareability and defined behavior of instructions. TLB operations only affect local structures. |
| `'0010'`      | Cache, TLB, and branch predictor operations affect structures according to shareability and defined behavior of instructions.                                        |

All other values are reserved.

In Armv8-A, the only permitted value is `'0010'`.

Access to this field is RO.

<span id="field_aarch64_id_mmfr3_el1_fieldset_0_bpmaint">BPMaint, bits \[11:8\]</span>  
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

In Armv8-A, the only permitted value is `'0010'`.

Access to this field is RO.

<span id="field_aarch64_id_mmfr3_el1_fieldset_0_cmaintsw">CMaintSW, bits \[7:4\]</span>  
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

In Armv8-A, the only permitted value is `'0001'`.

In a unified cache implementation, the data cache maintenance operations apply to the unified caches.

Access to this field is RO.

<span id="field_aarch64_id_mmfr3_el1_fieldset_0_cmaintva">CMaintVA, bits \[3:0\]</span>  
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

In Armv8-A, the only permitted value is `'0001'`.

In a unified cache implementation, data cache maintenance operations apply to the unified caches, and the instruction cache maintenance instructions are not implemented.

Access to this field is RO.

<!-- -->

<span id="fieldset_aarch64_id_mmfr3_el1_fieldset_1">Otherwise:</span>  
<div id="aarch64_id_mmfr3_el1_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ae4c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ae4c" />

</div>

<span id="field_aarch64_id_mmfr3_el1_fieldset_1_reserved">Bits \[63:0\]</span>  
Reserved, <span class="small">UNKNOWN</span>.

###### Accessing ID_MMFR3_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, ID_MMFR3_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0000'` | `'0001'` | `'111'` |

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
            X{64}(t) = DirectReadID_MMFR3_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadID_MMFR3_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadID_MMFR3_EL1();
    end;
