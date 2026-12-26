##### ​D24.4.66
TRCVICTLR, Trace ViewInst Main Control Register

##### D24.4.66 TRCVICTLR, Trace ViewInst Main Control Register

The TRCVICTLR characteristics are:

Purpose  
Controls instruction trace filtering.

<!-- -->

Configuration  
AArch64 System register TRCVICTLR bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-75-TRCVICTLR--Trace-ViewInst-Main-Control-Register?lang=en#reg_ext_trcvictlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-75-TRCVICTLR--Trace-ViewInst-Main-Control-Register?lang=en#reg_ext_trcvictlr">TRCVICTLR[31:0]</a>.

This register is present only when FEAT_ETE is implemented and System register access to the trace unit registers is implemented. Otherwise, direct accesses to TRCVICTLR are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
TRCVICTLR is a 64-bit register.

###### Field descriptions

<div id="aarch64_trcvictlr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89c6a?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89c6a" />

</div>

<span id="field_aarch64_trcvictlr_fieldset_0_reserved">Bits \[63:27\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trcvictlr_fieldset_0_exlevel_rl_el2">EXLEVEL_RL_EL2, bit \[26\]</span>  
<span id="field_aarch64_trcvictlr_fieldset_0_exlevel_rl_el2_exlevel_rl_el2">When FEAT_RME is implemented:</span>  
Filter instruction trace for EL2 in Realm state.

<table>
<thead>
<tr class="header">
<th><strong>EXLEVEL_RL_EL2</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>When TRCVICTLR.EXLEVEL_NS_EL2 is 0 the trace unit generates instruction trace for EL2 in Realm state.</p>
<p>When TRCVICTLR.EXLEVEL_NS_EL2 is 1 the trace unit does not generate instruction trace for EL2 in Realm state.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>When TRCVICTLR.EXLEVEL_NS_EL2 is 0 the trace unit does not generate instruction trace for EL2 in Realm state.</p>
<p>When TRCVICTLR.EXLEVEL_NS_EL2 is 1 the trace unit generates instruction trace for EL2 in Realm state.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_trcvictlr_fieldset_0_exlevel_rl_el2_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trcvictlr_fieldset_0_exlevel_rl_el1">EXLEVEL_RL_EL1, bit \[25\]</span>  
<span id="field_aarch64_trcvictlr_fieldset_0_exlevel_rl_el1_exlevel_rl_el1">When FEAT_RME is implemented:</span>  
Filter instruction trace for EL1 in Realm state.

<table>
<thead>
<tr class="header">
<th><strong>EXLEVEL_RL_EL1</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>When TRCVICTLR.EXLEVEL_NS_EL1 is 0 the trace unit generates instruction trace for EL1 in Realm state.</p>
<p>When TRCVICTLR.EXLEVEL_NS_EL1 is 1 the trace unit does not generate instruction trace for EL1 in Realm state.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>When TRCVICTLR.EXLEVEL_NS_EL1 is 0 the trace unit does not generate instruction trace for EL1 in Realm state.</p>
<p>When TRCVICTLR.EXLEVEL_NS_EL1 is 1 the trace unit generates instruction trace for EL1 in Realm state.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_trcvictlr_fieldset_0_exlevel_rl_el1_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trcvictlr_fieldset_0_exlevel_rl_el0">EXLEVEL_RL_EL0, bit \[24\]</span>  
<span id="field_aarch64_trcvictlr_fieldset_0_exlevel_rl_el0_exlevel_rl_el0">When FEAT_RME is implemented:</span>  
Filter instruction trace for EL0 in Realm state.

<table>
<thead>
<tr class="header">
<th><strong>EXLEVEL_RL_EL0</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>When TRCVICTLR.EXLEVEL_NS_EL0 is 0 the trace unit generates instruction trace for EL0 in Realm state.</p>
<p>When TRCVICTLR.EXLEVEL_NS_EL0 is 1 the trace unit does not generate instruction trace for EL0 in Realm state.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>When TRCVICTLR.EXLEVEL_NS_EL0 is 0 the trace unit does not generate instruction trace for EL0 in Realm state.</p>
<p>When TRCVICTLR.EXLEVEL_NS_EL0 is 1 the trace unit generates instruction trace for EL0 in Realm state.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_trcvictlr_fieldset_0_exlevel_rl_el0_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_AArch64_TRCVICTLR_fieldset_0_Reserved">Bit \[23\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trcvictlr_fieldset_0_exlevel_ns_el2">EXLEVEL_NS_EL2, bit \[22\]</span>  
<span id="field_aarch64_trcvictlr_fieldset_0_exlevel_ns_el2_exlevel_ns_el2">When Non-secure EL2 is implemented:</span>  
Filter instruction trace for EL2 in Non-secure state.

| **EXLEVEL_NS_EL2** | **Meaning**                                                                     |
|--------------------|---------------------------------------------------------------------------------|
| `'0'`              | The trace unit generates instruction trace for EL2 in Non-secure state.         |
| `'1'`              | The trace unit does not generate instruction trace for EL2 in Non-secure state. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_trcvictlr_fieldset_0_exlevel_ns_el2_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trcvictlr_fieldset_0_exlevel_ns_el1">EXLEVEL_NS_EL1, bit \[21\]</span>  
<span id="field_aarch64_trcvictlr_fieldset_0_exlevel_ns_el1_exlevel_ns_el1">When Non-secure EL1 is implemented:</span>  
Filter instruction trace for EL1 in Non-secure state.

| **EXLEVEL_NS_EL1** | **Meaning**                                                                     |
|--------------------|---------------------------------------------------------------------------------|
| `'0'`              | The trace unit generates instruction trace for EL1 in Non-secure state.         |
| `'1'`              | The trace unit does not generate instruction trace for EL1 in Non-secure state. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_trcvictlr_fieldset_0_exlevel_ns_el1_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trcvictlr_fieldset_0_exlevel_ns_el0">EXLEVEL_NS_EL0, bit \[20\]</span>  
<span id="field_aarch64_trcvictlr_fieldset_0_exlevel_ns_el0_exlevel_ns_el0">When Non-secure EL0 is implemented:</span>  
Filter instruction trace for EL0 in Non-secure state.

| **EXLEVEL_NS_EL0** | **Meaning**                                                                     |
|--------------------|---------------------------------------------------------------------------------|
| `'0'`              | The trace unit generates instruction trace for EL0 in Non-secure state.         |
| `'1'`              | The trace unit does not generate instruction trace for EL0 in Non-secure state. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_trcvictlr_fieldset_0_exlevel_ns_el0_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trcvictlr_fieldset_0_exlevel_s_el3">EXLEVEL_S_EL3, bit \[19\]</span>  
<span id="field_aarch64_trcvictlr_fieldset_0_exlevel_s_el3_exlevel_s_el3">When EL3 is implemented:</span>  
Filter instruction trace for EL3.

| **EXLEVEL_S_EL3** | **Meaning**                                                 |
|-------------------|-------------------------------------------------------------|
| `'0'`             | The trace unit generates instruction trace for EL3.         |
| `'1'`             | The trace unit does not generate instruction trace for EL3. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_trcvictlr_fieldset_0_exlevel_s_el3_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trcvictlr_fieldset_0_exlevel_s_el2">EXLEVEL_S_EL2, bit \[18\]</span>  
<span id="field_aarch64_trcvictlr_fieldset_0_exlevel_s_el2_exlevel_s_el2">When Secure EL2 is implemented:</span>  
Filter instruction trace for EL2 in Secure state.

| **EXLEVEL_S_EL2** | **Meaning**                                                                 |
|-------------------|-----------------------------------------------------------------------------|
| `'0'`             | The trace unit generates instruction trace for EL2 in Secure state.         |
| `'1'`             | The trace unit does not generate instruction trace for EL2 in Secure state. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_trcvictlr_fieldset_0_exlevel_s_el2_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trcvictlr_fieldset_0_exlevel_s_el1">EXLEVEL_S_EL1, bit \[17\]</span>  
<span id="field_aarch64_trcvictlr_fieldset_0_exlevel_s_el1_exlevel_s_el1">When Secure EL1 is implemented:</span>  
Filter instruction trace for EL1 in Secure state.

| **EXLEVEL_S_EL1** | **Meaning**                                                                 |
|-------------------|-----------------------------------------------------------------------------|
| `'0'`             | The trace unit generates instruction trace for EL1 in Secure state.         |
| `'1'`             | The trace unit does not generate instruction trace for EL1 in Secure state. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_trcvictlr_fieldset_0_exlevel_s_el1_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trcvictlr_fieldset_0_exlevel_s_el0">EXLEVEL_S_EL0, bit \[16\]</span>  
<span id="field_aarch64_trcvictlr_fieldset_0_exlevel_s_el0_exlevel_s_el0">When Secure EL0 is implemented:</span>  
Filter instruction trace for EL0 in Secure state.

| **EXLEVEL_S_EL0** | **Meaning**                                                                 |
|-------------------|-----------------------------------------------------------------------------|
| `'0'`             | The trace unit generates instruction trace for EL0 in Secure state.         |
| `'1'`             | The trace unit does not generate instruction trace for EL0 in Secure state. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_trcvictlr_fieldset_0_exlevel_s_el0_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bits \[15:12\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trcvictlr_fieldset_0_trcerr">TRCERR, bit \[11\]</span>  
<span id="field_aarch64_trcvictlr_fieldset_0_trcerr_trcerr">When TRCIDR3.TRCERR == `'1'`:</span>  
Controls the forced tracing of System Error exceptions.

| **TRCERR** | **Meaning**                                            |
|------------|--------------------------------------------------------|
| `'0'`      | Forced tracing of System Error exceptions is disabled. |
| `'1'`      | Forced tracing of System Error exceptions is enabled.  |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_trcvictlr_fieldset_0_trcerr_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_trcvictlr_fieldset_0_trcreset">TRCRESET, bit \[10\]</span>  
Controls the forced tracing of PE Resets.

| **TRCRESET** | **Meaning**                              |
|--------------|------------------------------------------|
| `'0'`        | Forced tracing of PE Resets is disabled. |
| `'1'`        | Forced tracing of PE Resets is enabled.  |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_trcvictlr_fieldset_0_ssstatus">SSSTATUS, bit \[9\]</span>  
ViewInst start/stop function status.

<table>
<thead>
<tr class="header">
<th><strong>SSSTATUS</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>Stopped State.</p>
<p>The ViewInst start/stop function is in the stopped state.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>Started State.</p>
<p>The ViewInst start/stop function is in the started state.</p></td>
</tr>
</tbody>
</table>

Before software enables the trace unit, it must write to this field to set the initial state of the ViewInst start/stop function. If the ViewInst start/stop function is not used then set this field to 1. Arm recommends that the value of this field is set before each trace session begins.

If the trace unit becomes disabled while a start point or stop point is still speculative, then the value of TRCVICTLR.SSSTATUS is <span class="small">UNKNOWN</span> and might represent the result of a speculative start point or stop point.

If software which is running on the PE being traced disables the trace unit, either by clearing <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-51-TRCPRGCTLR--Trace-Programming-Control-Register?lang=en#reg_aarch64_trcprgctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-51-TRCPRGCTLR--Trace-Programming-Control-Register?lang=en#reg_aarch64_trcprgctlr">TRCPRGCTLR</a>.EN or locking the OS Lock, Arm recommends that a DSB and an ISB instruction are executed before disabling the trace unit to prevent any start points or stop points being speculative at the point of disabling the trace unit. This procedure assumes that all start points or stop points occur before the barrier instructions are executed. The procedure does not guarantee that there are no speculative start points or stop points when disabling, although it helps minimize the probability.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is <span class="small">RES1</span> if all of the following are true:
  - TRCIDR4.NUMACPAIRS == `'0000'`.
  - TRCIDR4.NUMPC == `'0000'`.
- Otherwise, access to this field is RW.

<!-- -->

Bit \[8\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trcvictlr_fieldset_0_event_type">EVENT_TYPE, bit \[7\]</span>  
<span id="field_aarch64_trcvictlr_fieldset_0_event_type_event_type">When TRCIDR4.NUMRSPAIR != `'0000'`:</span>  
Chooses the type of Resource Selector.

<table>
<thead>
<tr class="header">
<th><strong>EVENT_TYPE</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>A single Resource Selector.</p>
<p>TRCVICTLR.EVENT_SEL[4:0] selects the single Resource Selector, from 0-31, used to activate the resource event.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>A Boolean-combined pair of Resource Selectors.</p>
<p>TRCVICTLR.EVENT_SEL[3:0] selects the Resource Selector pair, from 0-15, that has a Boolean function that is applied to it whose output is used to activate the resource event. TRCVICTLR.EVENT_SEL[4] is <span class="small">RES0</span>.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_trcvictlr_fieldset_0_event_type_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bits \[6:5\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trcvictlr_fieldset_0_conditional">Bits \[4:0\]</span>  
When TRCIDR4.NUMRSPAIR != `'0000'`:  
<span id="field_aarch64_trcvictlr_fieldset_0_conditional_4_0_when_trcidr4_numrspair_____0000___event_sel">EVENT_SEL, bits \[4:0\]</span>  
Defines the selected Resource Selector or pair of Resource Selectors. TRCVICTLR.EVENT_TYPE controls whether TRCVICTLR.EVENT_SEL is the index of a single Resource Selector, or the index of a pair of Resource Selectors.

If an unimplemented Resource Selector is selected using this field, the behavior of the resource event is <span class="small">UNPREDICTABLE</span>, and the resource event might fire or might not fire when the resources are not in the Paused state.

If an unimplemented Resource Selector is selected using this field, the value returned on a direct read of this field is <span class="small">UNKNOWN</span>.

Selecting Resource Selector pair 0 using this field is <span class="small">UNPREDICTABLE</span>, and the resource event might fire or might not fire when the resources are not in the Paused state.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

When TRCIDR4.NUMRSPAIR == `'0000'`:  
<span id="field_aarch64_trcvictlr_fieldset_0_conditional_4_0_when_trcidr4_numrspair_____0000___reserved">Reserved, bits \[4:0\]</span>  
This field is reserved:

- Bits \[4:1\] are <span class="small">RES0</span>.
- Bit \[0\] is <span class="small">RES1</span>.

<span id="field_aarch64_trcvictlr_fieldset_0_conditional_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing TRCVICTLR

Must be programmed.

Reads from this register might return an <span class="small">UNKNOWN</span> value if the trace unit is not in either of the Idle or Stable states.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, TRCVICTLR`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'001'` | `'0000'` | `'0000'` | `'010'` |

    if !(IsFeatureImplemented(FEAT_ETE) && IsFeatureImplemented(FEAT_TRC_SR)) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CPTR_EL3().TTA == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if CPACR_EL1().TTA == '1' then
            AArch64_SystemAccessTrap(EL1, 0x18);
        elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().E2H0.TTA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif ELIsInHost(EL2) && CPTR_EL2().E2H1.TTA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().TRCVICTLR == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && CPTR_EL3().TTA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            X{64}(t) = DirectReadTRCVICTLR();
        end;
    elsif PSTATE.EL == EL2 then
        if !ELIsInHost(EL2) && CPTR_EL2().E2H0.TTA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif ELIsInHost(EL2) && CPTR_EL2().E2H1.TTA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && CPTR_EL3().TTA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            X{64}(t) = DirectReadTRCVICTLR();
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().TTA == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            X{64}(t) = DirectReadTRCVICTLR();
        end;
    end;

###### `MSR TRCVICTLR, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'001'` | `'0000'` | `'0000'` | `'010'` |

    if !(IsFeatureImplemented(FEAT_ETE) && IsFeatureImplemented(FEAT_TRC_SR)) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CPTR_EL3().TTA == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if CPACR_EL1().TTA == '1' then
            AArch64_SystemAccessTrap(EL1, 0x18);
        elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().E2H0.TTA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif ELIsInHost(EL2) && CPTR_EL2().E2H1.TTA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().TRCVICTLR == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && CPTR_EL3().TTA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            DirectWriteTRCVICTLR(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if !ELIsInHost(EL2) && CPTR_EL2().E2H0.TTA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif ELIsInHost(EL2) && CPTR_EL2().E2H1.TTA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && CPTR_EL3().TTA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            DirectWriteTRCVICTLR(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().TTA == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            DirectWriteTRCVICTLR(X{64}(t));
        end;
    end;
