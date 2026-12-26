##### ​D24.3.7
DBGDTRRX_EL0, Debug Data Transfer Register, Receive

##### D24.3.7 DBGDTRRX_EL0, Debug Data Transfer Register, Receive

The DBGDTRRX_EL0 characteristics are:

Purpose  
Transfers data from an external debugger to the PE. For example, it is used by a debugger transferring commands and data to a debug target. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-6-DBGDTR-EL0--Debug-Data-Transfer-Register--half-duplex?lang=en#reg_aarch64_dbgdtr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-6-DBGDTR-EL0--Debug-Data-Transfer-Register--half-duplex?lang=en#reg_aarch64_dbgdtr_el0">DBGDTR_EL0</a> for additional architectural mappings. It is a component of the Debug Communications Channel.

<!-- -->

Configuration  
AArch64 System register DBGDTRRX_EL0 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-17-DBGDTRRXint--Debug-Data-Transfer-Register--Receive?lang=en#reg_aarch32_dbgdtrrxint" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-17-DBGDTRRXint--Debug-Data-Transfer-Register--Receive?lang=en#reg_aarch32_dbgdtrrxint">DBGDTRRXint[31:0]</a>.

AArch64 System register DBGDTRRX_EL0 bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-6-DBGDTRRX-EL0--Debug-Data-Transfer-Register--Receive?lang=en#reg_ext_dbgdtrrx_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-6-DBGDTRRX-EL0--Debug-Data-Transfer-Register--Receive?lang=en#reg_ext_dbgdtrrx_el0">DBGDTRRX_EL0[31:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to DBGDTRRX_EL0 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
DBGDTRRX_EL0 is a 64-bit register.

###### Field descriptions

<div id="aarch64_dbgdtrrx_el0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a878?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a878" />

</div>

<span id="field_aarch64_dbgdtrrx_el0_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_dbgdtrrx_el0_fieldset_0_dtrrx">DTRRX, bits \[31:0\]</span>  
DTRRX. Reads of this register:

- If RXfull is 1, return the last value written to DTRRX.
- If RXfull is 0, return an <span class="small">UNKNOWN</span> value.

After the read, RXfull is cleared to 0.

For the full behavior of the Debug Communications Channel, see <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H4-The-Debug-Communication-Channel-and-Instruction-Transfer-Register?lang=en#babhhaae" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H4-The-Debug-Communication-Channel-and-Instruction-Transfer-Register?lang=en#babhhaae">‘The Debug Communication Channel and Instruction Transfer Register’</a>.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing DBGDTRRX_EL0

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, DBGDTRRX_EL0`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'011'` | `'0000'` | `'0101'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif Halted() then
        X{32}(t) = Read_DBGDTR_EL0{32}();
    elsif PSTATE.EL == EL0 then
        if MDSCR_EL1().TDCC == '1' then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && MDCR_EL2().TDCC == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && (EffectiveTGEforEL0Traps() == '1' || MDCR_EL2().[TDE,TDA] != '00') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_FGT) && MDCR_EL3().TDCC == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        elsif HaveEL(EL3) && MDCR_EL3().TDA == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        else
            X{32}(t) = Read_DBGDTR_EL0{32}();
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && MDCR_EL2().TDCC == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && MDCR_EL2().[TDE,TDA] != '00' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_FGT) && MDCR_EL3().TDCC == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        elsif HaveEL(EL3) && MDCR_EL3().TDA == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        else
            X{32}(t) = Read_DBGDTR_EL0{32}();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_FGT) && MDCR_EL3().TDCC == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        elsif HaveEL(EL3) && MDCR_EL3().TDA == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        else
            X{32}(t) = Read_DBGDTR_EL0{32}();
        end;
    elsif PSTATE.EL == EL3 then
        X{32}(t) = Read_DBGDTR_EL0{32}();
    end;
