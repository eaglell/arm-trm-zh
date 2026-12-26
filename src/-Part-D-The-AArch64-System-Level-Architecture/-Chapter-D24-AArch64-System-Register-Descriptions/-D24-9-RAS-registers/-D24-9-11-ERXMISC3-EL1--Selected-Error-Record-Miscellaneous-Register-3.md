##### ​D24.9.11
ERXMISC3_EL1, Selected Error Record Miscellaneous Register
3

##### D24.9.11 ERXMISC3_EL1, Selected Error Record Miscellaneous Register 3

The ERXMISC3_EL1 characteristics are:

Purpose  
Accesses ERR\<n\>MISC3 for the error record \<n\> selected by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-3-ERRSELR-EL1--Error-Record-Select-Register?lang=en#reg_aarch64_errselr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-3-ERRSELR-EL1--Error-Record-Select-Register?lang=en#reg_aarch64_errselr_el1">ERRSELR_EL1</a>.SEL.

<!-- -->

Configuration  
AArch64 System register ERXMISC3_EL1 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-16-ERXMISC6--Selected-Error-Record-Miscellaneous-Register-6?lang=en#reg_aarch32_erxmisc6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-16-ERXMISC6--Selected-Error-Record-Miscellaneous-Register-6?lang=en#reg_aarch32_erxmisc6">ERXMISC6[31:0]</a>.

AArch64 System register ERXMISC3_EL1 bits \[63:32\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-17-ERXMISC7--Selected-Error-Record-Miscellaneous-Register-7?lang=en#reg_aarch32_erxmisc7" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-17-ERXMISC7--Selected-Error-Record-Miscellaneous-Register-7?lang=en#reg_aarch32_erxmisc7">ERXMISC7[31:0]</a>.

This register is present only when FEAT_RASv1p1 is implemented. Otherwise, direct accesses to ERXMISC3_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
ERXMISC3_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_erxmisc3_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a1e2?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a1e2" />

</div>

<span id="field_aarch64_erxmisc3_el1_fieldset_0_errnmisc3">ERRnMISC3, bits \[63:0\]</span>  
ERXMISC3_EL1 accesses ERR\<n\>MISC3, where \<n\> is the value in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-3-ERRSELR-EL1--Error-Record-Select-Register?lang=en#reg_aarch64_errselr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-3-ERRSELR-EL1--Error-Record-Select-Register?lang=en#reg_aarch64_errselr_el1">ERRSELR_EL1</a>.SEL.

###### Accessing ERXMISC3_EL1

If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-2-ERRIDR-EL1--Error-Record-ID-Register?lang=en#reg_aarch64_erridr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-2-ERRIDR-EL1--Error-Record-ID-Register?lang=en#reg_aarch64_erridr_el1">ERRIDR_EL1</a>.NUM is `0x0000` or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-3-ERRSELR-EL1--Error-Record-Select-Register?lang=en#reg_aarch64_errselr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-3-ERRSELR-EL1--Error-Record-Select-Register?lang=en#reg_aarch64_errselr_el1">ERRSELR_EL1</a>.SEL is greater than or equal to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-2-ERRIDR-EL1--Error-Record-ID-Register?lang=en#reg_aarch64_erridr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-2-ERRIDR-EL1--Error-Record-ID-Register?lang=en#reg_aarch64_erridr_el1">ERRIDR_EL1</a>.NUM, then one of the following occurs:

- An <span class="small">UNKNOWN</span> error record is selected.
- ERXMISC3_EL1 is RAZ/WI.
- Direct reads and writes of ERXMISC3_EL1 are NOPs.
- Direct reads and writes of ERXMISC3_EL1 are <span class="small">UNDEFINED</span>.

ERR\<n\>MISC3 describes additional constraints that also apply when ERR\<n\>MISC3 is accessed through ERXMISC3_EL1.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, ERXMISC3_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0101'` | `'0101'` | `'011'` |

    if !IsFeatureImplemented(FEAT_RASv1p1) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().TERR == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_TERR() == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().ERXMISCn_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EffectiveSCR_EL3_TERR() == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = ERRMISC3(UInt(ERRSELR_EL1().SEL));
        end;
    elsif PSTATE.EL == EL2 then
        if EffectiveSCR_EL3_TERR() == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = ERRMISC3(UInt(ERRSELR_EL1().SEL));
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = ERRMISC3(UInt(ERRSELR_EL1().SEL));
    end;

###### `MSR ERXMISC3_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0101'` | `'0101'` | `'011'` |

    if !IsFeatureImplemented(FEAT_RASv1p1) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().TERR == '1' then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().TWERR == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_TERR() == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGWTR_EL2().ERXMISCn_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EffectiveSCR_EL3_TERR() == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif IsFeatureImplemented(FEAT_RASv2) && EffectiveSCR_EL3_TWERR() == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            ERRMISC3(UInt(ERRSELR_EL1().SEL)) = X{64}(t);
        end;
    elsif PSTATE.EL == EL2 then
        if EffectiveSCR_EL3_TERR() == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif IsFeatureImplemented(FEAT_RASv2) && EffectiveSCR_EL3_TWERR() == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            ERRMISC3(UInt(ERRSELR_EL1().SEL)) = X{64}(t);
        end;
    elsif PSTATE.EL == EL3 then
        ERRMISC3(UInt(ERRSELR_EL1().SEL)) = X{64}(t);
    end;
