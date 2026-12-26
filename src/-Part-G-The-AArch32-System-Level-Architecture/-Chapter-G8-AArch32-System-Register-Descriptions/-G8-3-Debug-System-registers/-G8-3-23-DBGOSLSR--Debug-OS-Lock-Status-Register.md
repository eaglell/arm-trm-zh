##### ​G8.3.23
DBGOSLSR, Debug OS Lock Status Register

##### G8.3.23 DBGOSLSR, Debug OS Lock Status Register

The DBGOSLSR characteristics are:

Purpose  
Provides status information for the OS Lock.

<!-- -->

Configuration  
AArch32 System register DBGOSLSR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-28-OSLSR-EL1--OS-Lock-Status-Register?lang=en#reg_aarch64_oslsr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-28-OSLSR-EL1--OS-Lock-Status-Register?lang=en#reg_aarch64_oslsr_el1">OSLSR_EL1[31:0]</a>.

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to DBGOSLSR are <span class="small">UNDEFINED</span>.

The OS Lock status is also visible in the external debug interface through EDPRSR.

<!-- -->

Attributes  
DBGOSLSR is a 32-bit register.

###### Field descriptions

<div id="aarch32_dbgoslsr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa40?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa40" />

</div>

<span id="field_aarch32_dbgoslsr_fieldset_0_reserved">Bits \[31:4\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_dbgoslsr_fieldset_0_oslm">OSLM, bits \[3, 0\]</span>  
The OSLM field is split as follows:

- OSLM\[1\] is bit\[3\].
- OSLM\[0\] is bit\[0\].

OS Lock model implemented. Identifies the form of OS save and restore mechanism implemented.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **OSLM** | **Meaning**              |
|----------|--------------------------|
| `'00'`   | OS Lock not implemented. |
| `'10'`   | OS Lock implemented.     |

All other values are reserved. In an Armv8 implementation the value `'00'` is not permitted.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_dbgoslsr_fieldset_0_ntt">nTT, bit \[2\]</span>  
Not 32-bit access. This bit is always RAZ. It indicates that a 32-bit access is needed to write the key to the OS Lock Access Register.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_dbgoslsr_fieldset_0_oslk">OSLK, bit \[1\]</span>  
OS Lock Status.

| **OSLK** | **Meaning**       |
|----------|-------------------|
| `'0'`    | OS Lock unlocked. |
| `'1'`    | OS Lock locked.   |

The OS Lock is locked and unlocked by writing to the OS Lock Access Register.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'1'`.

###### Accessing DBGOSLSR

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1110'`   | `'000'`  | `'0001'` | `'0001'` | `'100'`  |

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
            R(t) = DirectReadDBGOSLSR();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDOSA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x05);
            end;
        else
            R(t) = DirectReadDBGOSLSR();
        end;
    elsif PSTATE.EL == EL3 then
        R(t) = DirectReadDBGOSLSR();
    end;
