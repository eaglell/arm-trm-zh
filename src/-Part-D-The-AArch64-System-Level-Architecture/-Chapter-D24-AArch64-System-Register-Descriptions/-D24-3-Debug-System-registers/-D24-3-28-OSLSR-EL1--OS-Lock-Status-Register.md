##### ​D24.3.28
OSLSR_EL1, OS Lock Status Register

##### D24.3.28 OSLSR_EL1, OS Lock Status Register

The OSLSR_EL1 characteristics are:

Purpose  
Provides the status of the OS Lock.

<!-- -->

Configuration  
AArch64 System register OSLSR_EL1 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-23-DBGOSLSR--Debug-OS-Lock-Status-Register?lang=en#reg_aarch32_dbgoslsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-23-DBGOSLSR--Debug-OS-Lock-Status-Register?lang=en#reg_aarch32_dbgoslsr">DBGOSLSR[31:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to OSLSR_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
OSLSR_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_oslsr_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b10e?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b10e" />

</div>

<span id="field_aarch64_oslsr_el1_fieldset_0_reserved">Bits \[63:4\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_oslsr_el1_fieldset_0_oslm">OSLM, bits \[3, 0\]</span>  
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

<span id="field_aarch64_oslsr_el1_fieldset_0_ntt">nTT, bit \[2\]</span>  
Not 32-bit access. This bit is always RAZ. It indicates that a 32-bit access is needed to write the key to the OS Lock Access Register.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_oslsr_el1_fieldset_0_oslk">OSLK, bit \[1\]</span>  
OS Lock Status.

| **OSLK** | **Meaning**       |
|----------|-------------------|
| `'0'`    | OS Lock unlocked. |
| `'1'`    | OS Lock locked.   |

The OS Lock is locked and unlocked by writing to the OS Lock Access Register.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'1'`.

###### Accessing OSLSR_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, OSLSR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'000'` | `'0001'` | `'0001'` | `'100'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().TDOSA == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().OSLSR_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && MDCR_EL2().[TDE,TDOSA] != '00' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && MDCR_EL3().TDOSA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadOSLSR_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && MDCR_EL3().TDOSA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadOSLSR_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadOSLSR_EL1();
    end;
