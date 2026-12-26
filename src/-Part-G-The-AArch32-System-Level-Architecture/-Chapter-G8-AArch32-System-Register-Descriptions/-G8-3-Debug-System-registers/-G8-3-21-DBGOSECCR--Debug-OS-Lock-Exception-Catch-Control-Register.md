##### ​G8.3.21
DBGOSECCR, Debug OS Lock Exception Catch Control
Register

##### G8.3.21 DBGOSECCR, Debug OS Lock Exception Catch Control Register

The DBGOSECCR characteristics are:

Purpose  
Provides a mechanism for an operating system to access the contents of <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-27-EDECCR--External-Debug-Exception-Catch-Control-Register?lang=en#reg_ext_edeccr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-27-EDECCR--External-Debug-Exception-Catch-Control-Register?lang=en#reg_ext_edeccr">EDECCR</a> that are otherwise invisible to software, so it can save/restore the contents of <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-27-EDECCR--External-Debug-Exception-Catch-Control-Register?lang=en#reg_ext_edeccr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-27-EDECCR--External-Debug-Exception-Catch-Control-Register?lang=en#reg_ext_edeccr">EDECCR</a> over powerdown on behalf of the external debugger.

<!-- -->

Configuration  
AArch32 System register DBGOSECCR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-26-OSECCR-EL1--OS-Lock-Exception-Catch-Control-Register?lang=en#reg_aarch64_oseccr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-26-OSECCR-EL1--OS-Lock-Exception-Catch-Control-Register?lang=en#reg_aarch64_oseccr_el1">OSECCR_EL1[31:0]</a>.

AArch32 System register DBGOSECCR bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-27-EDECCR--External-Debug-Exception-Catch-Control-Register?lang=en#reg_ext_edeccr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-27-EDECCR--External-Debug-Exception-Catch-Control-Register?lang=en#reg_ext_edeccr">EDECCR[31:0]</a>.

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to DBGOSECCR are <span class="small">UNDEFINED</span>.

If <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-23-DBGOSLSR--Debug-OS-Lock-Status-Register?lang=en#reg_aarch32_dbgoslsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-23-DBGOSLSR--Debug-OS-Lock-Status-Register?lang=en#reg_aarch32_dbgoslsr">DBGOSLSR</a>.OSLK == 0 then DBGOSECCR returns an <span class="small">UNKNOWN</span> value on reads and ignores writes.

<!-- -->

Attributes  
DBGOSECCR is a 32-bit register.

###### Field descriptions

<span id="fieldset_aarch32_dbgoseccr_fieldset_0">When DBGOSLSR.OSLK == `'1'`:</span>  
<div id="aarch32_dbgoseccr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a4fb?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a4fb" />

</div>

<span id="field_aarch32_dbgoseccr_fieldset_0_edeccr">EDECCR, bits \[31:0\]</span>  
Used for save/restore to <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-27-EDECCR--External-Debug-Exception-Catch-Control-Register?lang=en#reg_ext_edeccr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-27-EDECCR--External-Debug-Exception-Catch-Control-Register?lang=en#reg_ext_edeccr">EDECCR</a> over powerdown.

Reads or writes to this field are indirect accesses to <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-27-EDECCR--External-Debug-Exception-Catch-Control-Register?lang=en#reg_ext_edeccr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-27-EDECCR--External-Debug-Exception-Catch-Control-Register?lang=en#reg_ext_edeccr">EDECCR</a>.

The reset behavior of this field is:

- On a Cold reset, this field resets to the expression `0x00`.

###### Accessing DBGOSECCR

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1110'`   | `'000'`  | `'0000'` | `'0110'` | `'010'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && MDCR_EL2().[TDE,TDA] != '00' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x05);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HDCR().[TDE,TDA] != '00' then
            AArch32_TakeHypTrapException(0x05);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x05);
            end;
        elsif DBGOSLSR().OSLK == '0' then
            R(t) = ARBITRARY:bits(32);
        else
            R(t) = DirectReadDBGOSECCR();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x05);
            end;
        elsif DBGOSLSR().OSLK == '0' then
            R(t) = ARBITRARY:bits(32);
        else
            R(t) = DirectReadDBGOSECCR();
        end;
    elsif PSTATE.EL == EL3 then
        if DBGOSLSR().OSLK == '0' then
            R(t) = ARBITRARY:bits(32);
        else
            R(t) = DirectReadDBGOSECCR();
        end;
    end;

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1110'`   | `'000'`  | `'0000'` | `'0110'` | `'010'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && MDCR_EL2().[TDE,TDA] != '00' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x05);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HDCR().[TDE,TDA] != '00' then
            AArch32_TakeHypTrapException(0x05);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x05);
            end;
        elsif DBGOSLSR().OSLK == '0' then
            return;
        else
            DirectWriteDBGOSECCR(R(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x05);
            end;
        elsif DBGOSLSR().OSLK == '0' then
            return;
        else
            DirectWriteDBGOSECCR(R(t));
        end;
    elsif PSTATE.EL == EL3 then
        if DBGOSLSR().OSLK == '0' then
            return;
        else
            DirectWriteDBGOSECCR(R(t));
        end;
    end;
