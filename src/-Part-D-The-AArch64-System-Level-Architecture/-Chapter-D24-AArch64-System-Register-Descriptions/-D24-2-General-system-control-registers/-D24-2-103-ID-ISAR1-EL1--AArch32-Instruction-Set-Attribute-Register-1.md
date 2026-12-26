##### ​D24.2.103
ID_ISAR1_EL1, AArch32 Instruction Set Attribute Register
1

##### D24.2.103 ID_ISAR1_EL1, AArch32 Instruction Set Attribute Register 1

The ID_ISAR1_EL1 characteristics are:

Purpose  
Provides information about the instruction sets implemented by the PE in AArch32 state.

Must be interpreted with <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-102-ID-ISAR0-EL1--AArch32-Instruction-Set-Attribute-Register-0?lang=en#reg_aarch64_id_isar0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-102-ID-ISAR0-EL1--AArch32-Instruction-Set-Attribute-Register-0?lang=en#reg_aarch64_id_isar0_el1">ID_ISAR0_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-104-ID-ISAR2-EL1--AArch32-Instruction-Set-Attribute-Register-2?lang=en#reg_aarch64_id_isar2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-104-ID-ISAR2-EL1--AArch32-Instruction-Set-Attribute-Register-2?lang=en#reg_aarch64_id_isar2_el1">ID_ISAR2_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-105-ID-ISAR3-EL1--AArch32-Instruction-Set-Attribute-Register-3?lang=en#reg_aarch64_id_isar3_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-105-ID-ISAR3-EL1--AArch32-Instruction-Set-Attribute-Register-3?lang=en#reg_aarch64_id_isar3_el1">ID_ISAR3_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-106-ID-ISAR4-EL1--AArch32-Instruction-Set-Attribute-Register-4?lang=en#reg_aarch64_id_isar4_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-106-ID-ISAR4-EL1--AArch32-Instruction-Set-Attribute-Register-4?lang=en#reg_aarch64_id_isar4_el1">ID_ISAR4_EL1</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-107-ID-ISAR5-EL1--AArch32-Instruction-Set-Attribute-Register-5?lang=en#reg_aarch64_id_isar5_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-107-ID-ISAR5-EL1--AArch32-Instruction-Set-Attribute-Register-5?lang=en#reg_aarch64_id_isar5_el1">ID_ISAR5_EL1</a>.

For general information about the interpretation of the ID registers see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi">‘Principles of the ID scheme for fields in ID registers’</a>.

<!-- -->

Configuration  
AArch64 System register ID_ISAR1_EL1 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-87-ID-ISAR1--Instruction-Set-Attribute-Register-1?lang=en#reg_aarch32_id_isar1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-87-ID-ISAR1--Instruction-Set-Attribute-Register-1?lang=en#reg_aarch32_id_isar1">ID_ISAR1[31:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ID_ISAR1_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
ID_ISAR1_EL1 is a 64-bit register.

###### Field descriptions

<span id="fieldset_aarch64_id_isar1_el1_fieldset_0">When FEAT_AA32 is implemented:</span>  
<div id="aarch64_id_isar1_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a821?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a821" />

</div>

<span id="field_aarch64_id_isar1_el1_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_id_isar1_el1_fieldset_0_jazelle">Jazelle, bits \[31:28\]</span>  
Indicates the implemented Jazelle extension instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **Jazelle** | **Meaning**                                                                                                                         |
|-------------|-------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`    | No support for Jazelle.                                                                                                             |
| `'0001'`    | Adds the `BXJ` instruction and the J bit in the PSR. This setting might indicate a trivial implementation of the Jazelle extension. |

All other values are reserved.

In Armv8-A, the only permitted value is `'0001'`.

Access to this field is RO.

<span id="field_aarch64_id_isar1_el1_fieldset_0_interwork">Interwork, bits \[27:24\]</span>  
Indicates the implemented Interworking instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **Interwork** | **Meaning**                                                                                                                                                            |
|---------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`      | None implemented.                                                                                                                                                      |
| `'0001'`      | Adds the `BX` instruction, and the T bit in the PSR.                                                                                                                   |
| `'0010'`      | As for `'0001'`, and adds the `BLX` instruction. PC loads have BX-like behavior.                                                                                       |
| `'0011'`      | As for `'0010'`, and guarantees that data-processing instructions in the A32 instruction set with the PC as the destination and the S bit clear have BX-like behavior. |

All other values are reserved.

In Armv8-A, the only permitted value is `'0011'`.

Access to this field is RO.

<span id="field_aarch64_id_isar1_el1_fieldset_0_immediate">Immediate, bits \[23:20\]</span>  
Indicates support for the following data-processing instructions with long immediates:

- The `MOVT` instruction.
- The `MOV` instruction encodings with zero-extended 16-bit immediates.
- The T32 `ADD` and `SUB` instruction encodings with zero-extended 12-bit immediates, and the other `ADD`, `ADR`, and `SUB` encodings cross-referenced by the pseudocode for those encodings.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **Immediate** | **Meaning**                                     |
|---------------|-------------------------------------------------|
| `'0000'`      | The specified instructions are not implemented. |
| `'0001'`      | The specified instructions are implemented.     |

All other values are reserved.

In Armv8-A, the only permitted value is `'0001'`.

Access to this field is RO.

<span id="field_aarch64_id_isar1_el1_fieldset_0_ifthen">IfThen, bits \[19:16\]</span>  
Indicates the implemented If-Then instructions in the T32 instruction set.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **IfThen** | **Meaning**                                            |
|------------|--------------------------------------------------------|
| `'0000'`   | None implemented.                                      |
| `'0001'`   | Adds the IT instructions, and the IT bits in the PSRs. |

All other values are reserved.

In Armv8-A, the only permitted value is `'0001'`.

Access to this field is RO.

<span id="field_aarch64_id_isar1_el1_fieldset_0_extend">Extend, bits \[15:12\]</span>  
Indicates the implemented Extend instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **Extend** | **Meaning**                                                                                                                        |
|------------|------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`   | No scalar sign-extend or zero-extend instructions are implemented, where scalar instructions means non-Advanced SIMD instructions. |
| `'0001'`   | Adds the `SXTB`, `SXTH`, `UXTB`, and `UXTH` instructions.                                                                          |
| `'0010'`   | As for `'0001'`, and adds the `SXTB16`, `SXTAB`, `SXTAB16`, `SXTAH`, `UXTB16`, `UXTAB`, `UXTAB16`, and `UXTAH` instructions.       |

All other values are reserved.

In Armv8-A, the only permitted value is `'0010'`.

Access to this field is RO.

<span id="field_aarch64_id_isar1_el1_fieldset_0_except_ar">Except_AR, bits \[11:8\]</span>  
Indicates the implemented A and R-profile exception-handling instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **Except_AR** | **Meaning**                                                                                    |
|---------------|------------------------------------------------------------------------------------------------|
| `'0000'`      | None implemented.                                                                              |
| `'0001'`      | Adds the `SRS` and `RFE` instructions, and the A and R-profile forms of the `CPS` instruction. |

All other values are reserved.

In Armv8-A, the only permitted value is `'0001'`.

Access to this field is RO.

<span id="field_aarch64_id_isar1_el1_fieldset_0_except">Except, bits \[7:4\]</span>  
Indicates the implemented exception-handling instructions in the A32 instruction set.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **Except** | **Meaning**                                                                                                                            |
|------------|----------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`   | Not implemented. This indicates that the User bank and Exception return forms of the `LDM` and `STM` instructions are not implemented. |
| `'0001'`   | Adds the `LDM` (exception return), `LDM` (user registers), and `STM` (user registers) instruction versions.                            |

All other values are reserved.

In Armv8-A, the only permitted value is `'0001'`.

Access to this field is RO.

<span id="field_aarch64_id_isar1_el1_fieldset_0_endian">Endian, bits \[3:0\]</span>  
Indicates the implemented Endian instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **Endian** | **Meaning**                                               |
|------------|-----------------------------------------------------------|
| `'0000'`   | None implemented.                                         |
| `'0001'`   | Adds the `SETEND` instruction, and the E bit in the PSRs. |

All other values are reserved.

In Armv8-A, the permitted values are `'0000'` and `'0001'`.

Access to this field is RO.

<!-- -->

<span id="fieldset_aarch64_id_isar1_el1_fieldset_1">Otherwise:</span>  
<div id="aarch64_id_isar1_el1_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a68c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a68c" />

</div>

<span id="field_aarch64_id_isar1_el1_fieldset_1_reserved">Bits \[63:0\]</span>  
Reserved, <span class="small">UNKNOWN</span>.

###### Accessing ID_ISAR1_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, ID_ISAR1_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0000'` | `'0010'` | `'001'` |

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
            X{64}(t) = DirectReadID_ISAR1_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadID_ISAR1_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadID_ISAR1_EL1();
    end;
