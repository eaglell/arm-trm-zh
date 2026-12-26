##### ​G8.6.3
ERRSELR, Error Record Select Register

##### G8.6.3 ERRSELR, Error Record Select Register

The ERRSELR characteristics are:

Purpose  
Selects an error record to be accessed through the Error Record System registers.

<!-- -->

Configuration  
AArch32 System register ERRSELR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-3-ERRSELR-EL1--Error-Record-Select-Register?lang=en#reg_aarch64_errselr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-3-ERRSELR-EL1--Error-Record-Select-Register?lang=en#reg_aarch64_errselr_el1">ERRSELR_EL1[31:0]</a>.

This register is present only when FEAT_RAS is implemented and FEAT_AA32EL1 is implemented. Otherwise, direct accesses to ERRSELR are <span class="small">UNDEFINED</span>.

If <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-2-ERRIDR--Error-Record-ID-Register?lang=en#reg_aarch32_erridr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-2-ERRIDR--Error-Record-ID-Register?lang=en#reg_aarch32_erridr">ERRIDR</a> indicates that zero error records are implemented, then it is <span class="small">IMPLEMENTATION DEFINED</span> whether ERRSELR is <span class="small">UNDEFINED</span> or <span class="small">RES0</span>.

<!-- -->

Attributes  
ERRSELR is a 32-bit register.

###### Field descriptions

<div id="aarch32_errselr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ad18?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ad18" />

</div>

<span id="field_aarch32_errselr_fieldset_0_reserved">Bits \[31:16\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_errselr_fieldset_0_sel">SEL, bits \[15:0\]</span>  
Selects the error record accessed through the ERX registers.

For example, if ERRSELR.SEL is `0x0004`, then direct reads and writes of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-18-ERXSTATUS--Selected-Error-Record-Primary-Status-Register?lang=en#reg_aarch32_erxstatus" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-18-ERXSTATUS--Selected-Error-Record-Primary-Status-Register?lang=en#reg_aarch32_erxstatus">ERXSTATUS</a> access ERR4STATUS.

If ERRSELR.SEL is greater than or equal to <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-2-ERRIDR--Error-Record-ID-Register?lang=en#reg_aarch32_erridr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-2-ERRIDR--Error-Record-ID-Register?lang=en#reg_aarch32_erridr">ERRIDR</a>.NUM, then all of the following apply:

- The value read back from ERRSELR.SEL is <span class="small">UNKNOWN</span>.
- One of the following occurs:
  - An <span class="small">UNKNOWN</span> error record is selected.
  - The ERX\* registers are RAZ/WI.
  - ERX\* register reads and writes are NOPs.
  - ERX\* register reads and writes are <span class="small">UNDEFINED</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing ERRSELR

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0101'` | `'0011'` | `'001'`  |

    if !(IsFeatureImplemented(FEAT_RAS) && IsFeatureImplemented(FEAT_AA32EL1)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && SCR_EL3().TERR == '1' then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && SCR().TERR == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T5 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T5 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && EffectiveHCR_EL2_TERR() == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR2().TERR == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && EffectiveSCR_EL3_TERR() == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x03);
            end;
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && PSTATE.M != M32_Monitor && SCR().TERR == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch32_TakeMonitorTrapException();
            end;
        else
            R(t) = DirectReadERRSELR();
        end;
    elsif PSTATE.EL == EL2 then
        if !ELUsingAArch32(EL3) && EffectiveSCR_EL3_TERR() == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x03);
            end;
        elsif HaveEL(EL3) && ELUsingAArch32(EL3) && SCR().TERR == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch32_TakeMonitorTrapException();
            end;
        else
            R(t) = DirectReadERRSELR();
        end;
    elsif PSTATE.EL == EL3 then
        if PSTATE.M != M32_Monitor && SCR().TERR == '1' then
            AArch32_TakeMonitorTrapException();
        else
            R(t) = DirectReadERRSELR();
        end;
    end;

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0101'` | `'0011'` | `'001'`  |

    if !(IsFeatureImplemented(FEAT_RAS) && IsFeatureImplemented(FEAT_AA32EL1)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && SCR_EL3().TERR == '1' then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && SCR_EL3().TWERR == '1' then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && SCR().TERR == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T5 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T5 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && EffectiveHCR_EL2_TERR() == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR2().TERR == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && EffectiveSCR_EL3_TERR() == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x03);
            end;
        elsif IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && IsFeatureImplemented(FEAT_RASv2) && EffectiveSCR_EL3_TWERR() == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x03);
            end;
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && PSTATE.M != M32_Monitor && SCR().TERR == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch32_TakeMonitorTrapException();
            end;
        else
            DirectWriteERRSELR(R(t));
        end;
    elsif PSTATE.EL == EL2 then
        if !ELUsingAArch32(EL3) && EffectiveSCR_EL3_TERR() == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x03);
            end;
        elsif !ELUsingAArch32(EL3) && IsFeatureImplemented(FEAT_RASv2) && EffectiveSCR_EL3_TWERR() == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x03);
            end;
        elsif HaveEL(EL3) && ELUsingAArch32(EL3) && SCR().TERR == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch32_TakeMonitorTrapException();
            end;
        else
            DirectWriteERRSELR(R(t));
        end;
    elsif PSTATE.EL == EL3 then
        if PSTATE.M != M32_Monitor && SCR().TERR == '1' then
            AArch32_TakeMonitorTrapException();
        else
            DirectWriteERRSELR(R(t));
        end;
    end;
