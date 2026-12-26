##### ​G8.3.17
DBGDTRRXint, Debug Data Transfer Register, Receive

##### G8.3.17 DBGDTRRXint, Debug Data Transfer Register, Receive

The DBGDTRRXint characteristics are:

Purpose  
Transfers data from an external debugger to the PE. For example, it is used by a debugger transferring commands and data to a debug target. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-6-DBGDTR-EL0--Debug-Data-Transfer-Register--half-duplex?lang=en#reg_aarch64_dbgdtr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-6-DBGDTR-EL0--Debug-Data-Transfer-Register--half-duplex?lang=en#reg_aarch64_dbgdtr_el0">DBGDTR_EL0</a> for additional architectural mappings. It is a component of the Debug Communications Channel.

<!-- -->

Configuration  
AArch32 System register DBGDTRRXint bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-7-DBGDTRRX-EL0--Debug-Data-Transfer-Register--Receive?lang=en#reg_aarch64_dbgdtrrx_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-7-DBGDTRRX-EL0--Debug-Data-Transfer-Register--Receive?lang=en#reg_aarch64_dbgdtrrx_el0">DBGDTRRX_EL0[31:0]</a>.

AArch32 System register DBGDTRRXint bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-6-DBGDTRRX-EL0--Debug-Data-Transfer-Register--Receive?lang=en#reg_ext_dbgdtrrx_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-6-DBGDTRRX-EL0--Debug-Data-Transfer-Register--Receive?lang=en#reg_ext_dbgdtrrx_el0">DBGDTRRX_EL0[31:0]</a>.

This register is present only when FEAT_AA32 is implemented. Otherwise, direct accesses to DBGDTRRXint are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
DBGDTRRXint is a 32-bit register.

###### Field descriptions

<div id="aarch32_dbgdtrrxint_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b1c7?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b1c7" />

</div>

<span id="field_aarch32_dbgdtrrxint_fieldset_0_dtrrx">DTRRX, bits \[31:0\]</span>  
Update DTRRX.

Reads of this register:

- If RXfull is 1, return the last value written to DTRRX.

- If RXfull is 0, return an <span class="small">UNKNOWN</span> value.

After the read, RXfull is cleared to 0.

For the full behavior of the Debug Communications Channel, see <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H4-The-Debug-Communication-Channel-and-Instruction-Transfer-Register?lang=en#babhhaae" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H4-The-Debug-Communication-Channel-and-Instruction-Transfer-Register?lang=en#babhhaae">‘The Debug Communication Channel and Instruction Transfer Register’</a>.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing DBGDTRRXint

Data can be stored to memory from this register using <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-217-STC?lang=en#isa_stc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-217-STC?lang=en#isa_stc">STC</a>.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1110'`   | `'000'`  | `'0000'` | `'0101'` | `'000'`  |

    if !IsFeatureImplemented(FEAT_AA32) then
        Undefined();
    elsif Halted() then
        R(t) = Read_DBGDTR_EL0{32}();
    elsif PSTATE.EL == EL0 then
        if IsFeatureImplemented(FEAT_AA64EL1) && !ELUsingAArch32(EL1) && MDSCR_EL1().TDCC == '1' then
            AArch64_AArch32SystemAccessTraptoEL1orEL2(0x05);
        elsif IsFeatureImplemented(FEAT_AA32EL1) && ELUsingAArch32(EL1) && DBGDSCRext().UDCCdis == '1' then
            if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TGE == '1' then
                AArch64_AArch32SystemAccessTrap(EL2, 0x05);
            elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TGE == '1' then
                AArch32_TakeHypTrapException(0x00);
            else
                Undefined();
            end;
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && IsFeatureImplemented(FEAT_FGT) && MDCR_EL2().TDCC == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x05);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && IsFeatureImplemented(FEAT_FGT) && HDCR().TDCC == '1' then
            AArch32_TakeHypTrapException(0x05);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && (EffectiveTGEforEL0Traps() == '1' || MDCR_EL2().[TDE,TDA] != '00') then
            AArch64_AArch32SystemAccessTrap(EL2, 0x05);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && (HCR().TGE == '1' || HDCR().[TDE,TDA] != '00') then
            AArch32_TakeHypTrapException(0x05);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && IsFeatureImplemented(FEAT_FGT) && MDCR_EL3().TDCC == '1' then
            AArch64_AArch32SystemAccessTrap(EL3, 0x05);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && SDCR().TDCC == '1' then
            AArch32_TakeMonitorTrapException();
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
            AArch64_AArch32SystemAccessTrap(EL3, 0x05);
        else
            R(t) = Read_DBGDTR_EL0{32}();
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && IsFeatureImplemented(FEAT_FGT) && MDCR_EL2().TDCC == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x05);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HDCR().TDCC == '1' then
            AArch32_TakeHypTrapException(0x05);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && MDCR_EL2().[TDE,TDA] != '00' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x05);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HDCR().[TDE,TDA] != '00' then
            AArch32_TakeHypTrapException(0x05);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && IsFeatureImplemented(FEAT_FGT) && MDCR_EL3().TDCC == '1' then
            AArch64_AArch32SystemAccessTrap(EL3, 0x05);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && SDCR().TDCC == '1' then
            AArch32_TakeMonitorTrapException();
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
            AArch64_AArch32SystemAccessTrap(EL3, 0x05);
        else
            R(t) = Read_DBGDTR_EL0{32}();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && IsFeatureImplemented(FEAT_FGT) && MDCR_EL3().TDCC == '1' then
            AArch64_AArch32SystemAccessTrap(EL3, 0x05);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && SDCR().TDCC == '1' then
            AArch32_TakeMonitorTrapException();
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
            AArch64_AArch32SystemAccessTrap(EL3, 0x05);
        else
            R(t) = Read_DBGDTR_EL0{32}();
        end;
    elsif PSTATE.EL == EL3 then
        if PSTATE.M != M32_Monitor && SDCR().TDCC == '1' then
            AArch32_TakeMonitorTrapException();
        else
            R(t) = Read_DBGDTR_EL0{32}();
        end;
    end;

###### `STC{<c>}{<q>} <coproc>, <CRd>, <addressing_mode>`

| **coproc** | **CRd**  |
|------------|----------|
| `'1110'`   | `'0101'` |

    if !IsFeatureImplemented(FEAT_AA32) then
        Undefined();
    elsif Halted() then
        MemA{32}(address) = Read_DBGDTR_EL0{32}();
    elsif PSTATE.EL == EL0 then
        if IsFeatureImplemented(FEAT_AA64EL1) && !ELUsingAArch32(EL1) && MDSCR_EL1().TDCC == '1' then
            AArch64_AArch32SystemAccessTraptoEL1orEL2(0x06);
        elsif IsFeatureImplemented(FEAT_AA32EL1) && ELUsingAArch32(EL1) && DBGDSCRext().UDCCdis == '1' then
            if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TGE == '1' then
                AArch64_AArch32SystemAccessTrap(EL2, 0x06);
            elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TGE == '1' then
                AArch32_TakeHypTrapException(0x00);
            else
                Undefined();
            end;
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && IsFeatureImplemented(FEAT_FGT) && MDCR_EL2().TDCC == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x06);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && IsFeatureImplemented(FEAT_FGT) && HDCR().TDCC == '1' then
            AArch32_TakeHypTrapException(0x06);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && (EffectiveTGEforEL0Traps() == '1' || MDCR_EL2().[TDE,TDA] != '00') then
            AArch64_AArch32SystemAccessTrap(EL2, 0x06);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && (HCR().TGE == '1' || HDCR().[TDE,TDA] != '00') then
            AArch32_TakeHypTrapException(0x06);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && IsFeatureImplemented(FEAT_FGT) && MDCR_EL3().TDCC == '1' then
            AArch64_AArch32SystemAccessTrap(EL3, 0x06);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && SDCR().TDCC == '1' then
            AArch32_TakeMonitorTrapException();
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
            AArch64_AArch32SystemAccessTrap(EL3, 0x06);
        else
            MemA{32}(address) = Read_DBGDTR_EL0{32}();
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && IsFeatureImplemented(FEAT_FGT) && MDCR_EL2().TDCC == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x06);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HDCR().TDCC == '1' then
            AArch32_TakeHypTrapException(0x06);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && MDCR_EL2().[TDE,TDA] != '00' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x06);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HDCR().[TDE,TDA] != '00' then
            AArch32_TakeHypTrapException(0x06);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && IsFeatureImplemented(FEAT_FGT) && MDCR_EL3().TDCC == '1' then
            AArch64_AArch32SystemAccessTrap(EL3, 0x06);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && SDCR().TDCC == '1' then
            AArch32_TakeMonitorTrapException();
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
            AArch64_AArch32SystemAccessTrap(EL3, 0x06);
        else
            MemA{32}(address) = Read_DBGDTR_EL0{32}();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && IsFeatureImplemented(FEAT_FGT) && MDCR_EL3().TDCC == '1' then
            AArch64_AArch32SystemAccessTrap(EL3, 0x06);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && SDCR().TDCC == '1' then
            AArch32_TakeMonitorTrapException();
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
            AArch64_AArch32SystemAccessTrap(EL3, 0x06);
        else
            MemA{32}(address) = Read_DBGDTR_EL0{32}();
        end;
    elsif PSTATE.EL == EL3 then
        if PSTATE.M != M32_Monitor && SDCR().TDCC == '1' then
            AArch32_TakeMonitorTrapException();
        else
            MemA{32}(address) = Read_DBGDTR_EL0{32}();
        end;
    end;
