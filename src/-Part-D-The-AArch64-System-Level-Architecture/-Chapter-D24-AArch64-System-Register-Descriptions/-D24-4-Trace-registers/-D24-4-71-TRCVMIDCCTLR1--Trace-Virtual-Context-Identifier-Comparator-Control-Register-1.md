##### ​D24.4.71
TRCVMIDCCTLR1, Trace Virtual Context Identifier Comparator
Control Register 1

##### D24.4.71 TRCVMIDCCTLR1, Trace Virtual Context Identifier Comparator Control Register 1

The TRCVMIDCCTLR1 characteristics are:

Purpose  
Virtual Context Identifier Comparator mask values for the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-72-TRCVMIDCVR-n---Trace-Virtual-Context-Identifier-Comparator-Value-Register--n---n---0---7?lang=en#reg_aarch64_trcvmidcvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-72-TRCVMIDCVR-n---Trace-Virtual-Context-Identifier-Comparator-Value-Register--n---n---0---7?lang=en#reg_aarch64_trcvmidcvrn">TRCVMIDCVR&lt;n&gt;</a> registers, where n=4-7.

<!-- -->

Configuration  
AArch64 System register TRCVMIDCCTLR1 bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-80-TRCVMIDCCTLR1--Trace-Virtual-Context-Identifier-Comparator-Control-Register-1?lang=en#reg_ext_trcvmidcctlr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-80-TRCVMIDCCTLR1--Trace-Virtual-Context-Identifier-Comparator-Control-Register-1?lang=en#reg_ext_trcvmidcctlr1">TRCVMIDCCTLR1[31:0]</a>.

This register is present only when FEAT_ETE is implemented, System register access to the trace unit registers is implemented, UInt(TRCIDR4.NUMVMIDC) \> `0x4`, and UInt(TRCIDR2.VMIDSIZE) \> 0. Otherwise, direct accesses to TRCVMIDCCTLR1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
TRCVMIDCCTLR1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_trcvmidcctlr1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a50b?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a50b" />

</div>

<span id="field_aarch64_trcvmidcctlr1_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trcvmidcctlr1_fieldset_0_comp7m">COMP7\[\<m\>\], bit \[m+24\], for m = 7 to 0</span>  
<span id="field_aarch64_trcvmidcctlr1_fieldset_0_comp7m_comp7m">When UInt(TRCIDR4.NUMVMIDC) \> 7:</span>  
TRCVMIDCVR7 mask control. Specifies the mask value that the trace unit applies to TRCVMIDCVR7. Each bit in this field corresponds to a byte in TRCVMIDCVR7.

| **COMP7\[\<m\>\]** | **Meaning**                                                                                                      |
|--------------------|------------------------------------------------------------------------------------------------------------------|
| `'0'`              | The trace unit includes TRCVMIDCVR7\[(m×8+7):(m×8)\] when it performs the Virtual context identifier comparison. |
| `'1'`              | The trace unit ignores TRCVMIDCVR7\[(m×8+7):(m×8)\] when it performs the Virtual context identifier comparison.  |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When m \>= UInt(TRCIDR2.VMIDSIZE), access to this field is <span class="small">RES0</span>.
- Otherwise, access to this field is RW.

<span id="field_aarch64_trcvmidcctlr1_fieldset_0_comp7m_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trcvmidcctlr1_fieldset_0_comp6m">COMP6\[\<m\>\], bit \[m+16\], for m = 7 to 0</span>  
<span id="field_aarch64_trcvmidcctlr1_fieldset_0_comp6m_comp6m">When UInt(TRCIDR4.NUMVMIDC) \> 6:</span>  
TRCVMIDCVR6 mask control. Specifies the mask value that the trace unit applies to TRCVMIDCVR6. Each bit in this field corresponds to a byte in TRCVMIDCVR6.

| **COMP6\[\<m\>\]** | **Meaning**                                                                                                      |
|--------------------|------------------------------------------------------------------------------------------------------------------|
| `'0'`              | The trace unit includes TRCVMIDCVR6\[(m×8+7):(m×8)\] when it performs the Virtual context identifier comparison. |
| `'1'`              | The trace unit ignores TRCVMIDCVR6\[(m×8+7):(m×8)\] when it performs the Virtual context identifier comparison.  |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When m \>= UInt(TRCIDR2.VMIDSIZE), access to this field is <span class="small">RES0</span>.
- Otherwise, access to this field is RW.

<span id="field_aarch64_trcvmidcctlr1_fieldset_0_comp6m_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trcvmidcctlr1_fieldset_0_comp5m">COMP5\[\<m\>\], bit \[m+8\], for m = 7 to 0</span>  
<span id="field_aarch64_trcvmidcctlr1_fieldset_0_comp5m_comp5m">When UInt(TRCIDR4.NUMVMIDC) \> 5:</span>  
TRCVMIDCVR5 mask control. Specifies the mask value that the trace unit applies to TRCVMIDCVR5. Each bit in this field corresponds to a byte in TRCVMIDCVR5.

| **COMP5\[\<m\>\]** | **Meaning**                                                                                                      |
|--------------------|------------------------------------------------------------------------------------------------------------------|
| `'0'`              | The trace unit includes TRCVMIDCVR5\[(m×8+7):(m×8)\] when it performs the Virtual context identifier comparison. |
| `'1'`              | The trace unit ignores TRCVMIDCVR5\[(m×8+7):(m×8)\] when it performs the Virtual context identifier comparison.  |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When m \>= UInt(TRCIDR2.VMIDSIZE), access to this field is <span class="small">RES0</span>.
- Otherwise, access to this field is RW.

<span id="field_aarch64_trcvmidcctlr1_fieldset_0_comp5m_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trcvmidcctlr1_fieldset_0_comp4m">COMP4\[\<m\>\], bit \[m\], for m = 7 to 0</span>  
<span id="field_aarch64_trcvmidcctlr1_fieldset_0_comp4m_comp4m">When UInt(TRCIDR4.NUMVMIDC) \> 4:</span>  
TRCVMIDCVR4 mask control. Specifies the mask value that the trace unit applies to TRCVMIDCVR4. Each bit in this field corresponds to a byte in TRCVMIDCVR4.

| **COMP4\[\<m\>\]** | **Meaning**                                                                                                      |
|--------------------|------------------------------------------------------------------------------------------------------------------|
| `'0'`              | The trace unit includes TRCVMIDCVR4\[(m×8+7):(m×8)\] when it performs the Virtual context identifier comparison. |
| `'1'`              | The trace unit ignores TRCVMIDCVR4\[(m×8+7):(m×8)\] when it performs the Virtual context identifier comparison.  |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When m \>= UInt(TRCIDR2.VMIDSIZE), access to this field is <span class="small">RES0</span>.
- Otherwise, access to this field is RW.

<span id="field_aarch64_trcvmidcctlr1_fieldset_0_comp4m_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing TRCVMIDCCTLR1

If software uses the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-72-TRCVMIDCVR-n---Trace-Virtual-Context-Identifier-Comparator-Value-Register--n---n---0---7?lang=en#reg_aarch64_trcvmidcvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-72-TRCVMIDCVR-n---Trace-Virtual-Context-Identifier-Comparator-Value-Register--n---n---0---7?lang=en#reg_aarch64_trcvmidcvrn">TRCVMIDCVR&lt;n&gt;</a> registers, where n=4-7, then it must program this register.

If software sets a mask bit to 1 then it must program the relevant byte in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-72-TRCVMIDCVR-n---Trace-Virtual-Context-Identifier-Comparator-Value-Register--n---n---0---7?lang=en#reg_aarch64_trcvmidcvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-72-TRCVMIDCVR-n---Trace-Virtual-Context-Identifier-Comparator-Value-Register--n---n---0---7?lang=en#reg_aarch64_trcvmidcvrn">TRCVMIDCVR&lt;n&gt;</a> to `0x00`.

If any bit is 1 and the relevant byte in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-72-TRCVMIDCVR-n---Trace-Virtual-Context-Identifier-Comparator-Value-Register--n---n---0---7?lang=en#reg_aarch64_trcvmidcvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-72-TRCVMIDCVR-n---Trace-Virtual-Context-Identifier-Comparator-Value-Register--n---n---0---7?lang=en#reg_aarch64_trcvmidcvrn">TRCVMIDCVR&lt;n&gt;</a> is not `0x00`, the behavior of the Virtual Context Identifier Comparator is <span class="small">CONSTRAINED UNPREDICTABLE</span>. In this scenario the comparator might match unexpectedly or might not match.

If the trace unit is not in the Idle state it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether writes to this register are ignored.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, TRCVMIDCCTLR1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'001'` | `'0011'` | `'0011'` | `'010'` |

    if !(IsFeatureImplemented(FEAT_ETE) && IsFeatureImplemented(FEAT_TRC_SR) && UInt(TRCIDR4().NUMVMIDC) > 0x4 && UInt(TRCIDR2().VMIDSIZE) > 0) then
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
            X{64}(t) = DirectReadTRCVMIDCCTLR1();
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
            X{64}(t) = DirectReadTRCVMIDCCTLR1();
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().TTA == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            X{64}(t) = DirectReadTRCVMIDCCTLR1();
        end;
    end;

###### `MSR TRCVMIDCCTLR1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'001'` | `'0011'` | `'0011'` | `'010'` |

    if !(IsFeatureImplemented(FEAT_ETE) && IsFeatureImplemented(FEAT_TRC_SR) && UInt(TRCIDR4().NUMVMIDC) > 0x4 && UInt(TRCIDR2().VMIDSIZE) > 0) then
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
            DirectWriteTRCVMIDCCTLR1(X{64}(t));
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
            DirectWriteTRCVMIDCCTLR1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().TTA == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            DirectWriteTRCVMIDCCTLR1(X{64}(t));
        end;
    end;
