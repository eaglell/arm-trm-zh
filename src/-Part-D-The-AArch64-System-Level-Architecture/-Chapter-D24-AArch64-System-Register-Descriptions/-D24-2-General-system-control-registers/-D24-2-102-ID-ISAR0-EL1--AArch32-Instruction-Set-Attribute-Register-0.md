##### ​D24.2.102
ID_ISAR0_EL1, AArch32 Instruction Set Attribute Register
0

##### D24.2.102 ID_ISAR0_EL1, AArch32 Instruction Set Attribute Register 0

The ID_ISAR0_EL1 characteristics are:

Purpose  
Provides information about the instruction sets implemented by the PE in AArch32 state.

Must be interpreted with <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-103-ID-ISAR1-EL1--AArch32-Instruction-Set-Attribute-Register-1?lang=en#reg_aarch64_id_isar1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-103-ID-ISAR1-EL1--AArch32-Instruction-Set-Attribute-Register-1?lang=en#reg_aarch64_id_isar1_el1">ID_ISAR1_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-104-ID-ISAR2-EL1--AArch32-Instruction-Set-Attribute-Register-2?lang=en#reg_aarch64_id_isar2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-104-ID-ISAR2-EL1--AArch32-Instruction-Set-Attribute-Register-2?lang=en#reg_aarch64_id_isar2_el1">ID_ISAR2_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-105-ID-ISAR3-EL1--AArch32-Instruction-Set-Attribute-Register-3?lang=en#reg_aarch64_id_isar3_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-105-ID-ISAR3-EL1--AArch32-Instruction-Set-Attribute-Register-3?lang=en#reg_aarch64_id_isar3_el1">ID_ISAR3_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-106-ID-ISAR4-EL1--AArch32-Instruction-Set-Attribute-Register-4?lang=en#reg_aarch64_id_isar4_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-106-ID-ISAR4-EL1--AArch32-Instruction-Set-Attribute-Register-4?lang=en#reg_aarch64_id_isar4_el1">ID_ISAR4_EL1</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-107-ID-ISAR5-EL1--AArch32-Instruction-Set-Attribute-Register-5?lang=en#reg_aarch64_id_isar5_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-107-ID-ISAR5-EL1--AArch32-Instruction-Set-Attribute-Register-5?lang=en#reg_aarch64_id_isar5_el1">ID_ISAR5_EL1</a>.

For general information about the interpretation of the ID registers see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi">‘Principles of the ID scheme for fields in ID registers’</a>.

<!-- -->

Configuration  
AArch64 System register ID_ISAR0_EL1 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-86-ID-ISAR0--Instruction-Set-Attribute-Register-0?lang=en#reg_aarch32_id_isar0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-86-ID-ISAR0--Instruction-Set-Attribute-Register-0?lang=en#reg_aarch32_id_isar0">ID_ISAR0[31:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ID_ISAR0_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
ID_ISAR0_EL1 is a 64-bit register.

###### Field descriptions

<span id="fieldset_aarch64_id_isar0_el1_fieldset_0">When FEAT_AA32 is implemented:</span>  
<div id="aarch64_id_isar0_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed898a8?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed898a8" />

</div>

<span id="field_aarch64_id_isar0_el1_fieldset_0_reserved">Bits \[63:28\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_id_isar0_el1_fieldset_0_divide">Divide, bits \[27:24\]</span>  
Indicates the implemented Divide instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **Divide** | **Meaning**                                                            |
|------------|------------------------------------------------------------------------|
| `'0000'`   | None implemented.                                                      |
| `'0001'`   | Adds `SDIV` and `UDIV` in the T32 instruction set.                     |
| `'0010'`   | As for `'0001'`, and adds `SDIV` and `UDIV`in the A32 instruction set. |

All other values are reserved.

In Armv8-A, the only permitted value is `'0010'`.

Access to this field is RO.

<span id="field_aarch64_id_isar0_el1_fieldset_0_debug">Debug, bits \[23:20\]</span>  
Indicates the implemented Debug instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **Debug** | **Meaning**       |
|-----------|-------------------|
| `'0000'`  | None implemented. |
| `'0001'`  | Adds `BKPT`.      |

All other values are reserved.

In Armv8-A, the only permitted value is `'0001'`.

Access to this field is RO.

<span id="field_aarch64_id_isar0_el1_fieldset_0_coproc">Coproc, bits \[19:16\]</span>  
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

In Armv8-A, the only permitted value is `'0000'`.

Access to this field is RO.

<span id="field_aarch64_id_isar0_el1_fieldset_0_cmpbranch">CmpBranch, bits \[15:12\]</span>  
Indicates the implemented combined Compare and Branch instructions in the T32 instruction set.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **CmpBranch** | **Meaning**            |
|---------------|------------------------|
| `'0000'`      | None implemented.      |
| `'0001'`      | Adds `CBNZ` and `CBZ`. |

All other values are reserved.

In Armv8-A, the only permitted value is `'0001'`.

Access to this field is RO.

<span id="field_aarch64_id_isar0_el1_fieldset_0_bitfield">BitField, bits \[11:8\]</span>  
Indicates support for the following BitField instructions `BFC`, `BFI`, `SBFX`, and `UBFX`.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **BitField** | **Meaning**                                     |
|--------------|-------------------------------------------------|
| `'0000'`     | The specified instructions are not implemented. |
| `'0001'`     | The specified instructions are implemented.     |

All other values are reserved.

In Armv8-A, the only permitted value is `'0001'`.

Access to this field is RO.

<span id="field_aarch64_id_isar0_el1_fieldset_0_bitcount">BitCount, bits \[7:4\]</span>  
Indicates the implemented Bit Counting instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **BitCount** | **Meaning**       |
|--------------|-------------------|
| `'0000'`     | None implemented. |
| `'0001'`     | Adds `CLZ`.       |

All other values are reserved.

In Armv8-A, the only permitted value is `'0001'`.

Access to this field is RO.

<span id="field_aarch64_id_isar0_el1_fieldset_0_swap">Swap, bits \[3:0\]</span>  
Indicates the implemented Swap instructions in the A32 instruction set.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **Swap** | **Meaning**            |
|----------|------------------------|
| `'0000'` | None implemented.      |
| `'0001'` | Adds `SWP` and `SWPB`. |

All other values are reserved.

In Armv8-A, the only permitted value is `'0000'`.

Access to this field is RO.

<!-- -->

<span id="fieldset_aarch64_id_isar0_el1_fieldset_1">Otherwise:</span>  
<div id="aarch64_id_isar0_el1_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a845?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a845" />

</div>

<span id="field_aarch64_id_isar0_el1_fieldset_1_reserved">Bits \[63:0\]</span>  
Reserved, <span class="small">UNKNOWN</span>.

###### Accessing ID_ISAR0_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, ID_ISAR0_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0000'` | `'0010'` | `'000'` |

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
            X{64}(t) = DirectReadID_ISAR0_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadID_ISAR0_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadID_ISAR0_EL1();
    end;
