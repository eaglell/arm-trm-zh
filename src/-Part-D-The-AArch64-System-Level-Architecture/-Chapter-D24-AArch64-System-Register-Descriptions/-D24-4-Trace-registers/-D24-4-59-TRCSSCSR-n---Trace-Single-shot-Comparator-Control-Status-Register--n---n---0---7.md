##### ​D24.4.59
TRCSSCSR<n>, Trace Single-shot Comparator Control Status
Register <n>, n = 0 - 7

##### D24.4.59 TRCSSCSR\<n\>, Trace Single-shot Comparator Control Status Register \<n\>, n = 0 - 7

The TRCSSCSR\<n\> characteristics are:

Purpose  
Returns the status of the corresponding Single-shot Comparator Control.

<!-- -->

Configuration  
AArch64 System register TRCSSCSR\<n\> bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-68-TRCSSCSR-n---Trace-Single-shot-Comparator-Control-Status-Register--n---n---0---7?lang=en#reg_ext_trcsscsrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-68-TRCSSCSR-n---Trace-Single-shot-Comparator-Control-Status-Register--n---n---0---7?lang=en#reg_ext_trcsscsrn">TRCSSCSR&lt;n&gt;[31:0]</a>.

This register is present only when FEAT_ETE is implemented and System register access to the trace unit registers is implemented. Otherwise, direct accesses to TRCSSCSR\<n\> are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
TRCSSCSR\<n\> is a 64-bit register.

###### Field descriptions

<div id="aarch64_trcsscsr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a0ce?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a0ce" />

</div>

<span id="field_aarch64_trcsscsr_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_trcsscsr_fieldset_0_status">STATUS, bit \[31\]</span>  
Single-shot Comparator Control status. Indicates if any of the comparators selected by this Single-shot Comparator control have matched. The selected comparators are defined by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-58-TRCSSCCR-n---Trace-Single-shot-Comparator-Control-Register--n---n---0---7?lang=en#reg_aarch64_trcssccrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-58-TRCSSCCR-n---Trace-Single-shot-Comparator-Control-Register--n---n---0---7?lang=en#reg_aarch64_trcssccrn">TRCSSCCR&lt;n&gt;</a>.ARC, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-58-TRCSSCCR-n---Trace-Single-shot-Comparator-Control-Register--n---n---0---7?lang=en#reg_aarch64_trcssccrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-58-TRCSSCCR-n---Trace-Single-shot-Comparator-Control-Register--n---n---0---7?lang=en#reg_aarch64_trcssccrn">TRCSSCCR&lt;n&gt;</a>.SAC, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-60-TRCSSPCICR-n---Trace-Single-shot-Processing-Element-Comparator-Input-Control-Register--n---n---0---7?lang=en#reg_aarch64_trcsspcicrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-60-TRCSSPCICR-n---Trace-Single-shot-Processing-Element-Comparator-Input-Control-Register--n---n---0---7?lang=en#reg_aarch64_trcsspcicrn">TRCSSPCICR&lt;n&gt;</a>.PC.

<table>
<thead>
<tr class="header">
<th><strong>STATUS</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>No match has occurred. When the first match occurs, this field takes a value of 1. It remains at 1 until explicitly modified by a write to this register.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>One or more matches has occurred. If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-58-TRCSSCCR-n---Trace-Single-shot-Comparator-Control-Register--n---n---0---7?lang=en#reg_aarch64_trcssccrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-58-TRCSSCCR-n---Trace-Single-shot-Comparator-Control-Register--n---n---0---7?lang=en#reg_aarch64_trcssccrn">TRCSSCCR&lt;n&gt;</a>.RST == 0 then:</p>
<ul>
<li>There is only one match and no more matches are possible.</li>
<li>Software must reset this field to 0 to re-enable the Single-shot Comparator Control.</li>
</ul></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_trcsscsr_fieldset_0_pending">PENDING, bit \[30\]</span>  
Single-shot pending status. The Single-shot Comparator Control fired while the resources were in the Paused state.

| **PENDING** | **Meaning**                       |
|-------------|-----------------------------------|
| `'0'`       | No match has occurred.            |
| `'1'`       | One or more matches has occurred. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_AArch64_TRCSSCSR_fieldset_0_Reserved">Bits \[29:4\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_trcsscsr_fieldset_0_pc">PC, bit \[3\]</span>  
PE Comparator Input support. Indicates if the Single-shot Comparator Control supports PE Comparator Inputs.

| **PC** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|--------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`  | This Single-shot Comparator Control does not support PE Comparator Inputs. Selecting any PE Comparator Inputs using the associated <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-60-TRCSSPCICR-n---Trace-Single-shot-Processing-Element-Comparator-Input-Control-Register--n---n---0---7?lang=en#reg_aarch64_trcsspcicrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-60-TRCSSPCICR-n---Trace-Single-shot-Processing-Element-Comparator-Input-Control-Register--n---n---0---7?lang=en#reg_aarch64_trcsspcicrn">TRCSSPCICR&lt;n&gt;</a> results in <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of the Single-shot Comparator Control resource. The Single-shot Comparator Control might match unexpectedly or might not match. |
| `'1'`  | This Single-shot Comparator Control supports PE Comparator Inputs.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |

Access to this field is RO.

<!-- -->

<span id="field_aarch64_trcsscsr_fieldset_0_dv">DV, bit \[2\]</span>  
Data value comparator support. Data value comparisons are not implemented in ETE and are reserved for other trace architectures. Allocated in other trace architectures.

| **DV** | **Meaning**                                                                  |
|--------|------------------------------------------------------------------------------|
| `'0'`  | This Single-shot Comparator Control does not support data value comparisons. |
| `'1'`  | This Single-shot Comparator Control supports data value comparisons.         |

When FEAT_ETE is implemented, the only permitted value is 0.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_trcsscsr_fieldset_0_da">DA, bit \[1\]</span>  
Data Address Comparator support. Data address comparisons are not implemented in ETE and are reserved for other trace architectures. Allocated in other trace architectures.

| **DA** | **Meaning**                                                                    |
|--------|--------------------------------------------------------------------------------|
| `'0'`  | This Single-shot Comparator Control does not support data address comparisons. |
| `'1'`  | This Single-shot Comparator Control supports data address comparisons.         |

When FEAT_ETE is implemented, the only permitted value is 0.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_trcsscsr_fieldset_0_inst">INST, bit \[0\]</span>  
Instruction Address Comparator support. Indicates if the Single-shot Comparator Control supports instruction address comparisons.

| **INST** | **Meaning**                                                                           |
|----------|---------------------------------------------------------------------------------------|
| `'0'`    | This Single-shot Comparator Control does not support instruction address comparisons. |
| `'1'`    | This Single-shot Comparator Control supports instruction address comparisons.         |

When FEAT_ETE is implemented, the only permitted value is 1.

Access to this field is RO.

###### Accessing TRCSSCSR\<n\>

Must be programmed if <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn">TRCRSCTLR&lt;a&gt;</a>.GROUP == `'0011'` and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn">TRCRSCTLR&lt;a&gt;</a>.SINGLE_SHOT\[n\] == 1.

If the trace unit is not in the Idle state it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether writes to this register are ignored.

Reads from this register might return an <span class="small">UNKNOWN</span> value if the trace unit is not in either of the Idle or Stable states.

The register with index n is accessed using the encoding with index m, when n == m.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, TRCSSCSR<m> ; Where m = 0-7`

| **op0** | **op1** | **CRn**  | **CRm**       | **op2** |
|---------|---------|----------|---------------|---------|
| `'10'`  | `'001'` | `'0001'` | `'1'::m[2:0]` | `'010'` |

    let m:integer = UInt(CRm[2:0]);

    if !(IsFeatureImplemented(FEAT_ETE) && IsFeatureImplemented(FEAT_TRC_SR)) then
        Undefined();
    elsif m >= NUM_TRACE_SINGLE_SHOT_COMPARATOR_CONTROLS then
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
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().TRCSSCSRn == '1' then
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
            X{64}(t) = DirectReadTRCSSCSR(m);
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
            X{64}(t) = DirectReadTRCSSCSR(m);
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().TTA == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            X{64}(t) = DirectReadTRCSSCSR(m);
        end;
    end;

###### `MSR TRCSSCSR<m>, <Xt> ; Where m = 0-7`

| **op0** | **op1** | **CRn**  | **CRm**       | **op2** |
|---------|---------|----------|---------------|---------|
| `'10'`  | `'001'` | `'0001'` | `'1'::m[2:0]` | `'010'` |

    let m:integer = UInt(CRm[2:0]);

    if !(IsFeatureImplemented(FEAT_ETE) && IsFeatureImplemented(FEAT_TRC_SR)) then
        Undefined();
    elsif m >= NUM_TRACE_SINGLE_SHOT_COMPARATOR_CONTROLS then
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
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().TRCSSCSRn == '1' then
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
            DirectWriteTRCSSCSR(m, X{64}(t));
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
            DirectWriteTRCSSCSR(m, X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().TTA == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            DirectWriteTRCSSCSR(m, X{64}(t));
        end;
    end;
