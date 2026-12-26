##### ​G8.2.86
ID_ISAR0, Instruction Set Attribute Register 0

##### G8.2.86 ID_ISAR0, Instruction Set Attribute Register 0

The ID_ISAR0 characteristics are:

Purpose  
Provides information about the instruction sets implemented by the PE in AArch32 state.

Must be interpreted with <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-87-ID-ISAR1--Instruction-Set-Attribute-Register-1?lang=en#reg_aarch32_id_isar1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-87-ID-ISAR1--Instruction-Set-Attribute-Register-1?lang=en#reg_aarch32_id_isar1">ID_ISAR1</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-88-ID-ISAR2--Instruction-Set-Attribute-Register-2?lang=en#reg_aarch32_id_isar2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-88-ID-ISAR2--Instruction-Set-Attribute-Register-2?lang=en#reg_aarch32_id_isar2">ID_ISAR2</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-89-ID-ISAR3--Instruction-Set-Attribute-Register-3?lang=en#reg_aarch32_id_isar3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-89-ID-ISAR3--Instruction-Set-Attribute-Register-3?lang=en#reg_aarch32_id_isar3">ID_ISAR3</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-90-ID-ISAR4--Instruction-Set-Attribute-Register-4?lang=en#reg_aarch32_id_isar4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-90-ID-ISAR4--Instruction-Set-Attribute-Register-4?lang=en#reg_aarch32_id_isar4">ID_ISAR4</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-91-ID-ISAR5--Instruction-Set-Attribute-Register-5?lang=en#reg_aarch32_id_isar5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-91-ID-ISAR5--Instruction-Set-Attribute-Register-5?lang=en#reg_aarch32_id_isar5">ID_ISAR5</a>.

For general information about the interpretation of the ID registers see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#chdidagf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#chdidagf">‘Principles of the ID scheme for fields in ID registers’</a>.

<!-- -->

Configuration  
AArch32 System register ID_ISAR0 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-102-ID-ISAR0-EL1--AArch32-Instruction-Set-Attribute-Register-0?lang=en#reg_aarch64_id_isar0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-102-ID-ISAR0-EL1--AArch32-Instruction-Set-Attribute-Register-0?lang=en#reg_aarch64_id_isar0_el1">ID_ISAR0_EL1[31:0]</a>.

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to ID_ISAR0 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
ID_ISAR0 is a 32-bit register.

###### Field descriptions

<div id="aarch32_id_isar0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89ed5?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89ed5" />

</div>

<span id="field_aarch32_id_isar0_fieldset_0_reserved">Bits \[31:28\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_id_isar0_fieldset_0_divide">Divide, bits \[27:24\]</span>  
Indicates the implemented Divide instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **Divide** | **Meaning**                                                             |
|------------|-------------------------------------------------------------------------|
| `'0000'`   | None implemented.                                                       |
| `'0001'`   | Adds `SDIV` and `UDIV` in the T32 instruction set.                      |
| `'0010'`   | As for `'0001'`, and adds `SDIV` and `UDIV` in the A32 instruction set. |

All other values are reserved.

In Armv8, the only permitted value is `'0010'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar0_fieldset_0_debug">Debug, bits \[23:20\]</span>  
Indicates the implemented Debug instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **Debug** | **Meaning**       |
|-----------|-------------------|
| `'0000'`  | None implemented. |
| `'0001'`  | Adds `BKPT`.      |

All other values are reserved.

In Armv8, the only permitted value is `'0001'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar0_fieldset_0_coproc">Coproc, bits \[19:16\]</span>  
Indicates the implemented System register access instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **Coproc** | **Meaning**                                                                                                                                                |
|------------|------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`   | None implemented, except for instructions separately attributed by the architecture to provide access to AArch32 System registers and System instructions. |
| `'0001'`   | Adds generic `CDP`, `LDC`, `MCR`, `MRC`, and `STC`.                                                                                                        |
| `'0010'`   | As for `'0001'`, and adds generic `CDP2`, `LDC2`, `MCR2`, `MRC2`, and `STC2`.                                                                              |
| `'0011'`   | As for `'0010'`, and adds generic `MCRR` and `MRRC`.                                                                                                       |
| `'0100'`   | As for `'0011'`, and adds generic `MCRR2` and `MRRC2`.                                                                                                     |

All other values are reserved.

In Armv8, the only permitted value is `'0000'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar0_fieldset_0_cmpbranch">CmpBranch, bits \[15:12\]</span>  
Indicates the implemented combined Compare and Branch instructions in the T32 instruction set.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **CmpBranch** | **Meaning**            |
|---------------|------------------------|
| `'0000'`      | None implemented.      |
| `'0001'`      | Adds `CBNZ` and `CBZ`. |

All other values are reserved.

In Armv8, the only permitted value is `'0001'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar0_fieldset_0_bitfield">BitField, bits \[11:8\]</span>  
Indicates support for BitField instructions `BFC`, `BFI`, `SBFX`, and `UBFX`.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **BitField** | **Meaning**                                     |
|--------------|-------------------------------------------------|
| `'0000'`     | The specified instructions are not implemented. |
| `'0001'`     | The specified instructions are implemented.     |

All other values are reserved.

In Armv8, the only permitted value is `'0001'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar0_fieldset_0_bitcount">BitCount, bits \[7:4\]</span>  
Indicates the implemented Bit Counting instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **BitCount** | **Meaning**       |
|--------------|-------------------|
| `'0000'`     | None implemented. |
| `'0001'`     | Adds `CLZ`.       |

All other values are reserved.

In Armv8, the only permitted value is `'0001'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar0_fieldset_0_swap">Swap, bits \[3:0\]</span>  
Indicates the implemented Swap instructions in the A32 instruction set.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **Swap** | **Meaning**            |
|----------|------------------------|
| `'0000'` | None implemented.      |
| `'0001'` | Adds `SWP` and `SWPB`. |

All other values are reserved.

In Armv8, the only permitted value is `'0000'`.

Access to this field is RO.

###### Accessing ID_ISAR0

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0000'` | `'0010'` | `'000'`  |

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
            R(t) = DirectReadID_ISAR0();
        end;
    elsif PSTATE.EL == EL2 then
        R(t) = DirectReadID_ISAR0();
    elsif PSTATE.EL == EL3 then
        R(t) = DirectReadID_ISAR0();
    end;
