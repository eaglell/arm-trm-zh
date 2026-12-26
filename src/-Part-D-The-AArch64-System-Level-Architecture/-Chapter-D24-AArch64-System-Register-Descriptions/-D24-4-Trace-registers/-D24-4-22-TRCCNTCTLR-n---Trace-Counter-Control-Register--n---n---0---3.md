##### ​D24.4.22
TRCCNTCTLR<n>, Trace Counter Control Register <n>, n
= 0 - 3

##### D24.4.22 TRCCNTCTLR\<n\>, Trace Counter Control Register \<n\>, n = 0 - 3

The TRCCNTCTLR\<n\> characteristics are:

Purpose  
Controls the operation of Counter \<n\>.

<!-- -->

Configuration  
AArch64 System register TRCCNTCTLR\<n\> bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-16-TRCCNTCTLR-n---Trace-Counter-Control-Register--n---n---0---3?lang=en#reg_ext_trccntctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-16-TRCCNTCTLR-n---Trace-Counter-Control-Register--n---n---0---3?lang=en#reg_ext_trccntctlrn">TRCCNTCTLR&lt;n&gt;[31:0]</a>.

This register is present only when FEAT_ETE is implemented and System register access to the trace unit registers is implemented. Otherwise, direct accesses to TRCCNTCTLR\<n\> are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
TRCCNTCTLR\<n\> is a 64-bit register.

###### Field descriptions

<div id="aarch64_trccntctlr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ae78?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ae78" />

</div>

<span id="field_aarch64_trccntctlr_fieldset_0_reserved">Bits \[63:18\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trccntctlr_fieldset_0_cntchain">CNTCHAIN, bit \[17\]</span>  
<span id="field_aarch64_trccntctlr_fieldset_0_cntchain_cntchain">When n is odd:</span>  
For TRCCNTCTLR3 and TRCCNTCTLR1, this field controls whether the Counter decrements when a reload event occurs for Counter \<n-1\>.

| **CNTCHAIN** | **Meaning**                                                                                                                                                    |
|--------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`        | The Counter does not decrement when a reload event for Counter \<n-1\> occurs.                                                                                 |
| `'1'`        | Counter \<n\> decrements when a reload event for Counter \<n-1\> occurs. This concatenates Counter \<n\> and Counter \<n-1\>, to provide a larger count value. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_trccntctlr_fieldset_0_cntchain_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_trccntctlr_fieldset_0_rldself">RLDSELF, bit \[16\]</span>  
Controls whether a reload event occurs for the Counter, when the Counter reaches zero.

<table>
<thead>
<tr class="header">
<th><strong>RLDSELF</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>Normal mode.</p>
<p>The Counter is in Normal mode.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>Self-reload mode.</p>
<p>The Counter is in Self-reload mode.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_trccntctlr_fieldset_0_rldevent_type">RLDEVENT_TYPE, bit \[15\]</span>  
Selects an event, that when it occurs causes a reload event for Counter \<n\>

Chooses the type of Resource Selector.

<table>
<thead>
<tr class="header">
<th><strong>RLDEVENT_TYPE</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>A single Resource Selector.</p>
<p>TRCCNTCTLR&lt;n&gt;.RLDEVENT_SEL[4:0] selects the single Resource Selector, from 0-31, used to activate the resource event.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>A Boolean-combined pair of Resource Selectors.</p>
<p>TRCCNTCTLR&lt;n&gt;.RLDEVENT_SEL[3:0] selects the Resource Selector pair, from 0-15, that has a Boolean function that is applied to it whose output is used to activate the resource event. TRCCNTCTLR&lt;n&gt;.RLDEVENT_SEL[4] is <span class="small">RES0</span>.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_AArch64_TRCCNTCTLR_fieldset_0_Reserved">Bits \[14:13\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_trccntctlr_fieldset_0_rldevent_sel">RLDEVENT_SEL, bits \[12:8\]</span>  
Selects an event, that when it occurs causes a reload event for Counter \<n\>

Defines the selected Resource Selector or pair of Resource Selectors. TRCCNTCTLR\<n\>.RLDEVENT_TYPE controls whether TRCCNTCTLR\<n\>.RLDEVENT_SEL is the index of a single Resource Selector, or the index of a pair of Resource Selectors.

If an unimplemented Resource Selector is selected using this field, the behavior of the resource event is <span class="small">UNPREDICTABLE</span>, and the resource event might fire or might not fire when the resources are not in the Paused state.

If an unimplemented Resource Selector is selected using this field, the value returned on a direct read of this field is <span class="small">UNKNOWN</span>.

Selecting Resource Selector pair 0 using this field is <span class="small">UNPREDICTABLE</span>, and the resource event might fire or might not fire when the resources are not in the Paused state.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_trccntctlr_fieldset_0_cntevent_type">CNTEVENT_TYPE, bit \[7\]</span>  
Selects an event, that when it occurs causes Counter \<n\> to decrement.

Chooses the type of Resource Selector.

<table>
<thead>
<tr class="header">
<th><strong>CNTEVENT_TYPE</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>A single Resource Selector.</p>
<p>TRCCNTCTLR&lt;n&gt;.CNTEVENT_SEL[4:0] selects the single Resource Selector, from 0-31, used to activate the resource event.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>A Boolean-combined pair of Resource Selectors.</p>
<p>TRCCNTCTLR&lt;n&gt;.CNTEVENT_SEL[3:0] selects the Resource Selector pair, from 0-15, that has a Boolean function that is applied to it whose output is used to activate the resource event. TRCCNTCTLR&lt;n&gt;.CNTEVENT_SEL[4] is <span class="small">RES0</span>.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

Bits \[6:5\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_trccntctlr_fieldset_0_cntevent_sel">CNTEVENT_SEL, bits \[4:0\]</span>  
Selects an event, that when it occurs causes Counter \<n\> to decrement.

Defines the selected Resource Selector or pair of Resource Selectors. TRCCNTCTLR\<n\>.CNTEVENT_TYPE controls whether TRCCNTCTLR\<n\>.CNTEVENT_SEL is the index of a single Resource Selector, or the index of a pair of Resource Selectors.

If an unimplemented Resource Selector is selected using this field, the behavior of the resource event is <span class="small">UNPREDICTABLE</span>, and the resource event might fire or might not fire when the resources are not in the Paused state.

If an unimplemented Resource Selector is selected using this field, the value returned on a direct read of this field is <span class="small">UNKNOWN</span>.

Selecting Resource Selector pair 0 using this field is <span class="small">UNPREDICTABLE</span>, and the resource event might fire or might not fire when the resources are not in the Paused state.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing TRCCNTCTLR\<n\>

Must be programmed if <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn">TRCRSCTLR&lt;a&gt;</a>.GROUP == `'0010'` and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn">TRCRSCTLR&lt;a&gt;</a>.COUNTERS\[n\] == 1.

If the trace unit is not in the Idle state it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether writes to this register are ignored.

The register with index n is accessed using the encoding with index m, when n == m.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, TRCCNTCTLR<m> ; Where m = 0-3`

| **op0** | **op1** | **CRn**  | **CRm**        | **op2** |
|---------|---------|----------|----------------|---------|
| `'10'`  | `'001'` | `'0000'` | `'01'::m[1:0]` | `'101'` |

    let m:integer = UInt(CRm[1:0]);

    if !(IsFeatureImplemented(FEAT_ETE) && IsFeatureImplemented(FEAT_TRC_SR)) then
        Undefined();
    elsif m >= NUM_TRACE_COUNTERS then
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
            X{64}(t) = DirectReadTRCCNTCTLR(m);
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
            X{64}(t) = DirectReadTRCCNTCTLR(m);
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().TTA == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            X{64}(t) = DirectReadTRCCNTCTLR(m);
        end;
    end;

###### `MSR TRCCNTCTLR<m>, <Xt> ; Where m = 0-3`

| **op0** | **op1** | **CRn**  | **CRm**        | **op2** |
|---------|---------|----------|----------------|---------|
| `'10'`  | `'001'` | `'0000'` | `'01'::m[1:0]` | `'101'` |

    let m:integer = UInt(CRm[1:0]);

    if !(IsFeatureImplemented(FEAT_ETE) && IsFeatureImplemented(FEAT_TRC_SR)) then
        Undefined();
    elsif m >= NUM_TRACE_COUNTERS then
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
            DirectWriteTRCCNTCTLR(m, X{64}(t));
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
            DirectWriteTRCCNTCTLR(m, X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().TTA == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            DirectWriteTRCCNTCTLR(m, X{64}(t));
        end;
    end;
