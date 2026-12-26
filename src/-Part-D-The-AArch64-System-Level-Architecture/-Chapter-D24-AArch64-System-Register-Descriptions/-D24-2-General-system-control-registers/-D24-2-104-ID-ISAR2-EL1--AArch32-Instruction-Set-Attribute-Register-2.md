##### ​D24.2.104
ID_ISAR2_EL1, AArch32 Instruction Set Attribute Register
2

##### D24.2.104 ID_ISAR2_EL1, AArch32 Instruction Set Attribute Register 2

The ID_ISAR2_EL1 characteristics are:

Purpose  
Provides information about the instruction sets implemented by the PE in AArch32 state.

Must be interpreted with <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-102-ID-ISAR0-EL1--AArch32-Instruction-Set-Attribute-Register-0?lang=en#reg_aarch64_id_isar0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-102-ID-ISAR0-EL1--AArch32-Instruction-Set-Attribute-Register-0?lang=en#reg_aarch64_id_isar0_el1">ID_ISAR0_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-103-ID-ISAR1-EL1--AArch32-Instruction-Set-Attribute-Register-1?lang=en#reg_aarch64_id_isar1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-103-ID-ISAR1-EL1--AArch32-Instruction-Set-Attribute-Register-1?lang=en#reg_aarch64_id_isar1_el1">ID_ISAR1_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-105-ID-ISAR3-EL1--AArch32-Instruction-Set-Attribute-Register-3?lang=en#reg_aarch64_id_isar3_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-105-ID-ISAR3-EL1--AArch32-Instruction-Set-Attribute-Register-3?lang=en#reg_aarch64_id_isar3_el1">ID_ISAR3_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-106-ID-ISAR4-EL1--AArch32-Instruction-Set-Attribute-Register-4?lang=en#reg_aarch64_id_isar4_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-106-ID-ISAR4-EL1--AArch32-Instruction-Set-Attribute-Register-4?lang=en#reg_aarch64_id_isar4_el1">ID_ISAR4_EL1</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-107-ID-ISAR5-EL1--AArch32-Instruction-Set-Attribute-Register-5?lang=en#reg_aarch64_id_isar5_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-107-ID-ISAR5-EL1--AArch32-Instruction-Set-Attribute-Register-5?lang=en#reg_aarch64_id_isar5_el1">ID_ISAR5_EL1</a>.

For general information about the interpretation of the ID registers see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi">‘Principles of the ID scheme for fields in ID registers’</a>.

<!-- -->

Configuration  
AArch64 System register ID_ISAR2_EL1 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-88-ID-ISAR2--Instruction-Set-Attribute-Register-2?lang=en#reg_aarch32_id_isar2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-88-ID-ISAR2--Instruction-Set-Attribute-Register-2?lang=en#reg_aarch32_id_isar2">ID_ISAR2[31:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ID_ISAR2_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
ID_ISAR2_EL1 is a 64-bit register.

###### Field descriptions

<span id="fieldset_aarch64_id_isar2_el1_fieldset_0">When FEAT_AA32 is implemented:</span>  
<div id="aarch64_id_isar2_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a35f?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a35f" />

</div>

<span id="field_aarch64_id_isar2_el1_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_id_isar2_el1_fieldset_0_reversal">Reversal, bits \[31:28\]</span>  
Indicates the implemented Reversal instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **Reversal** | **Meaning**                                        |
|--------------|----------------------------------------------------|
| `'0000'`     | None implemented.                                  |
| `'0001'`     | Adds the `REV`, `REV16`, and `REVSH` instructions. |
| `'0010'`     | As for `'0001'`, and adds the `RBIT` instruction.  |

All other values are reserved.

In Armv8-A, the only permitted value is `'0010'`.

Access to this field is RO.

<span id="field_aarch64_id_isar2_el1_fieldset_0_psr_ar">PSR_AR, bits \[27:24\]</span>  
Indicates the implemented A and R-profile instructions to manipulate the PSR.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **PSR_AR** | **Meaning**                                                                                            |
|------------|--------------------------------------------------------------------------------------------------------|
| `'0000'`   | None implemented.                                                                                      |
| `'0001'`   | Adds the `MRS` and `MSR` instructions, and the exception return forms of data-processing instructions. |

All other values are reserved.

In Armv8-A, the only permitted value is `'0001'`.

The exception return forms of the data-processing instructions are:

- In the A32 instruction set, data-processing instructions with the PC as the destination and the S bit set. These instructions might be affected by the WithShifts attribute.
- In the T32 instruction set, the `SUBS` PC,LR,#N instruction.

Access to this field is RO.

<span id="field_aarch64_id_isar2_el1_fieldset_0_multu">MultU, bits \[23:20\]</span>  
Indicates the implemented advanced unsigned Multiply instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **MultU** | **Meaning**                                        |
|-----------|----------------------------------------------------|
| `'0000'`  | None implemented.                                  |
| `'0001'`  | Adds the `UMULL` and `UMLAL` instructions.         |
| `'0010'`  | As for `'0001'`, and adds the `UMAAL` instruction. |

All other values are reserved.

In Armv8-A, the only permitted value is `'0010'`.

Access to this field is RO.

<span id="field_aarch64_id_isar2_el1_fieldset_0_mults">MultS, bits \[19:16\]</span>  
Indicates the implemented advanced signed Multiply instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **MultS** | **Meaning**                                                                                                                                                                                                                                         |
|-----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`  | None implemented.                                                                                                                                                                                                                                   |
| `'0001'`  | Adds the `SMULL` and `SMLAL` instructions.                                                                                                                                                                                                          |
| `'0010'`  | As for `'0001'`, and adds the `SMLABB`, `SMLABT`, `SMLALBB`, `SMLALBT`, `SMLALTB`, `SMLALTT`, `SMLATB`, `SMLATT`, `SMLAWB`, `SMLAWT`, `SMULBB`, `SMULBT`, `SMULTB`, `SMULTT`, `SMULWB`, and `SMULWT` instructions. Also adds the Q bit in the PSRs. |
| `'0011'`  | As for `'0010'`, and adds the `SMLAD`, `SMLADX`, `SMLALD`, `SMLALDX`, `SMLSD`, `SMLSDX`, `SMLSLD`, `SMLSLDX`, `SMMLA`, `SMMLAR`, `SMMLS`, `SMMLSR`, `SMMUL`, `SMMULR`, `SMUAD`, `SMUADX`, `SMUSD`, and `SMUSDX` instructions.                       |

All other values are reserved.

In Armv8-A, the only permitted value is `'0011'`.

Access to this field is RO.

<span id="field_aarch64_id_isar2_el1_fieldset_0_mult">Mult, bits \[15:12\]</span>  
Indicates the implemented additional Multiply instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **Mult** | **Meaning**                                                                   |
|----------|-------------------------------------------------------------------------------|
| `'0000'` | No additional instructions implemented. This means only `MUL` is implemented. |
| `'0001'` | Adds the `MLA` instruction.                                                   |
| `'0010'` | As for `'0001'`, and adds the `MLS` instruction.                              |

All other values are reserved.

In Armv8-A, the only permitted value is `'0010'`.

Access to this field is RO.

<span id="field_aarch64_id_isar2_el1_fieldset_0_multiaccessint">MultiAccessInt, bits \[11:8\]</span>  
Indicates the support for interruptible multi-access instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **MultiAccessInt** | **Meaning**                                                                    |
|--------------------|--------------------------------------------------------------------------------|
| `'0000'`           | No support. This means the `LDM` and `STM` instructions are not interruptible. |
| `'0001'`           | `LDM` and `STM` instructions are restartable.                                  |
| `'0010'`           | `LDM` and `STM` instructions are continuable.                                  |

All other values are reserved.

In Armv8-A, the only permitted value is `'0000'`.

Access to this field is RO.

<span id="field_aarch64_id_isar2_el1_fieldset_0_memhint">MemHint, bits \[7:4\]</span>  
Indicates the implemented Memory Hint instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **MemHint** | **Meaning**                                                                 |
|-------------|-----------------------------------------------------------------------------|
| `'0000'`    | None implemented.                                                           |
| `'0001'`    | Adds the `PLD` instruction.                                                 |
| `'0010'`    | Adds the `PLD` instruction. (`'0001'` and `'0010'` have identical effects.) |
| `'0011'`    | As for `'0001'` (or `'0010'`), and adds the `PLI` instruction.              |
| `'0100'`    | As for `'0011'`, and adds the `PLDW` instruction.                           |

All other values are reserved.

In Armv8-A, the only permitted value is `'0100'`.

Access to this field is RO.

<span id="field_aarch64_id_isar2_el1_fieldset_0_loadstore">LoadStore, bits \[3:0\]</span>  
Indicates the implemented additional load/store instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **LoadStore** | **Meaning**                                                                                                                                                                                              |
|---------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`      | No additional load/store instructions implemented.                                                                                                                                                       |
| `'0001'`      | Adds the `LDRD` and `STRD` instructions.                                                                                                                                                                 |
| `'0010'`      | As for `'0001'`, and adds the Load Acquire (`LDAB`, `LDAH`, `LDA`, `LDAEXB`, `LDAEXH`, `LDAEX`, `LDAEXD`) and Store Release (`STLB`, `STLH`, `STL`, `STLEXB`, `STLEXH`, `STLEX`, `STLEXD`) instructions. |

All other values are reserved.

In Armv8-A, the only permitted value is `'0010'`.

Access to this field is RO.

<!-- -->

<span id="fieldset_aarch64_id_isar2_el1_fieldset_1">Otherwise:</span>  
<div id="aarch64_id_isar2_el1_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed89883?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed89883" />

</div>

<span id="field_aarch64_id_isar2_el1_fieldset_1_reserved">Bits \[63:0\]</span>  
Reserved, <span class="small">UNKNOWN</span>.

###### Accessing ID_ISAR2_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, ID_ISAR2_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0000'` | `'0010'` | `'010'` |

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
            X{64}(t) = DirectReadID_ISAR2_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadID_ISAR2_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadID_ISAR2_EL1();
    end;
