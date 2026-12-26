##### ​D24.2.124
LORSA_EL1, LORegion Start Address (EL1)

##### D24.2.124 LORSA_EL1, LORegion Start Address (EL1)

The LORSA_EL1 characteristics are:

Purpose  
Indicates whether the current LORegion descriptor selected by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-120-LORC-EL1--LORegion-Control--EL1-?lang=en#reg_aarch64_lorc_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-120-LORC-EL1--LORegion-Control--EL1-?lang=en#reg_aarch64_lorc_el1">LORC_EL1</a>.DS is enabled, and holds the physical address of the start of the LORegion.

<!-- -->

Configuration  
This register is present only when FEAT_LOR is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to LORSA_EL1 are <span class="small">UNDEFINED</span>.

This register is <span class="small">RES0</span> if any of the following apply:

- No LORegion descriptors are supported by the PE.
- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-120-LORC-EL1--LORegion-Control--EL1-?lang=en#reg_aarch64_lorc_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-120-LORC-EL1--LORegion-Control--EL1-?lang=en#reg_aarch64_lorc_el1">LORC_EL1</a>.DS points to a LORegion that is not supported by the PE.

<!-- -->

Attributes  
LORSA_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_lorsa_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89fdd?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89fdd" />

</div>

Fields in this register are permitted to be cached in a TLB.

<span id="field_aarch64_lorsa_el1_fieldset_0_reserved">Bits \[63:56\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_lorsa_el1_fieldset_0_sa">SA, bits \[55:16\]</span>  
<span id="fieldset_aarch64_lorsa_el1_fieldset_0_sa_fieldset_0">SA encoding when FEAT_D128 is implemented</span>  
<div id="aarch64_lorsa_el1_fieldset_0_sa_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b2d4?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b2d4" />

</div>

<span id="field_aarch64_lorsa_el1_fieldset_0_sa_fieldset_0_sa">SA, bits \[39:0\]</span>  
Bits \[55:16\] of the start physical address of the LORegion described in the current LORegion descriptor selected by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-120-LORC-EL1--LORegion-Control--EL1-?lang=en#reg_aarch64_lorc_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-120-LORC-EL1--LORegion-Control--EL1-?lang=en#reg_aarch64_lorc_el1">LORC_EL1</a>.DS.

Bits\[15:0\] of this address are `0x0000`.

For implementations with fewer than 56 physical address bits, the corresponding upper bits of this field are <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="fieldset_aarch64_lorsa_el1_fieldset_0_sa_fieldset_1">SA encoding when FEAT_LPA is implemented and FEAT_D128 is not implemented</span>  
<div id="aarch64_lorsa_el1_fieldset_0_sa_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a224?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a224" />

</div>

<span id="field_aarch64_lorsa_el1_fieldset_0_sa_fieldset_1_reserved">Bits \[39:36\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_lorsa_el1_fieldset_0_sa_fieldset_1_sa">SA, bits \[35:0\]</span>  
Bits \[51:16\] of the start physical address of the LORegion described in the current LORegion descriptor selected by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-120-LORC-EL1--LORegion-Control--EL1-?lang=en#reg_aarch64_lorc_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-120-LORC-EL1--LORegion-Control--EL1-?lang=en#reg_aarch64_lorc_el1">LORC_EL1</a>.DS.

Bits\[15:0\] of this address are `0x0000`.

For implementations with fewer than 52 physical address bits, the corresponding upper bits of this field are <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="fieldset_aarch64_lorsa_el1_fieldset_0_sa_fieldset_2">SA encoding when FEAT_LPA is not implemented</span>  
<div id="aarch64_lorsa_el1_fieldset_0_sa_fieldset_2_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a501?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a501" />

</div>

<span id="field_aarch64_lorsa_el1_fieldset_0_sa_fieldset_2_reserved">Bits \[39:32\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_lorsa_el1_fieldset_0_sa_fieldset_2_sa">SA, bits \[31:0\]</span>  
Bits \[47:16\] of the start physical address of the LORegion described in the current LORegion descriptor selected by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-120-LORC-EL1--LORegion-Control--EL1-?lang=en#reg_aarch64_lorc_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-120-LORC-EL1--LORegion-Control--EL1-?lang=en#reg_aarch64_lorc_el1">LORC_EL1</a>.DS.

Bits\[15:0\] of this address are `0x0000`.

For implementations with fewer than 48 physical address bits, the corresponding upper bits of this field are <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_AArch64_LORSA_EL1_fieldset_0_Reserved">Bits \[15:2\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_lorsa_el1_fieldset_0_rl">RL, bit \[1\]</span>  
<span id="field_aarch64_lorsa_el1_fieldset_0_rl_rl">When FEAT_LORRL is implemented:</span>  
Configures the PA space that can match the LORegion.

| **RL** | **Meaning**                                                    |
|--------|----------------------------------------------------------------|
| `'0'`  | Only Non-secure PA space addresses can match this region.      |
| `'1'`  | Non-secure and Realm PA space addresses can match this region. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_lorsa_el1_fieldset_0_rl_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_lorsa_el1_fieldset_0_valid">Valid, bit \[0\]</span>  
Indicates whether the current LORegion descriptor is enabled.

| **Valid** | **Meaning**                      |
|-----------|----------------------------------|
| `'0'`     | LORegion descriptor is disabled. |
| `'1'`     | LORegion descriptor is enabled.  |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

###### Accessing LORSA_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, LORSA_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1010'` | `'0100'` | `'000'` |

    if !(IsFeatureImplemented(FEAT_LOR) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().TLOR == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if HaveEL(EL3) && SCR_EL3().NS == '0' then
            Undefined();
        elsif EL2Enabled() && HCR_EL2().TLOR == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().LORSA_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && SCR_EL3().TLOR == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadLORSA_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().NS == '0' then
            Undefined();
        elsif HaveEL(EL3) && SCR_EL3().TLOR == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadLORSA_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        if SCR_EL3().NS == '0' then
            Undefined();
        else
            X{64}(t) = DirectReadLORSA_EL1();
        end;
    end;

###### `MSR LORSA_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1010'` | `'0100'` | `'000'` |

    if !(IsFeatureImplemented(FEAT_LOR) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().TLOR == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if HaveEL(EL3) && SCR_EL3().NS == '0' then
            Undefined();
        elsif EL2Enabled() && HCR_EL2().TLOR == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGWTR_EL2().LORSA_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && SCR_EL3().TLOR == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteLORSA_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().NS == '0' then
            Undefined();
        elsif HaveEL(EL3) && SCR_EL3().TLOR == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteLORSA_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        if SCR_EL3().NS == '0' then
            Undefined();
        else
            DirectWriteLORSA_EL1(X{64}(t));
        end;
    end;
