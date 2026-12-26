##### ​G8.2.93
ID_MMFR0, Memory Model Feature Register 0

##### G8.2.93 ID_MMFR0, Memory Model Feature Register 0

The ID_MMFR0 characteristics are:

Purpose  
Provides information about the implemented memory model and memory management support in AArch32 state.

For general information about the interpretation of the ID registers see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#chdidagf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#chdidagf">‘Principles of the ID scheme for fields in ID registers’</a>.

<!-- -->

Configuration  
AArch32 System register ID_MMFR0 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-109-ID-MMFR0-EL1--AArch32-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_mmfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-109-ID-MMFR0-EL1--AArch32-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_mmfr0_el1">ID_MMFR0_EL1[31:0]</a>.

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to ID_MMFR0 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
ID_MMFR0 is a 32-bit register.

###### Field descriptions

<div id="aarch32_id_mmfr0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a482?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a482" />

</div>

<span id="field_aarch32_id_mmfr0_fieldset_0_innershr">InnerShr, bits \[31:28\]</span>  
Innermost Shareability. Indicates the innermost shareability domain implemented.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **InnerShr** | **Meaning**                                  |
|--------------|----------------------------------------------|
| `'0000'`     | Implemented as Non-cacheable.                |
| `'0001'`     | Implemented with hardware coherency support. |
| `'1111'`     | Shareability ignored.                        |

All other values are reserved.

In Armv8, the permitted values are `'0000'`, `'0001'`, and `'1111'`.

This field is valid only if the implementation supports two levels of shareability, as indicated by ID_MMFR0.ShareLvl having the value `'0001'`.

When ID_MMFR0.ShareLvl is zero, this field is <span class="small">UNKNOWN</span>.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_mmfr0_fieldset_0_fcse">FCSE, bits \[27:24\]</span>  
Indicates whether the implementation includes the FCSE.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **FCSE** | **Meaning**       |
|----------|-------------------|
| `'0000'` | Not supported.    |
| `'0001'` | Support for FCSE. |

All other values are reserved.

In Armv8, the only permitted value is `'0000'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_mmfr0_fieldset_0_auxreg">AuxReg, bits \[23:20\]</span>  
Auxiliary Registers. Indicates support for Auxiliary registers.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **AuxReg** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
|------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`   | None supported.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `'0001'`   | Support for Auxiliary Control Register only.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `'0010'`   | Support for Auxiliary Fault Status Registers (<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-5-AIFSR--Auxiliary-Instruction-Fault-Status-Register?lang=en#reg_aarch32_aifsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-5-AIFSR--Auxiliary-Instruction-Fault-Status-Register?lang=en#reg_aarch32_aifsr">AIFSR</a> and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-3-ADFSR--Auxiliary-Data-Fault-Status-Register?lang=en#reg_aarch32_adfsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-3-ADFSR--Auxiliary-Data-Fault-Status-Register?lang=en#reg_aarch32_adfsr">ADFSR</a>) and Auxiliary Control Register. |

All other values are reserved.

In Armv8, the only permitted value is `'0010'`.

> #### Note
>
> Accesses to unimplemented Auxiliary registers are <span class="small">UNDEFINED</span>.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_mmfr0_fieldset_0_tcm">TCM, bits \[19:16\]</span>  
Indicates support for TCMs and associated DMAs.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **TCM**  | **Meaning**                                                   |
|----------|---------------------------------------------------------------|
| `'0000'` | Not supported.                                                |
| `'0001'` | Support is <span class="small">IMPLEMENTATION DEFINED</span>. |
| `'0010'` | Support for TCM only, Armv6 implementation.                   |
| `'0011'` | Support for TCM and DMA, Armv6 implementation.                |

All other values are reserved.

In Armv8, the only permitted value is `'0000'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_mmfr0_fieldset_0_sharelvl">ShareLvl, bits \[15:12\]</span>  
Shareability Levels. Indicates the number of shareability levels implemented.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **ShareLvl** | **Meaning**                             |
|--------------|-----------------------------------------|
| `'0000'`     | One level of shareability implemented.  |
| `'0001'`     | Two levels of shareability implemented. |

All other values are reserved.

In Armv8, the only permitted value is `'0001'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_mmfr0_fieldset_0_outershr">OuterShr, bits \[11:8\]</span>  
Outermost Shareability. Indicates the outermost shareability domain implemented.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **OuterShr** | **Meaning**                                  |
|--------------|----------------------------------------------|
| `'0000'`     | Implemented as Non-cacheable.                |
| `'0001'`     | Implemented with hardware coherency support. |
| `'1111'`     | Shareability ignored.                        |

All other values are reserved.

In Armv8, the permitted values are `'0000'`, `'0001'`, and `'1111'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_mmfr0_fieldset_0_pmsa">PMSA, bits \[7:4\]</span>  
Indicates support for a PMSA.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **PMSA** | **Meaning**                                                               |
|----------|---------------------------------------------------------------------------|
| `'0000'` | Not supported.                                                            |
| `'0001'` | Support for <span class="small">IMPLEMENTATION DEFINED</span> PMSA.       |
| `'0010'` | Support for PMSAv6, with a Cache Type Register implemented.               |
| `'0011'` | Support for PMSAv7, with support for memory subsections. Armv7-R profile. |
| `'0100'` | Support for PMSAv8-32, with base and limit. Armv8-R AArch32 profile.      |

All other values are reserved.

In Armv8-A, the only permitted value is `'0000'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_mmfr0_fieldset_0_vmsa">VMSA, bits \[3:0\]</span>  
Indicates support for a VMSA.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **VMSA** | **Meaning**                                                                                                     |
|----------|-----------------------------------------------------------------------------------------------------------------|
| `'0000'` | Not supported.                                                                                                  |
| `'0001'` | Support for <span class="small">IMPLEMENTATION DEFINED</span> VMSA.                                             |
| `'0010'` | Support for VMSAv6, with Cache and TLB Type Registers implemented.                                              |
| `'0011'` | Support for VMSAv7, with support for remapping and the Access flag. ARMv7-A profile.                            |
| `'0100'` | As for `'0011'`, and adds support for the PXN bit in the Short-descriptor translation table format descriptors. |
| `'0101'` | As for `'0100'`, and adds support for the Long-descriptor translation table format.                             |

All other values are reserved.

In Armv8-A, the only permitted value is `'0101'`.

Access to this field is RO.

###### Accessing ID_MMFR0

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0000'` | `'0001'` | `'100'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T0 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T0 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TID3 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TID3 == '1' then
            AArch32_TakeHypTrapException(0x03);
        else
            R(t) = DirectReadID_MMFR0();
        end;
    elsif PSTATE.EL == EL2 then
        R(t) = DirectReadID_MMFR0();
    elsif PSTATE.EL == EL3 then
        R(t) = DirectReadID_MMFR0();
    end;
