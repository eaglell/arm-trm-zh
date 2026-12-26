##### ​D24.2.109
ID_MMFR0_EL1, AArch32 Memory Model Feature Register 0

##### D24.2.109 ID_MMFR0_EL1, AArch32 Memory Model Feature Register 0

The ID_MMFR0_EL1 characteristics are:

Purpose  
Provides information about the implemented memory model and memory management support in AArch32 state.

For general information about the interpretation of the ID registers see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi">‘Principles of the ID scheme for fields in ID registers’</a>.

<!-- -->

Configuration  
AArch64 System register ID_MMFR0_EL1 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-93-ID-MMFR0--Memory-Model-Feature-Register-0?lang=en#reg_aarch32_id_mmfr0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-93-ID-MMFR0--Memory-Model-Feature-Register-0?lang=en#reg_aarch32_id_mmfr0">ID_MMFR0[31:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ID_MMFR0_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
ID_MMFR0_EL1 is a 64-bit register.

###### Field descriptions

<span id="fieldset_aarch64_id_mmfr0_el1_fieldset_0">When FEAT_AA32 is implemented:</span>  
<div id="aarch64_id_mmfr0_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a73d?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a73d" />

</div>

<span id="field_aarch64_id_mmfr0_el1_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_id_mmfr0_el1_fieldset_0_innershr">InnerShr, bits \[31:28\]</span>  
Innermost Shareability. Indicates the innermost shareability domain implemented.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **InnerShr** | **Meaning**                                  |
|--------------|----------------------------------------------|
| `'0000'`     | Implemented as Non-cacheable.                |
| `'0001'`     | Implemented with hardware coherency support. |
| `'1111'`     | Shareability ignored.                        |

All other values are reserved.

From Armv8 the permitted values are `'0000'`, `'0001'`, and `'1111'`.

This field is valid only if the implementation supports two levels of shareability, as indicated by ID_MMFR0_EL1.ShareLvl having the value `'0001'`.

When ID_MMFR0_EL1.ShareLvl is zero, this field is <span class="small">UNKNOWN</span>.

Access to this field is RO.

<span id="field_aarch64_id_mmfr0_el1_fieldset_0_fcse">FCSE, bits \[27:24\]</span>  
Indicates whether the implementation includes the FCSE.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **FCSE** | **Meaning**       |
|----------|-------------------|
| `'0000'` | Not supported.    |
| `'0001'` | Support for FCSE. |

All other values are reserved.

From Armv8 the only permitted value is `'0000'`.

Access to this field is RO.

<span id="field_aarch64_id_mmfr0_el1_fieldset_0_auxreg">AuxReg, bits \[23:20\]</span>  
Auxiliary Registers. Indicates support for Auxiliary registers.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **AuxReg** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
|------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`   | None supported.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `'0001'`   | Support for Auxiliary Control Register only.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `'0010'`   | Support for Auxiliary Fault Status Registers (<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-5-AIFSR--Auxiliary-Instruction-Fault-Status-Register?lang=en#reg_aarch32_aifsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-5-AIFSR--Auxiliary-Instruction-Fault-Status-Register?lang=en#reg_aarch32_aifsr">AIFSR</a> and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-3-ADFSR--Auxiliary-Data-Fault-Status-Register?lang=en#reg_aarch32_adfsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-3-ADFSR--Auxiliary-Data-Fault-Status-Register?lang=en#reg_aarch32_adfsr">ADFSR</a>) and Auxiliary Control Register. |

All other values are reserved.

From Armv8 the only permitted value is `'0010'`.

> #### Note
>
> Accesses to unimplemented Auxiliary registers are <span class="small">UNDEFINED</span>.

Access to this field is RO.

<span id="field_aarch64_id_mmfr0_el1_fieldset_0_tcm">TCM, bits \[19:16\]</span>  
Indicates support for TCMs and associated DMAs.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **TCM**  | **Meaning**                                                   |
|----------|---------------------------------------------------------------|
| `'0000'` | Not supported.                                                |
| `'0001'` | Support is <span class="small">IMPLEMENTATION DEFINED</span>. |
| `'0010'` | Support for TCM only, Armv6 implementation.                   |
| `'0011'` | Support for TCM and DMA, Armv6 implementation.                |

All other values are reserved.

In Armv8-A the only permitted value is `'0000'`.

Access to this field is RO.

<span id="field_aarch64_id_mmfr0_el1_fieldset_0_sharelvl">ShareLvl, bits \[15:12\]</span>  
Shareability Levels. Indicates the number of shareability levels implemented.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **ShareLvl** | **Meaning**                             |
|--------------|-----------------------------------------|
| `'0000'`     | One level of shareability implemented.  |
| `'0001'`     | Two levels of shareability implemented. |

All other values are reserved.

From Armv8 the only permitted value is `'0001'`.

Access to this field is RO.

<span id="field_aarch64_id_mmfr0_el1_fieldset_0_outershr">OuterShr, bits \[11:8\]</span>  
Outermost Shareability. Indicates the outermost shareability domain implemented.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **OuterShr** | **Meaning**                                  |
|--------------|----------------------------------------------|
| `'0000'`     | Implemented as Non-cacheable.                |
| `'0001'`     | Implemented with hardware coherency support. |
| `'1111'`     | Shareability ignored.                        |

All other values are reserved.

From Armv8 the permitted values are `'0000'`, `'0001'`, and `'1111'`.

Access to this field is RO.

<span id="field_aarch64_id_mmfr0_el1_fieldset_0_pmsa">PMSA, bits \[7:4\]</span>  
Indicates support for a PMSA.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **PMSA** | **Meaning**                                                               |
|----------|---------------------------------------------------------------------------|
| `'0000'` | Not supported.                                                            |
| `'0001'` | Support for <span class="small">IMPLEMENTATION DEFINED</span> PMSA.       |
| `'0010'` | Support for PMSAv6, with a Cache Type Register implemented.               |
| `'0011'` | Support for PMSAv7, with support for memory subsections. Armv7-R profile. |

All other values are reserved.

In Armv8-A the only permitted value is `'0000'`.

Access to this field is RO.

<span id="field_aarch64_id_mmfr0_el1_fieldset_0_vmsa">VMSA, bits \[3:0\]</span>  
Indicates support for a VMSA.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **VMSA** | **Meaning**                                                                                                     |
|----------|-----------------------------------------------------------------------------------------------------------------|
| `'0000'` | Not supported.                                                                                                  |
| `'0001'` | Support for <span class="small">IMPLEMENTATION DEFINED</span> VMSA.                                             |
| `'0010'` | Support for VMSAv6, with Cache and TLB Type Registers implemented.                                              |
| `'0011'` | Support for VMSAv7, with support for remapping and the Access flag. Armv7-A profile.                            |
| `'0100'` | As for `'0011'`, and adds support for the PXN bit in the Short-descriptor translation table format descriptors. |
| `'0101'` | As for `'0100'`, and adds support for the Long-descriptor translation table format.                             |

All other values are reserved.

In Armv8-A the only permitted value is `'0101'`.

Access to this field is RO.

<!-- -->

<span id="fieldset_aarch64_id_mmfr0_el1_fieldset_1">Otherwise:</span>  
<div id="aarch64_id_mmfr0_el1_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ac19?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ac19" />

</div>

<span id="field_aarch64_id_mmfr0_el1_fieldset_1_reserved">Bits \[63:0\]</span>  
Reserved, <span class="small">UNKNOWN</span>.

###### Accessing ID_MMFR0_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, ID_MMFR0_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0000'` | `'0001'` | `'100'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        UnimplementedIDRegister();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if IsFeatureImplemented(FEAT_IDST) then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TID3 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadID_MMFR0_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadID_MMFR0_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadID_MMFR0_EL1();
    end;
