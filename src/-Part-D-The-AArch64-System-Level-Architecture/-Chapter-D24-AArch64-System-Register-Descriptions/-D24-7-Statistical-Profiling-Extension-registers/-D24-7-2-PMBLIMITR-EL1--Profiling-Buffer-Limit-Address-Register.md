##### ​D24.7.2
PMBLIMITR_EL1, Profiling Buffer Limit Address Register

##### D24.7.2 PMBLIMITR_EL1, Profiling Buffer Limit Address Register

The PMBLIMITR_EL1 characteristics are:

Purpose  
Defines the upper limit for the profiling buffer, and enables the profiling buffer

<!-- -->

Configuration  
This register is present only when FEAT_SPE is implemented. Otherwise, direct accesses to PMBLIMITR_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
PMBLIMITR_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_pmblimitr_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8abd7?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8abd7" />

</div>

<span id="field_aarch64_pmblimitr_el1_fieldset_0_limit">LIMIT, bits \[63:12\]</span>  
Limit address. PMBLIMITR_EL1.LIMIT:Zeros(12) is the address of the first byte in memory after the last byte in the profiling buffer. If the smallest implemented translation granule is not 4KB, then bits\[N-1:12\] are <span class="small">RES0</span>, where N is the <span class="small">IMPLEMENTATION DEFINED</span> value, Log<sub>2</sub>(smallest implemented translation granule).

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_pmblimitr_el1_fieldset_0_reserved">Bits \[11:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_pmblimitr_el1_fieldset_0_nvm">nVM, bit \[7\]</span>  
<span id="field_aarch64_pmblimitr_el1_fieldset_0_nvm_nvm">When FEAT_SPE_nVM is implemented:</span>  
Address mode.

<table>
<thead>
<tr class="header">
<th><strong>nVM</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>The Profiling Buffer pointers are virtual addresses.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>The Profiling Buffer pointers are:</p>
<ul>
<li>Physical address in the owning security state if the owning translation regime has no stage 2 translation.</li>
<li>Intermediate physical addresses in the owning security state if the owning translation regime has stage 2 translations.</li>
</ul></td>
</tr>
</tbody>
</table>

If the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-9-PMSCR-EL2--Statistical-Profiling-Control-Register--EL2-?lang=en#reg_aarch64_pmscr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-9-PMSCR-EL2--Statistical-Profiling-Control-Register--EL2-?lang=en#reg_aarch64_pmscr_el2">PMSCR_EL2</a>.EnVM is 0, then the PE ignores the value of this field, and the Profiling Buffer pointers are always virtual addresses.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Access to this field is RW.

<span id="field_aarch64_pmblimitr_el1_fieldset_0_nvm_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_AArch64_PMBLIMITR_EL1_fieldset_0_Reserved">Bit \[6\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_pmblimitr_el1_fieldset_0_pmfz">PMFZ, bit \[5\]</span>  
<span id="field_aarch64_pmblimitr_el1_fieldset_0_pmfz_pmfz">When FEAT_SPEv1p2 is implemented:</span>  
Freeze PMU on SPE event. Stop PMU event counters when <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-5-PMBSR-EL1--Profiling-Buffer-Status-syndrome-Register--EL1-?lang=en#reg_aarch64_pmbsr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-5-PMBSR-EL1--Profiling-Buffer-Status-syndrome-Register--EL1-?lang=en#reg_aarch64_pmbsr_el1">PMBSR_EL1</a>.S == 1.

| **PMFZ** | **Meaning**                                                                        |
|----------|------------------------------------------------------------------------------------|
| `'0'`    | Do not freeze PMU event counters on Statistical Profiling Buffer Management event. |
| `'1'`    | Freeze PMU event counters on Statistical Profiling Buffer Management event.        |

The PMU event counters affected by this control is controlled by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-8-PMCR-EL0--Performance-Monitors-Control-Register?lang=en#reg_aarch64_pmcr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-8-PMCR-EL0--Performance-Monitors-Control-Register?lang=en#reg_aarch64_pmcr_el0">PMCR_EL0</a>.FZS and, if EL2 is implemented, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-17-MDCR-EL2--Monitor-Debug-Configuration-Register--EL2-?lang=en#reg_aarch64_mdcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-17-MDCR-EL2--Monitor-Debug-Configuration-Register--EL2-?lang=en#reg_aarch64_mdcr_el2">MDCR_EL2</a>.HPMFZS. See the descriptions of these control bits for more information.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_pmblimitr_el1_fieldset_0_pmfz_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bits \[4:3\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_pmblimitr_el1_fieldset_0_fm">FM, bits \[2:1\]</span>  
Fill mode.

| **FM** | **Meaning**                                                                | **Applies when**                 |
|--------|----------------------------------------------------------------------------|----------------------------------|
| `'00'` | Fill mode. Stop collection and raise maintenance interrupt on buffer fill. |                                  |
| `'10'` | Discard mode. All output is discarded.                                     | When FEAT_SPEv1p2 is implemented |

All other values are reserved.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_pmblimitr_el1_fieldset_0_e">E, bit \[0\]</span>  
Profiling Buffer enable

| **E** | **Meaning**               |
|-------|---------------------------|
| `'0'` | All output is discarded.  |
| `'1'` | Profiling buffer enabled. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

###### Accessing PMBLIMITR_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, PMBLIMITR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1001'` | `'1010'` | `'000'` |

    if !IsFeatureImplemented(FEAT_SPE) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CheckMDCR_EL3_NSPBTrap() then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().PMBLIMITR_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && MDCR_EL2().E2PB IN {'x0'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && CheckMDCR_EL3_NSPBTrap() then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif EffectiveHCR_EL2_NVx() IN {'1x1'} then
            X{64}(t) = NVMem(0x800);
        else
            X{64}(t) = DirectReadPMBLIMITR_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && CheckMDCR_EL3_NSPBTrap() then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadPMBLIMITR_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadPMBLIMITR_EL1();
    end;

###### `MSR PMBLIMITR_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1001'` | `'1010'` | `'000'` |

    if !IsFeatureImplemented(FEAT_SPE) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CheckMDCR_EL3_NSPBTrap() then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().PMBLIMITR_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && MDCR_EL2().E2PB IN {'x0'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && CheckMDCR_EL3_NSPBTrap() then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif EffectiveHCR_EL2_NVx() IN {'1x1'} then
            NVMem(0x800) = X{64}(t);
        else
            DirectWritePMBLIMITR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && CheckMDCR_EL3_NSPBTrap() then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWritePMBLIMITR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWritePMBLIMITR_EL1(X{64}(t));
    end;
