##### ​D24.2.122
LORID_EL1, LORegionID (EL1)

##### D24.2.122 LORID_EL1, LORegionID (EL1)

The LORID_EL1 characteristics are:

Purpose  
Indicates the number of LORegions and LORegion descriptors supported by the PE.

<!-- -->

Configuration  
This register is present only when FEAT_LOR is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to LORID_EL1 are <span class="small">UNDEFINED</span>.

If no LORegion descriptors are implemented, then the registers <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-120-LORC-EL1--LORegion-Control--EL1-?lang=en#reg_aarch64_lorc_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-120-LORC-EL1--LORegion-Control--EL1-?lang=en#reg_aarch64_lorc_el1">LORC_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-123-LORN-EL1--LORegion-Number--EL1-?lang=en#reg_aarch64_lorn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-123-LORN-EL1--LORegion-Number--EL1-?lang=en#reg_aarch64_lorn_el1">LORN_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-121-LOREA-EL1--LORegion-End-Address--EL1-?lang=en#reg_aarch64_lorea_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-121-LOREA-EL1--LORegion-End-Address--EL1-?lang=en#reg_aarch64_lorea_el1">LOREA_EL1</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-124-LORSA-EL1--LORegion-Start-Address--EL1-?lang=en#reg_aarch64_lorsa_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-124-LORSA-EL1--LORegion-Start-Address--EL1-?lang=en#reg_aarch64_lorsa_el1">LORSA_EL1</a> are <span class="small">RES0</span>.

<!-- -->

Attributes  
LORID_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_lorid_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89979?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89979" />

</div>

<span id="field_aarch64_lorid_el1_fieldset_0_rl">RL, bit \[63\]</span>  
Indicates support for matching Realm PA space addresses to LORegions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **RL** | **Meaning**                                                                   |
|--------|-------------------------------------------------------------------------------|
| `'0'`  | LORegions do not match Realm PA space addresses.                              |
| `'1'`  | LORegions can be configured to match Realm and Non-secure PA space addresses. |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_lorrl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_lorrl">FEAT_LORRL</a> implements the functionality identified by the value 1.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_lorid_el1_fieldset_0_reserved">Bits \[62:24\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_lorid_el1_fieldset_0_ld">LD, bits \[23:16\]</span>  
Number of LORegion descriptors supported by the PE. This is an 8-bit binary number.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **LD**       | **Meaning**                                    |
|--------------|------------------------------------------------|
| `0x00..0xFF` | The number of LORegions descriptors supported. |

Access to this field is RO.

<!-- -->

<span id="field_AArch64_LORID_EL1_fieldset_0_Reserved">Bits \[15:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_lorid_el1_fieldset_0_lr">LR, bits \[7:0\]</span>  
Number of LORegions supported by the PE. This is an 8-bit binary number.

> #### Note
>
> If LORID_EL1 indicates that no LORegions are implemented, then LoadLOAcquire and StoreLORelease will behave as LoadAcquire and StoreRelease.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **LR**       | **Meaning**                        |
|--------------|------------------------------------|
| `0x00..0xFF` | The number of LORegions supported. |

Access to this field is RO.

###### Accessing LORID_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, LORID_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1010'` | `'0100'` | `'111'` |

    if !(IsFeatureImplemented(FEAT_LOR) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().TLOR == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TLOR == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().LORID_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && SCR_EL3().TLOR == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadLORID_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().TLOR == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadLORID_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadLORID_EL1();
    end;
