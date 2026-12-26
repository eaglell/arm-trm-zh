##### ​D24.8.4
BRBIDR0_EL1, Branch Record Buffer ID0 Register

##### D24.8.4 BRBIDR0_EL1, Branch Record Buffer ID0 Register

The BRBIDR0_EL1 characteristics are:

Purpose  
Indicates the features of the branch buffer unit.

<!-- -->

Configuration  
This register is present only when FEAT_BRBE is implemented. Otherwise, direct accesses to BRBIDR0_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
BRBIDR0_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_brbidr0_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b221?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b221" />

</div>

<span id="field_aarch64_brbidr0_el1_fieldset_0_reserved">Bits \[63:16\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_brbidr0_el1_fieldset_0_cc">CC, bits \[15:12\]</span>  
Cycle counter support. Defined values are:

| **CC**   | **Meaning**                       |
|----------|-----------------------------------|
| `'0101'` | 20-bit cycle counter implemented. |

All other values are reserved.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_brbidr0_el1_fieldset_0_format">FORMAT, bits \[11:8\]</span>  
Data format of records of the Branch record buffer. Defined values are:

| **FORMAT** | **Meaning** |
|------------|-------------|
| `'0000'`   | Format 0.   |

All other values are reserved.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_brbidr0_el1_fieldset_0_numrec">NUMREC, bits \[7:0\]</span>  
Number of records supported.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **NUMREC** | **Meaning**                    |
|------------|--------------------------------|
| `0x08`     | 8 branch records implemented.  |
| `0x10`     | 16 branch records implemented. |
| `0x20`     | 32 branch records implemented. |
| `0x40`     | 64 branch records implemented. |

All other values are reserved.

Access to this field is RO.

###### Accessing BRBIDR0_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, BRBIDR0_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'001'` | `'1001'` | `'0010'` | `'000'` |

    if !IsFeatureImplemented(FEAT_BRBE) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().SBRBE != '11' && SCR_EL3().NS == '0' then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().SBRBE IN {'x0'} && SCR_EL3().NS == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().nBRBIDR == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && MDCR_EL3().SBRBE != '11' && SCR_EL3().NS == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && MDCR_EL3().SBRBE IN {'x0'} && SCR_EL3().NS == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadBRBIDR0_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && MDCR_EL3().SBRBE != '11' && SCR_EL3().NS == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && MDCR_EL3().SBRBE IN {'x0'} && SCR_EL3().NS == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadBRBIDR0_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadBRBIDR0_EL1();
    end;
