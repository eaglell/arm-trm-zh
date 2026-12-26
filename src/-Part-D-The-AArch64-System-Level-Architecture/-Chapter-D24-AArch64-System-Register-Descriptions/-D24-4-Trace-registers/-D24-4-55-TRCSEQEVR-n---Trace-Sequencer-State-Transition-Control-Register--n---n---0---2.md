##### ​D24.4.55
TRCSEQEVR<n>, Trace Sequencer State Transition Control
Register <n>, n = 0 - 2

##### D24.4.55 TRCSEQEVR\<n\>, Trace Sequencer State Transition Control Register \<n\>, n = 0 - 2

The TRCSEQEVR\<n\> characteristics are:

Purpose  
Moves the Sequencer state:

- Backwards, from state n+1 to state n when a programmed resource event occurs.
- Forwards, from state n to state n+1 when a programmed resource event occurs.

<!-- -->

Configuration  
AArch64 System register TRCSEQEVR\<n\> bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-64-TRCSEQEVR-n---Trace-Sequencer-State-Transition-Control-Register--n---n---0---2?lang=en#reg_ext_trcseqevrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-64-TRCSEQEVR-n---Trace-Sequencer-State-Transition-Control-Register--n---n---0---2?lang=en#reg_ext_trcseqevrn">TRCSEQEVR&lt;n&gt;[31:0]</a>.

This register is present only when FEAT_ETE is implemented, System register access to the trace unit registers is implemented, and TRCIDR5.NUMSEQSTATE != `'000'`. Otherwise, direct accesses to TRCSEQEVR\<n\> are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
TRCSEQEVR\<n\> is a 64-bit register.

###### Field descriptions

<div id="aarch64_trcseqevr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89c79?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89c79" />

</div>

<span id="field_aarch64_trcseqevr_fieldset_0_reserved">Bits \[63:16\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_trcseqevr_fieldset_0_b_type">B_TYPE, bit \[15\]</span>  
Backward field. Selects an event that causes the Sequencer to move from state n+1 to state n. For example, if TRCSEQEVR2.B_SEL == `0x14`, then when event `0x14` occurs, the Sequencer moves from state 3 to state 2.

Chooses the type of Resource Selector.

<table>
<thead>
<tr class="header">
<th><strong>B_TYPE</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>A single Resource Selector.</p>
<p>TRCSEQEVR&lt;n&gt;.B_SEL[4:0] selects the single Resource Selector, from 0-31, used to activate the resource event.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>A Boolean-combined pair of Resource Selectors.</p>
<p>TRCSEQEVR&lt;n&gt;.B_SEL[3:0] selects the Resource Selector pair, from 0-15, that has a Boolean function that is applied to it whose output is used to activate the resource event. TRCSEQEVR&lt;n&gt;.B_SEL[4] is <span class="small">RES0</span>.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_AArch64_TRCSEQEVR_fieldset_0_Reserved">Bits \[14:13\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_trcseqevr_fieldset_0_b_sel">B_SEL, bits \[12:8\]</span>  
Backward field. Selects an event that causes the Sequencer to move from state n+1 to state n. For example, if TRCSEQEVR2.B_SEL == `0x14`, then when event `0x14` occurs, the Sequencer moves from state 3 to state 2.

Defines the selected Resource Selector or pair of Resource Selectors. TRCSEQEVR\<n\>.B_TYPE controls whether TRCSEQEVR\<n\>.B_SEL is the index of a single Resource Selector, or the index of a pair of Resource Selectors.

If an unimplemented Resource Selector is selected using this field, the behavior of the resource event is <span class="small">UNPREDICTABLE</span>, and the resource event might fire or might not fire when the resources are not in the Paused state.

If an unimplemented Resource Selector is selected using this field, the value returned on a direct read of this field is <span class="small">UNKNOWN</span>.

Selecting Resource Selector pair 0 using this field is <span class="small">UNPREDICTABLE</span>, and the resource event might fire or might not fire when the resources are not in the Paused state.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_trcseqevr_fieldset_0_f_type">F_TYPE, bit \[7\]</span>  
Forward field. Selects an event that causes the Sequencer to move from state n to state n+1. For example, if TRCSEQEVR1.F_SEL == `0x12`, then when event `0x12` occurs, the Sequencer moves from state 1 to state 2.

Chooses the type of Resource Selector.

<table>
<thead>
<tr class="header">
<th><strong>F_TYPE</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>A single Resource Selector.</p>
<p>TRCSEQEVR&lt;n&gt;.F_SEL[4:0] selects the single Resource Selector, from 0-31, used to activate the resource event.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>A Boolean-combined pair of Resource Selectors.</p>
<p>TRCSEQEVR&lt;n&gt;.F_SEL[3:0] selects the Resource Selector pair, from 0-15, that has a Boolean function that is applied to it whose output is used to activate the resource event. TRCSEQEVR&lt;n&gt;.F_SEL[4] is <span class="small">RES0</span>.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

Bits \[6:5\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_trcseqevr_fieldset_0_f_sel">F_SEL, bits \[4:0\]</span>  
Forward field. Selects an event that causes the Sequencer to move from state n to state n+1. For example, if TRCSEQEVR1.F_SEL == `0x12`, then when event `0x12` occurs, the Sequencer moves from state 1 to state 2.

Defines the selected Resource Selector or pair of Resource Selectors. TRCSEQEVR\<n\>.F_TYPE controls whether TRCSEQEVR\<n\>.F_SEL is the index of a single Resource Selector, or the index of a pair of Resource Selectors.

If an unimplemented Resource Selector is selected using this field, the behavior of the resource event is <span class="small">UNPREDICTABLE</span>, and the resource event might fire or might not fire when the resources are not in the Paused state.

If an unimplemented Resource Selector is selected using this field, the value returned on a direct read of this field is <span class="small">UNKNOWN</span>.

Selecting Resource Selector pair 0 using this field is <span class="small">UNPREDICTABLE</span>, and the resource event might fire or might not fire when the resources are not in the Paused state.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing TRCSEQEVR\<n\>

Must be programmed if <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn">TRCRSCTLR&lt;a&gt;</a>.GROUP == `'0010'` and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn">TRCRSCTLR&lt;a&gt;</a>.SEQUENCER != `'0000'`.

If the trace unit is not in the Idle state it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether writes to this register are ignored.

The register with index n is accessed using the encoding with index m, when n == m.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, TRCSEQEVR<m> ; Where m = 0-2`

| **op0** | **op1** | **CRn**  | **CRm**        | **op2** |
|---------|---------|----------|----------------|---------|
| `'10'`  | `'001'` | `'0000'` | `'00'::m[1:0]` | `'100'` |

    let m:integer = UInt(CRm[1:0]);

    if !(IsFeatureImplemented(FEAT_ETE) && IsFeatureImplemented(FEAT_TRC_SR) && TRCIDR5().NUMSEQSTATE != '000') then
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
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().TRC == '1' then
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
            X{64}(t) = DirectReadTRCSEQEVR(m);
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
            X{64}(t) = DirectReadTRCSEQEVR(m);
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().TTA == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            X{64}(t) = DirectReadTRCSEQEVR(m);
        end;
    end;

###### `MSR TRCSEQEVR<m>, <Xt> ; Where m = 0-2`

| **op0** | **op1** | **CRn**  | **CRm**        | **op2** |
|---------|---------|----------|----------------|---------|
| `'10'`  | `'001'` | `'0000'` | `'00'::m[1:0]` | `'100'` |

    let m:integer = UInt(CRm[1:0]);

    if !(IsFeatureImplemented(FEAT_ETE) && IsFeatureImplemented(FEAT_TRC_SR) && TRCIDR5().NUMSEQSTATE != '000') then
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
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().TRC == '1' then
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
            DirectWriteTRCSEQEVR(m, X{64}(t));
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
            DirectWriteTRCSEQEVR(m, X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().TTA == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            DirectWriteTRCSEQEVR(m, X{64}(t));
        end;
    end;
