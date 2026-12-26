##### ​D24.2.121
LOREA_EL1, LORegion End Address (EL1)

##### D24.2.121 LOREA_EL1, LORegion End Address (EL1)

The LOREA_EL1 characteristics are:

Purpose  
Holds the physical address of the end of the LORegion described in the current LORegion descriptor selected by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-120-LORC-EL1--LORegion-Control--EL1-?lang=en#reg_aarch64_lorc_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-120-LORC-EL1--LORegion-Control--EL1-?lang=en#reg_aarch64_lorc_el1">LORC_EL1</a>.DS.

<!-- -->

Configuration  
This register is present only when FEAT_LOR is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to LOREA_EL1 are <span class="small">UNDEFINED</span>.

This register is <span class="small">RES0</span> if any of the following apply:

- No LORegion descriptors are supported by the PE.
- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-120-LORC-EL1--LORegion-Control--EL1-?lang=en#reg_aarch64_lorc_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-120-LORC-EL1--LORegion-Control--EL1-?lang=en#reg_aarch64_lorc_el1">LORC_EL1</a>.DS points to a LORegion that is not supported by the PE.

<!-- -->

Attributes  
LOREA_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_lorea_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af10?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af10" />

</div>

Fields in this register are permitted to be cached in a TLB.

<span id="field_aarch64_lorea_el1_fieldset_0_reserved">Bits \[63:56\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_lorea_el1_fieldset_0_ea55_52">EA\[55:52\], bits \[55:52\]</span>  
<span id="field_aarch64_lorea_el1_fieldset_0_ea55_52_ea55_52">When FEAT_D128 is implemented:</span>  
Extension to EA\[47:16\]. For more information, see EA\[47:16\].

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_lorea_el1_fieldset_0_ea55_52_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_lorea_el1_fieldset_0_ea51_48">EA\[51:48\], bits \[51:48\]</span>  
<span id="field_aarch64_lorea_el1_fieldset_0_ea51_48_ea51_48">When FEAT_LPA is implemented:</span>  
Extension to EA\[47:16\]. For more information, see EA\[47:16\].

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_lorea_el1_fieldset_0_ea51_48_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_lorea_el1_fieldset_0_ea47_16">EA\[47:16\], bits \[47:16\]</span>  
Bits \[47:16\] of the end physical address of an LORegion described in the current LORegion descriptor selected by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-120-LORC-EL1--LORegion-Control--EL1-?lang=en#reg_aarch64_lorc_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-120-LORC-EL1--LORegion-Control--EL1-?lang=en#reg_aarch64_lorc_el1">LORC_EL1</a>.DS. Bits\[15:0\] of this address are `0xFFFF`. For implementations with fewer than 48 bits, the upper bits of this field are <span class="small">RES0</span>.

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa">FEAT_LPA</a> is implemented and 52-bit addresses are in use, EA\[51:48\] form bits \[51:48\] of the end physical address of the LORegion. Otherwise, when 52-bit addresses are not in use, EA\[51:48\] is <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_AArch64_LOREA_EL1_fieldset_0_Reserved">Bits \[15:0\]</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing LOREA_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, LOREA_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1010'` | `'0100'` | `'001'` |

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
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().LOREA_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && SCR_EL3().TLOR == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadLOREA_EL1();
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
            X{64}(t) = DirectReadLOREA_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        if SCR_EL3().NS == '0' then
            Undefined();
        else
            X{64}(t) = DirectReadLOREA_EL1();
        end;
    end;

###### `MSR LOREA_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1010'` | `'0100'` | `'001'` |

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
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGWTR_EL2().LOREA_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && SCR_EL3().TLOR == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteLOREA_EL1(X{64}(t));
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
            DirectWriteLOREA_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        if SCR_EL3().NS == '0' then
            Undefined();
        else
            DirectWriteLOREA_EL1(X{64}(t));
        end;
    end;
