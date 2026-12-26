##### ​D24.2.120
LORC_EL1, LORegion Control (EL1)

##### D24.2.120 LORC_EL1, LORegion Control (EL1)

The LORC_EL1 characteristics are:

Purpose  
Enables and disables LORegions, and selects the current LORegion descriptor.

<!-- -->

Configuration  
This register is present only when FEAT_LOR is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to LORC_EL1 are <span class="small">UNDEFINED</span>.

If no LORegion descriptors are supported by the PE, then this register is <span class="small">RES0</span>.

<!-- -->

Attributes  
LORC_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_lorc_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a398?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a398" />

</div>

<span id="field_aarch64_lorc_el1_fieldset_0_reserved">Bits \[63:10\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_lorc_el1_fieldset_0_ds">DS, bits \[9:2\]</span>  
Descriptor Select. Selects the current LORegion descriptor accessed by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-124-LORSA-EL1--LORegion-Start-Address--EL1-?lang=en#reg_aarch64_lorsa_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-124-LORSA-EL1--LORegion-Start-Address--EL1-?lang=en#reg_aarch64_lorsa_el1">LORSA_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-121-LOREA-EL1--LORegion-End-Address--EL1-?lang=en#reg_aarch64_lorea_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-121-LOREA-EL1--LORegion-End-Address--EL1-?lang=en#reg_aarch64_lorea_el1">LOREA_EL1</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-123-LORN-EL1--LORegion-Number--EL1-?lang=en#reg_aarch64_lorn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-123-LORN-EL1--LORegion-Number--EL1-?lang=en#reg_aarch64_lorn_el1">LORN_EL1</a>.

If this field points to an LORegion descriptor that is not supported by an implementation, then the registers <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-123-LORN-EL1--LORegion-Number--EL1-?lang=en#reg_aarch64_lorn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-123-LORN-EL1--LORegion-Number--EL1-?lang=en#reg_aarch64_lorn_el1">LORN_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-121-LOREA-EL1--LORegion-End-Address--EL1-?lang=en#reg_aarch64_lorea_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-121-LOREA-EL1--LORegion-End-Address--EL1-?lang=en#reg_aarch64_lorea_el1">LOREA_EL1</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-124-LORSA-EL1--LORegion-Start-Address--EL1-?lang=en#reg_aarch64_lorsa_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-124-LORSA-EL1--LORegion-Start-Address--EL1-?lang=en#reg_aarch64_lorsa_el1">LORSA_EL1</a> are <span class="small">RES0</span>.

The number of LORegion descriptors in <span class="small">IMPLEMENTATION DEFINED</span>. The maximum number of LORegion descriptors supported is 256. If the number is less than 256, then bits\[63:M+2\] are <span class="small">RES0</span>, where M is Log<sub>2</sub>(Number of LORegion descriptors supported by the implementation).

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_AArch64_LORC_EL1_fieldset_0_Reserved">Bit \[1\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_lorc_el1_fieldset_0_en">EN, bit \[0\]</span>  
Enable. Indicates whether LORegions are enabled.

| **EN** | **Meaning**                                           |
|--------|-------------------------------------------------------|
| `'0'`  | Disabled. Memory accesses do not match any LORegions. |
| `'1'`  | Enabled. Memory accesses may match a LORegion.        |

This bit is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

###### Accessing LORC_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, LORC_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1010'` | `'0100'` | `'011'` |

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
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().LORC_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && SCR_EL3().TLOR == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadLORC_EL1();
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
            X{64}(t) = DirectReadLORC_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        if SCR_EL3().NS == '0' then
            Undefined();
        else
            X{64}(t) = DirectReadLORC_EL1();
        end;
    end;

###### `MSR LORC_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1010'` | `'0100'` | `'011'` |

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
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGWTR_EL2().LORC_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && SCR_EL3().TLOR == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteLORC_EL1(X{64}(t));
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
            DirectWriteLORC_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        if SCR_EL3().NS == '0' then
            Undefined();
        else
            DirectWriteLORC_EL1(X{64}(t));
        end;
    end;
