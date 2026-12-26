##### ​D24.4.17
TRCCIDCCTLR0, Trace Context Identifier Comparator Control
Register 0

##### D24.4.17 TRCCIDCCTLR0, Trace Context Identifier Comparator Control Register 0

The TRCCIDCCTLR0 characteristics are:

Purpose  
Contains Context identifier mask values for the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-19-TRCCIDCVR-n---Trace-Context-Identifier-Comparator-Value-Registers--n---n---0---7?lang=en#reg_aarch64_trccidcvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-19-TRCCIDCVR-n---Trace-Context-Identifier-Comparator-Value-Registers--n---n---0---7?lang=en#reg_aarch64_trccidcvrn">TRCCIDCVR&lt;n&gt;</a> registers, for n = 0 to 3.

<!-- -->

Configuration  
AArch64 System register TRCCIDCCTLR0 bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-7-TRCCIDCCTLR0--Trace-Context-Identifier-Comparator-Control-Register-0?lang=en#reg_ext_trccidcctlr0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-7-TRCCIDCCTLR0--Trace-Context-Identifier-Comparator-Control-Register-0?lang=en#reg_ext_trccidcctlr0">TRCCIDCCTLR0[31:0]</a>.

This register is present only when FEAT_ETE is implemented, System register access to the trace unit registers is implemented, UInt(TRCIDR4.NUMCIDC) \> `0x0`, and UInt(TRCIDR2.CIDSIZE) \> 0. Otherwise, direct accesses to TRCCIDCCTLR0 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
TRCCIDCCTLR0 is a 64-bit register.

###### Field descriptions

<div id="aarch64_trccidcctlr0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed897e5?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed897e5" />

</div>

<span id="field_aarch64_trccidcctlr0_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trccidcctlr0_fieldset_0_comp3m">COMP3\[\<m\>\], bit \[m+24\], for m = 7 to 0</span>  
<span id="field_aarch64_trccidcctlr0_fieldset_0_comp3m_comp3m">When UInt(TRCIDR4.NUMCIDC) \> 3:</span>  
TRCCIDCVR3 mask control. Specifies the mask value that the trace unit applies to TRCCIDCVR3. Each bit in this field corresponds to a byte in TRCCIDCVR3.

| **COMP3\[\<m\>\]** | **Meaning**                                                                                             |
|--------------------|---------------------------------------------------------------------------------------------------------|
| `'0'`              | The trace unit includes TRCCIDCVR3\[(m×8+7):(m×8)\] when it performs the Context identifier comparison. |
| `'1'`              | The trace unit ignores TRCCIDCVR3\[(m×8+7):(m×8)\] when it performs the Context identifier comparison.  |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When m \>= UInt(TRCIDR2.CIDSIZE), access to this field is <span class="small">RES0</span>.
- Otherwise, access to this field is RW.

<span id="field_aarch64_trccidcctlr0_fieldset_0_comp3m_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trccidcctlr0_fieldset_0_comp2m">COMP2\[\<m\>\], bit \[m+16\], for m = 7 to 0</span>  
<span id="field_aarch64_trccidcctlr0_fieldset_0_comp2m_comp2m">When UInt(TRCIDR4.NUMCIDC) \> 2:</span>  
TRCCIDCVR2 mask control. Specifies the mask value that the trace unit applies to TRCCIDCVR2. Each bit in this field corresponds to a byte in TRCCIDCVR2.

| **COMP2\[\<m\>\]** | **Meaning**                                                                                             |
|--------------------|---------------------------------------------------------------------------------------------------------|
| `'0'`              | The trace unit includes TRCCIDCVR2\[(m×8+7):(m×8)\] when it performs the Context identifier comparison. |
| `'1'`              | The trace unit ignores TRCCIDCVR2\[(m×8+7):(m×8)\] when it performs the Context identifier comparison.  |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When m \>= UInt(TRCIDR2.CIDSIZE), access to this field is <span class="small">RES0</span>.
- Otherwise, access to this field is RW.

<span id="field_aarch64_trccidcctlr0_fieldset_0_comp2m_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trccidcctlr0_fieldset_0_comp1m">COMP1\[\<m\>\], bit \[m+8\], for m = 7 to 0</span>  
<span id="field_aarch64_trccidcctlr0_fieldset_0_comp1m_comp1m">When UInt(TRCIDR4.NUMCIDC) \> 1:</span>  
TRCCIDCVR1 mask control. Specifies the mask value that the trace unit applies to TRCCIDCVR1. Each bit in this field corresponds to a byte in TRCCIDCVR1.

| **COMP1\[\<m\>\]** | **Meaning**                                                                                             |
|--------------------|---------------------------------------------------------------------------------------------------------|
| `'0'`              | The trace unit includes TRCCIDCVR1\[(m×8+7):(m×8)\] when it performs the Context identifier comparison. |
| `'1'`              | The trace unit ignores TRCCIDCVR1\[(m×8+7):(m×8)\] when it performs the Context identifier comparison.  |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When m \>= UInt(TRCIDR2.CIDSIZE), access to this field is <span class="small">RES0</span>.
- Otherwise, access to this field is RW.

<span id="field_aarch64_trccidcctlr0_fieldset_0_comp1m_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trccidcctlr0_fieldset_0_comp0m">COMP0\[\<m\>\], bit \[m\], for m = 7 to 0</span>  
<span id="field_aarch64_trccidcctlr0_fieldset_0_comp0m_comp0m">When UInt(TRCIDR4.NUMCIDC) \> 0:</span>  
TRCCIDCVR0 mask control. Specifies the mask value that the trace unit applies to TRCCIDCVR0. Each bit in this field corresponds to a byte in TRCCIDCVR0.

| **COMP0\[\<m\>\]** | **Meaning**                                                                                             |
|--------------------|---------------------------------------------------------------------------------------------------------|
| `'0'`              | The trace unit includes TRCCIDCVR0\[(m×8+7):(m×8)\] when it performs the Context identifier comparison. |
| `'1'`              | The trace unit ignores TRCCIDCVR0\[(m×8+7):(m×8)\] when it performs the Context identifier comparison.  |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When m \>= UInt(TRCIDR2.CIDSIZE), access to this field is <span class="small">RES0</span>.
- Otherwise, access to this field is RW.

<span id="field_aarch64_trccidcctlr0_fieldset_0_comp0m_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing TRCCIDCCTLR0

If software uses the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-19-TRCCIDCVR-n---Trace-Context-Identifier-Comparator-Value-Registers--n---n---0---7?lang=en#reg_aarch64_trccidcvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-19-TRCCIDCVR-n---Trace-Context-Identifier-Comparator-Value-Registers--n---n---0---7?lang=en#reg_aarch64_trccidcvrn">TRCCIDCVR&lt;n&gt;</a> registers, for n = 0 to 3, then it must program this register.

If software sets a mask bit to 1 then it must program the relevant byte in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-19-TRCCIDCVR-n---Trace-Context-Identifier-Comparator-Value-Registers--n---n---0---7?lang=en#reg_aarch64_trccidcvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-19-TRCCIDCVR-n---Trace-Context-Identifier-Comparator-Value-Registers--n---n---0---7?lang=en#reg_aarch64_trccidcvrn">TRCCIDCVR&lt;n&gt;</a> to `0x00`.

If any bit is 1 and the relevant byte in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-19-TRCCIDCVR-n---Trace-Context-Identifier-Comparator-Value-Registers--n---n---0---7?lang=en#reg_aarch64_trccidcvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-19-TRCCIDCVR-n---Trace-Context-Identifier-Comparator-Value-Registers--n---n---0---7?lang=en#reg_aarch64_trccidcvrn">TRCCIDCVR&lt;n&gt;</a> is not `0x00`, the behavior of the Context Identifier Comparator is <span class="small">CONSTRAINED UNPREDICTABLE</span>. In this scenario the comparator might match unexpectedly or might not match.

If the trace unit is not in the Idle state it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether writes to this register are ignored.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, TRCCIDCCTLR0`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'001'` | `'0011'` | `'0000'` | `'010'` |

    if !(IsFeatureImplemented(FEAT_ETE) && IsFeatureImplemented(FEAT_TRC_SR) && UInt(TRCIDR4().NUMCIDC) > 0x0 && UInt(TRCIDR2().CIDSIZE) > 0) then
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
            X{64}(t) = DirectReadTRCCIDCCTLR0();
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
            X{64}(t) = DirectReadTRCCIDCCTLR0();
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().TTA == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            X{64}(t) = DirectReadTRCCIDCCTLR0();
        end;
    end;

###### `MSR TRCCIDCCTLR0, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'001'` | `'0011'` | `'0000'` | `'010'` |

    if !(IsFeatureImplemented(FEAT_ETE) && IsFeatureImplemented(FEAT_TRC_SR) && UInt(TRCIDR4().NUMCIDC) > 0x0 && UInt(TRCIDR2().CIDSIZE) > 0) then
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
            DirectWriteTRCCIDCCTLR0(X{64}(t));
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
            DirectWriteTRCCIDCCTLR0(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().TTA == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            DirectWriteTRCCIDCCTLR0(X{64}(t));
        end;
    end;
