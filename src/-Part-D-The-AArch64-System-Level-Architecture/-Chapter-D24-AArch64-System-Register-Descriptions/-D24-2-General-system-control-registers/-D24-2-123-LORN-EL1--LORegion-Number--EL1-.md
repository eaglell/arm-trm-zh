##### ​D24.2.123
LORN_EL1, LORegion Number (EL1)

##### D24.2.123 LORN_EL1, LORegion Number (EL1)

The LORN_EL1 characteristics are:

Purpose  
Holds the number of the LORegion described in the current LORegion descriptor selected by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-120-LORC-EL1--LORegion-Control--EL1-?lang=en#reg_aarch64_lorc_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-120-LORC-EL1--LORegion-Control--EL1-?lang=en#reg_aarch64_lorc_el1">LORC_EL1</a>.DS.

<!-- -->

Configuration  
This register is present only when FEAT_LOR is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to LORN_EL1 are <span class="small">UNDEFINED</span>.

This register is <span class="small">RES0</span> if any of the following apply:

- No LORegion descriptors are supported by the PE.
- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-120-LORC-EL1--LORegion-Control--EL1-?lang=en#reg_aarch64_lorc_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-120-LORC-EL1--LORegion-Control--EL1-?lang=en#reg_aarch64_lorc_el1">LORC_EL1</a>.DS points to a LORegion that is not supported by the PE.

<!-- -->

Attributes  
LORN_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_lorn_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f14?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f14" />

</div>

Fields in this register are permitted to be cached in a TLB.

<span id="field_aarch64_lorn_el1_fieldset_0_reserved">Bits \[63:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_lorn_el1_fieldset_0_num">Num, bits \[7:0\]</span>  
Number of the LORegion described in the current LORegion descriptor selected by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-120-LORC-EL1--LORegion-Control--EL1-?lang=en#reg_aarch64_lorc_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-120-LORC-EL1--LORegion-Control--EL1-?lang=en#reg_aarch64_lorc_el1">LORC_EL1</a>.DS.

The maximum number of LORegions supported by the PE is 256. If the maximum number is less than 256, then bits\[8:N\] are <span class="small">RES0</span>, where N is (Log<sub>2</sub>(Number of LORegions supported by the PE)).

If this field points to a LORegion that is not supported by the PE, then the current LORegion descriptor does not match any LORegion.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing LORN_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, LORN_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1010'` | `'0100'` | `'010'` |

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
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().LORN_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && SCR_EL3().TLOR == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadLORN_EL1();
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
            X{64}(t) = DirectReadLORN_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        if SCR_EL3().NS == '0' then
            Undefined();
        else
            X{64}(t) = DirectReadLORN_EL1();
        end;
    end;

###### `MSR LORN_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1010'` | `'0100'` | `'010'` |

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
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGWTR_EL2().LORN_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && SCR_EL3().TLOR == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteLORN_EL1(X{64}(t));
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
            DirectWriteLORN_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        if SCR_EL3().NS == '0' then
            Undefined();
        else
            DirectWriteLORN_EL1(X{64}(t));
        end;
    end;
