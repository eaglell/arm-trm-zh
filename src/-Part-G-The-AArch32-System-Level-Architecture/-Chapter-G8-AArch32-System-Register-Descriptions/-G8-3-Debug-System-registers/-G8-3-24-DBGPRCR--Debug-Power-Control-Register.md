##### ​G8.3.24
DBGPRCR, Debug Power Control Register

##### G8.3.24 DBGPRCR, Debug Power Control Register

The DBGPRCR characteristics are:

Purpose  
Controls behavior of the PE on powerdown request.

<!-- -->

Configuration  
AArch32 System register DBGPRCR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-9-DBGPRCR-EL1--Debug-Power-Control-Register?lang=en#reg_aarch64_dbgprcr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-9-DBGPRCR-EL1--Debug-Power-Control-Register?lang=en#reg_aarch64_dbgprcr_el1">DBGPRCR_EL1[31:0]</a>.

AArch32 System register DBGPRCR bit \[0\] is architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-45-EDPRCR--External-Debug-Power-Reset-Control-Register?lang=en#reg_ext_edprcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-45-EDPRCR--External-Debug-Power-Reset-Control-Register?lang=en#reg_ext_edprcr">EDPRCR[0]</a>.

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to DBGPRCR are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
DBGPRCR is a 32-bit register.

###### Field descriptions

<div id="aarch32_dbgprcr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ae19?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ae19" />

</div>

<span id="field_aarch32_dbgprcr_fieldset_0_reserved">Bits \[31:1\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch32_dbgprcr_fieldset_0_corenpdrq">CORENPDRQ, bit \[0\]</span>  
<span id="field_aarch32_dbgprcr_fieldset_0_corenpdrq_corenpdrq">When FEAT_DoPD is implemented:</span>  
Core no powerdown request. Requests emulation of powerdown.

This request is typically passed to an external power controller. This means that whether a request causes power up is dependent on the <span class="small">IMPLEMENTATION DEFINED</span> nature of the system. The power controller must not allow the Core power domain to switch off while this bit is 1.

| **CORENPDRQ** | **Meaning**                                                                                                                                  |
|---------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`         | If the system responds to a powerdown request, it powers down Core power domain.                                                             |
| `'1'`         | If the system responds to a powerdown request, it does not powerdown the Core power domain, but instead emulates a powerdown of that domain. |

In an implementation that includes the recommended external debug interface, this bit drives the **DBGNOPWRDWN** signal.

It is <span class="small">IMPLEMENTATION DEFINED</span> whether this bit is reset to the Cold reset value on exit from an <span class="small">IMPLEMENTATION DEFINED</span> software-visible retention state. For more information about retention states see <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H6-Debug-Reset-and-Powerdown-Support/-H6-3-Core-power-domain-power-states?lang=en#chdjjjee" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H6-Debug-Reset-and-Powerdown-Support/-H6-3-Core-power-domain-power-states?lang=en#chdjjjee">‘Core power domain power states’</a>.

> #### Note
>
> Writes to this bit are not prohibited by the <span class="small">IMPLEMENTATION DEFINED</span> authentication interface. This means that a debugger can request emulation of powerdown regardless of whether invasive debug is permitted.

On a Cold reset, if the powerup request is implemented and the powerup request has been asserted, this field is set to an <span class="small">IMPLEMENTATION DEFINED</span> choice of 0 or 1. If the powerup request is not asserted, this field is set to 0.

<span id="field_AArch32_DBGPRCR_fieldset_0_CORENPDRQ_CORENPDRQ">Otherwise:</span>  
Core no powerdown request. Requests emulation of powerdown.

This request is typically passed to an external power controller. This means that whether a request causes power up is dependent on the <span class="small">IMPLEMENTATION DEFINED</span> nature of the system. The power controller must not allow the Core power domain to switch off while this bit is 1.

| **CORENPDRQ** | **Meaning**                                                                                                                                  |
|---------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`         | If the system responds to a powerdown request, it powers down Core power domain.                                                             |
| `'1'`         | If the system responds to a powerdown request, it does not powerdown the Core power domain, but instead emulates a powerdown of that domain. |

In an implementation that includes the recommended external debug interface, this bit drives the **DBGNOPWRDWN** signal.

It is <span class="small">IMPLEMENTATION DEFINED</span> whether this bit is reset to the value of <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-45-EDPRCR--External-Debug-Power-Reset-Control-Register?lang=en#reg_ext_edprcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-45-EDPRCR--External-Debug-Power-Reset-Control-Register?lang=en#reg_ext_edprcr">EDPRCR</a>.COREPURQ on exit from an <span class="small">IMPLEMENTATION DEFINED</span> software-visible retention state. For more information about retention states see <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H6-Debug-Reset-and-Powerdown-Support/-H6-3-Core-power-domain-power-states?lang=en#chdjjjee" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H6-Debug-Reset-and-Powerdown-Support/-H6-3-Core-power-domain-power-states?lang=en#chdjjjee">‘Core power domain power states’</a>.

> #### Note
>
> Writes to this bit are not prohibited by the <span class="small">IMPLEMENTATION DEFINED</span> authentication interface. This means that a debugger can request emulation of powerdown regardless of whether invasive debug is permitted.

The reset behavior of this field is:

- On a Cold reset, this field resets to the value in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-45-EDPRCR--External-Debug-Power-Reset-Control-Register?lang=en#reg_ext_edprcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-45-EDPRCR--External-Debug-Power-Reset-Control-Register?lang=en#reg_ext_edprcr">EDPRCR</a>.COREPURQ.

###### Accessing DBGPRCR

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1110'`   | `'000'`  | `'0001'` | `'0100'` | `'100'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDOSA == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && MDCR_EL2().[TDE,TDOSA] != '00' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x05);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HDCR().[TDE,TDOSA] != '00' then
            AArch32_TakeHypTrapException(0x05);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDOSA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x05);
            end;
        else
            R(t) = DirectReadDBGPRCR();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDOSA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x05);
            end;
        else
            R(t) = DirectReadDBGPRCR();
        end;
    elsif PSTATE.EL == EL3 then
        R(t) = DirectReadDBGPRCR();
    end;

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1110'`   | `'000'`  | `'0001'` | `'0100'` | `'100'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDOSA == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && MDCR_EL2().[TDE,TDOSA] != '00' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x05);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HDCR().[TDE,TDOSA] != '00' then
            AArch32_TakeHypTrapException(0x05);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDOSA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x05);
            end;
        else
            DirectWriteDBGPRCR(R(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDOSA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x05);
            end;
        else
            DirectWriteDBGPRCR(R(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteDBGPRCR(R(t));
    end;
