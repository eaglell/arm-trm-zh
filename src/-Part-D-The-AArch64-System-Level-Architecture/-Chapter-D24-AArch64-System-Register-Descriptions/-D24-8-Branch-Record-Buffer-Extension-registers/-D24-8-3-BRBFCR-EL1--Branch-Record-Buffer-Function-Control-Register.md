##### ​D24.8.3
BRBFCR_EL1, Branch Record Buffer Function Control
Register

##### D24.8.3 BRBFCR_EL1, Branch Record Buffer Function Control Register

The BRBFCR_EL1 characteristics are:

Purpose  
Functional controls for the Branch Record Buffer.

<!-- -->

Configuration  
This register is present only when FEAT_BRBE is implemented. Otherwise, direct accesses to BRBFCR_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
BRBFCR_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_brbfcr_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b0f7?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b0f7" />

</div>

<span id="field_aarch64_brbfcr_el1_fieldset_0_reserved">Bits \[63:30\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_brbfcr_el1_fieldset_0_bank">BANK, bits \[29:28\]</span>  
Branch record buffer bank access control.

| **BANK** | **Meaning**                     |
|----------|---------------------------------|
| `'00'`   | Select branch records 0 to 31.  |
| `'01'`   | Select branch records 32 to 63. |

All other values are reserved.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_AArch64_BRBFCR_EL1_fieldset_0_Reserved">Bits \[27:23\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_brbfcr_el1_fieldset_0_conddir">CONDDIR, bit \[22\]</span>  
Match on conditional direct branch instructions.

| **CONDDIR** | **Meaning**                                             |
|-------------|---------------------------------------------------------|
| `'0'`       | Do not match on conditional direct branch instructions. |
| `'1'`       | Match on conditional direct branch instructions.        |

The reset behavior of this field is:

- On a Cold reset, when FEAT_BRBEv1p1 is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_BRBEv1p1 is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_brbfcr_el1_fieldset_0_dircall">DIRCALL, bit \[21\]</span>  
Match on direct branch with link instructions.

| **DIRCALL** | **Meaning**                                           |
|-------------|-------------------------------------------------------|
| `'0'`       | Do not match on direct branch with link instructions. |
| `'1'`       | Match on direct branch with link instructions.        |

The reset behavior of this field is:

- On a Cold reset, when FEAT_BRBEv1p1 is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_BRBEv1p1 is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_brbfcr_el1_fieldset_0_indcall">INDCALL, bit \[20\]</span>  
Match on indirect branch with link instructions.

| **INDCALL** | **Meaning**                                             |
|-------------|---------------------------------------------------------|
| `'0'`       | Do not match on indirect branch with link instructions. |
| `'1'`       | Match on indirect branch with link instructions.        |

The reset behavior of this field is:

- On a Cold reset, when FEAT_BRBEv1p1 is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_BRBEv1p1 is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_brbfcr_el1_fieldset_0_rtn">RTN, bit \[19\]</span>  
Match on function return instructions.

| **RTN** | **Meaning**                                   |
|---------|-----------------------------------------------|
| `'0'`   | Do not match on function return instructions. |
| `'1'`   | Match on function return instructions.        |

The reset behavior of this field is:

- On a Cold reset, when FEAT_BRBEv1p1 is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_BRBEv1p1 is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_brbfcr_el1_fieldset_0_indirect">INDIRECT, bit \[18\]</span>  
Match on indirect branch instructions.

| **INDIRECT** | **Meaning**                                   |
|--------------|-----------------------------------------------|
| `'0'`        | Do not match on indirect branch instructions. |
| `'1'`        | Match on indirect branch instructions.        |

The reset behavior of this field is:

- On a Cold reset, when FEAT_BRBEv1p1 is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_BRBEv1p1 is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_brbfcr_el1_fieldset_0_direct">DIRECT, bit \[17\]</span>  
Match on unconditional direct branch instructions.

| **DIRECT** | **Meaning**                                               |
|------------|-----------------------------------------------------------|
| `'0'`      | Do not match on unconditional direct branch instructions. |
| `'1'`      | Match on unconditional direct branch instructions.        |

The reset behavior of this field is:

- On a Cold reset, when FEAT_BRBEv1p1 is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_BRBEv1p1 is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_brbfcr_el1_fieldset_0_eni">EnI, bit \[16\]</span>  
Include or exclude matches.

| **EnI** | **Meaning**                                                       |
|---------|-------------------------------------------------------------------|
| `'0'`   | Include records for matches, and exclude records for non-matches. |
| `'1'`   | Exclude records for matches, and include records for non-matches. |

The reset behavior of this field is:

- On a Cold reset, when FEAT_BRBEv1p1 is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_BRBEv1p1 is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

Bits \[15:8\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_brbfcr_el1_fieldset_0_paused">PAUSED, bit \[7\]</span>  
Branch recording Paused status.

| **PAUSED** | **Meaning**                     |
|------------|---------------------------------|
| `'0'`      | Branch recording is not Paused. |
| `'1'`      | Branch recording is Paused.     |

The reset behavior of this field is:

- On a Cold reset, when FEAT_BRBEv1p1 is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_BRBEv1p1 is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

Bits \[6:0\]  
Reserved, <span class="small">RES0</span>.

###### Accessing BRBFCR_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, BRBFCR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'001'` | `'1001'` | `'0000'` | `'001'` |

    if !IsFeatureImplemented(FEAT_BRBE) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().SBRBE != '11' && SCR_EL3().NS == '0' then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().SBRBE IN {'x0'} && SCR_EL3().NS == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().nBRBCTL == '0' then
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
            X{64}(t) = DirectReadBRBFCR_EL1();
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
            X{64}(t) = DirectReadBRBFCR_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadBRBFCR_EL1();
    end;

###### `MSR BRBFCR_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'001'` | `'1001'` | `'0000'` | `'001'` |

    if !IsFeatureImplemented(FEAT_BRBE) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().SBRBE != '11' && SCR_EL3().NS == '0' then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().SBRBE IN {'x0'} && SCR_EL3().NS == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().nBRBCTL == '0' then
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
            DirectWriteBRBFCR_EL1(X{64}(t));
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
            DirectWriteBRBFCR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteBRBFCR_EL1(X{64}(t));
    end;
