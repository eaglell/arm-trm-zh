##### ​D24.4.3
TRBLIMITR_EL1, Trace Buffer Limit Address Register

##### D24.4.3 TRBLIMITR_EL1, Trace Buffer Limit Address Register

The TRBLIMITR_EL1 characteristics are:

Purpose  
Defines the top address for the trace buffer, and controls the trace buffer modes and enable.

<!-- -->

Configuration  
AArch64 System register TRBLIMITR_EL1 bits \[63:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-17-TRBLIMITR-EL1--Trace-Buffer-Limit-Address-Register?lang=en#reg_ext_trblimitr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-17-TRBLIMITR-EL1--Trace-Buffer-Limit-Address-Register?lang=en#reg_ext_trblimitr_el1">TRBLIMITR_EL1[63:0]</a> when FEAT_TRBE_EXT is implemented.

This register is present only when FEAT_TRBE is implemented. Otherwise, direct accesses to TRBLIMITR_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
TRBLIMITR_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_trblimitr_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ab24?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ab24" />

</div>

<span id="field_aarch64_trblimitr_el1_fieldset_0_limit">LIMIT, bits \[63:12\]</span>  
Trace Buffer Limit pointer address. (TRBLIMITR_EL1.LIMIT \<\< 12) is the address of the last byte in the trace buffer plus one. Bits \[11:0\] of the Limit pointer address are always zero. If the smallest implemented translation granule is not 4KB, then TRBLIMITR_EL1\[N-1:12\] are <span class="small">RES0</span>, where N is the <span class="small">IMPLEMENTATION DEFINED</span> value Log<sub>2</sub>(smallest implemented translation granule).

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_trblimitr_el1_fieldset_0_reserved">Bits \[11:7\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trblimitr_el1_fieldset_0_xe">XE, bit \[6\]</span>  
<span id="field_aarch64_trblimitr_el1_fieldset_0_xe_xe">When FEAT_TRBE_EXT is implemented:</span>  
Trace Buffer Unit External mode enable. Used for save/restore of <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-17-TRBLIMITR-EL1--Trace-Buffer-Limit-Address-Register?lang=en#reg_ext_trblimitr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-17-TRBLIMITR-EL1--Trace-Buffer-Limit-Address-Register?lang=en#reg_ext_trblimitr_el1">TRBLIMITR_EL1</a>.XE.

| **XE** | **Meaning**                                                               |
|--------|---------------------------------------------------------------------------|
| `'0'`  | Trace Buffer Unit is not enabled by this control.                         |
| `'1'`  | If `SelfHostedTraceEnabled()` is FALSE, the Trace Buffer Unit is enabled. |

Software must treat this field as UNK/SBZP when the OS Lock is unlocked.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- When !OSLockStatus(), access to this field is RO.
- Otherwise, access to this field is RW.

<span id="field_aarch64_trblimitr_el1_fieldset_0_xe_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_trblimitr_el1_fieldset_0_nvm">nVM, bit \[5\]</span>  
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
<td><p>The trace buffer pointers are virtual addresses.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>The trace buffer pointers are:</p>
<ul>
<li>Physical address in the owning security state if the owning translation regime has no stage 2 translation.</li>
<li>Intermediate physical addresses in the owning security state if the owning translation regime has stage 2 translations.</li>
</ul></td>
</tr>
</tbody>
</table>

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_trbe_ext" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_trbe_ext">FEAT_TRBE_EXT</a> is implemented and `SelfHostedTraceEnabled()` == FALSE, then the PE ignores the value of this field and the trace buffer pointers are always physical addresses.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_trbev1p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_trbev1p1">FEAT_TRBEv1p1</a> is implemented, `SelfHostedTraceEnabled()` == TRUE, and the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-74-TRFCR-EL2--Trace-Filter-Control-Register--EL2-?lang=en#reg_aarch64_trfcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-74-TRFCR-EL2--Trace-Filter-Control-Register--EL2-?lang=en#reg_aarch64_trfcr_el2">TRFCR_EL2</a>.DnVM is 1, then the PE ignores the value of this field, and the trace buffer pointers are always virtual addresses.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is <span class="small">RES1</span> if all of the following are true:
  - FEAT_TRBE_EXT is implemented.
  - !SelfHostedTraceEnabled().
- Otherwise, access to this field is RW.

<!-- -->

<span id="field_aarch64_trblimitr_el1_fieldset_0_tm">TM, bits \[4:3\]</span>  
Trigger mode.

| **TM** | **Meaning**                                                                                   |
|--------|-----------------------------------------------------------------------------------------------|
| `'00'` | Stop on trigger. Flush then stop collection and raise maintenance interrupt on Trigger Event. |
| `'01'` | IRQ on trigger. Continue collection and raise maintenance interrupt on Trigger Event.         |
| `'11'` | Ignore trigger. Continue collection and do not raise maintenance interrupt on Trigger Event.  |

All other values are reserved.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_trblimitr_el1_fieldset_0_fm">FM, bits \[2:1\]</span>  
Trace buffer mode.

| **FM** | **Meaning**                                                                                                     |
|--------|-----------------------------------------------------------------------------------------------------------------|
| `'00'` | Fill mode. Stop collection and raise maintenance interrupt on current write pointer wrap.                       |
| `'01'` | Wrap mode. Continue collection and raise maintenance interrupt on current write pointer wrap.                   |
| `'11'` | Circular Buffer mode. Continue collection and do not raise maintenance interrupt on current write pointer wrap. |

All other values are reserved.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_trblimitr_el1_fieldset_0_e">E, bit \[0\]</span>  
Trace Buffer Unit enable. Controls whether the Trace Buffer Unit is enabled when `SelfHostedTraceEnabled()` == TRUE.

| **E** | **Meaning**                                                              |
|-------|--------------------------------------------------------------------------|
| `'0'` | Trace Buffer Unit is not enabled by this control.                        |
| `'1'` | If `SelfHostedTraceEnabled()` is TRUE, the Trace Buffer Unit is enabled. |

If FEAT_TRBE_EXT is implemented and `SelfHostedTraceEnabled()` == FALSE, then TRBLIMITR_EL1.XE controls whether the Trace Buffer Unit is enabled.

If FEAT_TRBE_EXT is not implemented, then the Trace Buffer Unit is disabled when `SelfHostedTraceEnabled()` == FALSE.

All output is discarded by the Trace Buffer Unit when the Trace Buffer Unit is disabled.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

###### Accessing TRBLIMITR_EL1

The PE might ignore a write to TRBLIMITR_EL1 if all the following are true:

- TRBLIMITR_EL1.E is 1.
- Either FEAT_TRBE_EXT is not implemented or the Trace Buffer Unit is using Self-hosted mode.
- The write does not set TRBLIMITR_EL1.E to 0.

If FEAT_TRBE_EXT is implemented, the PE might ignore a write to TRBLIMITR_EL1 if all the following are true:

- TRBLIMITR_EL1.XE is 1.
- The Trace Buffer Unit is using External mode.
- The write does not set TRBLIMITR_EL1.XE to 0.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, TRBLIMITR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1001'` | `'1011'` | `'000'` |

    if !IsFeatureImplemented(FEAT_TRBE) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CheckMDCR_EL3_NSTBTrap() then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().TRBLIMITR_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && MDCR_EL2().E2TB IN {'x0'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && CheckMDCR_EL3_NSTBTrap() then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif IsFeatureImplemented(FEAT_TRBE_EXT) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            X{64}(t) = DirectReadTRBLIMITR_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && CheckMDCR_EL3_NSTBTrap() then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif IsFeatureImplemented(FEAT_TRBE_EXT) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            X{64}(t) = DirectReadTRBLIMITR_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        if IsFeatureImplemented(FEAT_TRBE_EXT) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            X{64}(t) = DirectReadTRBLIMITR_EL1();
        end;
    end;

###### `MSR TRBLIMITR_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1001'` | `'1011'` | `'000'` |

    if !IsFeatureImplemented(FEAT_TRBE) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CheckMDCR_EL3_NSTBTrap() then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().TRBLIMITR_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && MDCR_EL2().E2TB IN {'x0'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && CheckMDCR_EL3_NSTBTrap() then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif IsFeatureImplemented(FEAT_TRBE_EXT) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            DirectWriteTRBLIMITR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && CheckMDCR_EL3_NSTBTrap() then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif IsFeatureImplemented(FEAT_TRBE_EXT) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            DirectWriteTRBLIMITR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        if IsFeatureImplemented(FEAT_TRBE_EXT) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            DirectWriteTRBLIMITR_EL1(X{64}(t));
        end;
    end;
