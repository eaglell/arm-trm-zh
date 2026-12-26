##### ​G8.2.88
ID_ISAR2, Instruction Set Attribute Register 2

##### G8.2.88 ID_ISAR2, Instruction Set Attribute Register 2

The ID_ISAR2 characteristics are:

Purpose  
Provides information about the instruction sets implemented by the PE in AArch32 state.

Must be interpreted with <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-86-ID-ISAR0--Instruction-Set-Attribute-Register-0?lang=en#reg_aarch32_id_isar0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-86-ID-ISAR0--Instruction-Set-Attribute-Register-0?lang=en#reg_aarch32_id_isar0">ID_ISAR0</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-87-ID-ISAR1--Instruction-Set-Attribute-Register-1?lang=en#reg_aarch32_id_isar1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-87-ID-ISAR1--Instruction-Set-Attribute-Register-1?lang=en#reg_aarch32_id_isar1">ID_ISAR1</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-89-ID-ISAR3--Instruction-Set-Attribute-Register-3?lang=en#reg_aarch32_id_isar3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-89-ID-ISAR3--Instruction-Set-Attribute-Register-3?lang=en#reg_aarch32_id_isar3">ID_ISAR3</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-90-ID-ISAR4--Instruction-Set-Attribute-Register-4?lang=en#reg_aarch32_id_isar4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-90-ID-ISAR4--Instruction-Set-Attribute-Register-4?lang=en#reg_aarch32_id_isar4">ID_ISAR4</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-91-ID-ISAR5--Instruction-Set-Attribute-Register-5?lang=en#reg_aarch32_id_isar5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-91-ID-ISAR5--Instruction-Set-Attribute-Register-5?lang=en#reg_aarch32_id_isar5">ID_ISAR5</a>.

For general information about the interpretation of the ID registers see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#chdidagf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#chdidagf">‘Principles of the ID scheme for fields in ID registers’</a>.

<!-- -->

Configuration  
AArch32 System register ID_ISAR2 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-104-ID-ISAR2-EL1--AArch32-Instruction-Set-Attribute-Register-2?lang=en#reg_aarch64_id_isar2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-104-ID-ISAR2-EL1--AArch32-Instruction-Set-Attribute-Register-2?lang=en#reg_aarch64_id_isar2_el1">ID_ISAR2_EL1[31:0]</a>.

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to ID_ISAR2 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
ID_ISAR2 is a 32-bit register.

###### Field descriptions

<div id="aarch32_id_isar2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8994b?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8994b" />

</div>

<span id="field_aarch32_id_isar2_fieldset_0_reversal">Reversal, bits \[31:28\]</span>  
Indicates the implemented Reversal instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **Reversal** | **Meaning**                                        |
|--------------|----------------------------------------------------|
| `'0000'`     | None implemented.                                  |
| `'0001'`     | Adds the `REV`, `REV16`, and `REVSH` instructions. |
| `'0010'`     | As for `'0001'`, and adds the `RBIT` instruction.  |

All other values are reserved.

In Armv8, the only permitted value is `'0010'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar2_fieldset_0_psr_ar">PSR_AR, bits \[27:24\]</span>  
Indicates the implemented A and R-profile instructions to manipulate the PSR.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **PSR_AR** | **Meaning**                                                                                            |
|------------|--------------------------------------------------------------------------------------------------------|
| `'0000'`   | None implemented.                                                                                      |
| `'0001'`   | Adds the `MRS` and `MSR` instructions, and the exception return forms of data-processing instructions. |

All other values are reserved.

In Armv8, the only permitted value is `'0001'`.

The exception return forms of the data-processing instructions are:

- In the A32 instruction set, data-processing instructions with the PC as the destination and the S bit set. These instructions might be affected by the WithShifts attribute.
- In the T32 instruction set, the `SUBS PC`, `LR`, `#N` instruction.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar2_fieldset_0_multu">MultU, bits \[23:20\]</span>  
Indicates the implemented advanced unsigned Multiply instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **MultU** | **Meaning**                                        |
|-----------|----------------------------------------------------|
| `'0000'`  | None implemented.                                  |
| `'0001'`  | Adds the `UMULL` and `UMLAL` instructions.         |
| `'0010'`  | As for `'0001'`, and adds the `UMAAL` instruction. |

All other values are reserved.

In Armv8, the only permitted value is `'0010'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar2_fieldset_0_mults">MultS, bits \[19:16\]</span>  
Indicates the implemented advanced signed Multiply instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **MultS** | **Meaning**                                                                                                                                                                                                                                         |
|-----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`  | None implemented.                                                                                                                                                                                                                                   |
| `'0001'`  | Adds the `SMULL` and `SMLAL` instructions.                                                                                                                                                                                                          |
| `'0010'`  | As for `'0001'`, and adds the `SMLABB`, `SMLABT`, `SMLALBB`, `SMLALBT`, `SMLALTB`, `SMLALTT`, `SMLATB`, `SMLATT`, `SMLAWB`, `SMLAWT`, `SMULBB`, `SMULBT`, `SMULTB`, `SMULTT`, `SMULWB`, and `SMULWT` instructions. Also adds the Q bit in the PSRs. |
| `'0011'`  | As for `'0010'`, and adds the `SMLAD`, `SMLADX`, `SMLALD`, `SMLALDX`, `SMLSD`, `SMLSDX`, `SMLSLD`, `SMLSLDX`, `SMMLA`, `SMMLAR`, `SMMLS`, `SMMLSR`, `SMMUL`, `SMMULR`, `SMUAD`, `SMUADX`, `SMUSD`, and `SMUSDX` instructions.                       |

All other values are reserved.

In Armv8, the only permitted value is `'0011'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar2_fieldset_0_mult">Mult, bits \[15:12\]</span>  
Indicates the implemented additional Multiply instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **Mult** | **Meaning**                                                                   |
|----------|-------------------------------------------------------------------------------|
| `'0000'` | No additional instructions implemented. This means only `MUL` is implemented. |
| `'0001'` | Adds the `MLA` instruction.                                                   |
| `'0010'` | As for `'0001'`, and adds the `MLS` instruction.                              |

All other values are reserved.

In Armv8, the only permitted value is `'0010'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar2_fieldset_0_multiaccessint">MultiAccessInt, bits \[11:8\]</span>  
Indicates the support for interruptible multi-access instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **MultiAccessInt** | **Meaning**                                                                    |
|--------------------|--------------------------------------------------------------------------------|
| `'0000'`           | No support. This means the `LDM` and `STM` instructions are not interruptible. |
| `'0001'`           | `LDM` and `STM` instructions are restartable.                                  |
| `'0010'`           | `LDM` and `STM` instructions are continuable.                                  |

All other values are reserved.

In Armv8, the only permitted value is `'0000'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar2_fieldset_0_memhint">MemHint, bits \[7:4\]</span>  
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

In Armv8, the only permitted value is `'0100'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar2_fieldset_0_loadstore">LoadStore, bits \[3:0\]</span>  
Indicates the implemented additional load/store instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **LoadStore** | **Meaning**                                                                                                                                                                                              |
|---------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`      | No additional load/store instructions implemented.                                                                                                                                                       |
| `'0001'`      | Adds the `LDRD` and `STRD` instructions.                                                                                                                                                                 |
| `'0010'`      | As for `'0001'`, and adds the Load Acquire (`LDAB`, `LDAH`, `LDA`, `LDAEXB`, `LDAEXH`, `LDAEX`, `LDAEXD`) and Store Release (`STLB`, `STLH`, `STL`, `STLEXB`, `STLEXH`, `STLEX`, `STLEXD`) instructions. |

All other values are reserved.

In Armv8, the only permitted value is `'0010'`.

Access to this field is RO.

###### Accessing ID_ISAR2

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0000'` | `'0010'` | `'010'`  |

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
            R(t) = DirectReadID_ISAR2();
        end;
    elsif PSTATE.EL == EL2 then
        R(t) = DirectReadID_ISAR2();
    elsif PSTATE.EL == EL3 then
        R(t) = DirectReadID_ISAR2();
    end;
