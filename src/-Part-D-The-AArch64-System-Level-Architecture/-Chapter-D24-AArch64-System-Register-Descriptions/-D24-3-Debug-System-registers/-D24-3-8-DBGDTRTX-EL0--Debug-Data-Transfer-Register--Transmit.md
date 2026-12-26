##### ​D24.3.8
DBGDTRTX_EL0, Debug Data Transfer Register, Transmit

##### D24.3.8 DBGDTRTX_EL0, Debug Data Transfer Register, Transmit

The DBGDTRTX_EL0 characteristics are:

Purpose  
Transfers data from the PE to an external debugger. For example, it is used by a debug target to transfer data to the debugger. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-6-DBGDTR-EL0--Debug-Data-Transfer-Register--half-duplex?lang=en#reg_aarch64_dbgdtr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-6-DBGDTR-EL0--Debug-Data-Transfer-Register--half-duplex?lang=en#reg_aarch64_dbgdtr_el0">DBGDTR_EL0</a> for additional architectural mappings. It is a component of the Debug Communication Channel.

<!-- -->

Configuration  
AArch64 System register DBGDTRTX_EL0 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-19-DBGDTRTXint--Debug-Data-Transfer-Register--Transmit?lang=en#reg_aarch32_dbgdtrtxint" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-19-DBGDTRTXint--Debug-Data-Transfer-Register--Transmit?lang=en#reg_aarch32_dbgdtrtxint">DBGDTRTXint[31:0]</a>.

AArch64 System register DBGDTRTX_EL0 bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-7-DBGDTRTX-EL0--Debug-Data-Transfer-Register--Transmit?lang=en#reg_ext_dbgdtrtx_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-7-DBGDTRTX-EL0--Debug-Data-Transfer-Register--Transmit?lang=en#reg_ext_dbgdtrtx_el0">DBGDTRTX_EL0[31:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to DBGDTRTX_EL0 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
DBGDTRTX_EL0 is a 64-bit register.

###### Field descriptions

<div id="aarch64_dbgdtrtx_el0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af92?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af92" />

</div>

<span id="field_aarch64_dbgdtrtx_el0_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_dbgdtrtx_el0_fieldset_0_dtrtx">DTRTX, bits \[31:0\]</span>  
DTRTX. Writes to this register:

- If TXfull is 1, DTRTX is set to an <span class="small">UNKNOWN</span> value.
- If TXfull is 0, update the value in DTRTX.

After the write, TXfull is set to 1.

For the full behavior of the Debug Communications Channel, see <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H4-The-Debug-Communication-Channel-and-Instruction-Transfer-Register?lang=en#babhhaae" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H4-The-Debug-Communication-Channel-and-Instruction-Transfer-Register?lang=en#babhhaae">‘The Debug Communication Channel and Instruction Transfer Register’</a>.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing DBGDTRTX_EL0

Accesses to this register use the following encodings in the System register encoding space:

###### `MSR DBGDTRTX_EL0, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'011'` | `'0000'` | `'0101'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif Halted() then
        Write_DBGDTR_EL0{32}(X{32}(t));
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
            Write_DBGDTR_EL0{32}(X{32}(t));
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
            Write_DBGDTR_EL0{32}(X{32}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_FGT) && MDCR_EL3().TDCC == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        elsif HaveEL(EL3) && MDCR_EL3().TDA == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        else
            Write_DBGDTR_EL0{32}(X{32}(t));
        end;
    elsif PSTATE.EL == EL3 then
        Write_DBGDTR_EL0{32}(X{32}(t));
    end;
