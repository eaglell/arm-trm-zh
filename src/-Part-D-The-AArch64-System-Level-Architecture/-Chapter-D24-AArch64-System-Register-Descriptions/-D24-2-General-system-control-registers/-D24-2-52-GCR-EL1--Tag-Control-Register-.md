##### ​D24.2.52
GCR_EL1, Tag Control Register.

##### D24.2.52 GCR_EL1, Tag Control Register.

The GCR_EL1 characteristics are:

Purpose  
Tag Control Register.

<!-- -->

Configuration  
This register is present only when FEAT_MTE2 is implemented. Otherwise, direct accesses to GCR_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
GCR_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_gcr_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a681?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a681" />

</div>

<span id="field_aarch64_gcr_el1_fieldset_0_reserved">Bits \[63:17\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_gcr_el1_fieldset_0_rrnd">RRND, bit \[16\]</span>  
Controls generation of tag values by the `IRG` instruction.

| **RRND** | **Meaning**                                                                                                                                                                                       |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | `IRG` generates a tag value as defined by `RandomTag()` and `ChooseNonExcludedTag()`. This mode does not provide strong guarantees for randomness and should only be used for debugging purposes. |
| `'1'`    | `IRG` generates an <span class="small">IMPLEMENTATION SPECIFIC</span> tag value with a distribution of tag values no worse than generated with GCR_EL1.RRND == 0.                                 |

> #### Note
>
> Arm recommends that <span class="small">IMPLEMENTATION DEFINED</span> algorithms minimize the risk of a bias by selecting tags from a uniform distribution.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_gcr_el1_fieldset_0_exclude">Exclude, bits \[15:0\]</span>  
Allocation Tag values excluded from selection by `ChooseNonExcludedTag()`.

If all bits of GCR_EL1.Exclude are 1, then the Allocation Tag value 0 will be used.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing GCR_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, GCR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0001'` | `'0000'` | `'110'` |

    if !IsFeatureImplemented(FEAT_MTE2) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && !(IsFeatureImplemented(FEAT_MTE2) && SCR_EL3().ATA == '1') then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && !ELIsInHost(EL0) && !(IsFeatureImplemented(FEAT_MTE2) && HCR_EL2().ATA == '1') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && !(IsFeatureImplemented(FEAT_MTE2) && SCR_EL3().ATA == '1') then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadGCR_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && !(IsFeatureImplemented(FEAT_MTE2) && SCR_EL3().ATA == '1') then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadGCR_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadGCR_EL1();
    end;

###### `MSR GCR_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0001'` | `'0000'` | `'110'` |

    if !IsFeatureImplemented(FEAT_MTE2) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && !(IsFeatureImplemented(FEAT_MTE2) && SCR_EL3().ATA == '1') then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && !ELIsInHost(EL0) && !(IsFeatureImplemented(FEAT_MTE2) && HCR_EL2().ATA == '1') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && !(IsFeatureImplemented(FEAT_MTE2) && SCR_EL3().ATA == '1') then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteGCR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && !(IsFeatureImplemented(FEAT_MTE2) && SCR_EL3().ATA == '1') then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteGCR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteGCR_EL1(X{64}(t));
    end;
