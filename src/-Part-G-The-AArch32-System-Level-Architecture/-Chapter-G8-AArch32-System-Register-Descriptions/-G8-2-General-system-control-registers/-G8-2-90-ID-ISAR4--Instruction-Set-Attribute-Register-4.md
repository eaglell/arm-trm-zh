##### ​G8.2.90
ID_ISAR4, Instruction Set Attribute Register 4

##### G8.2.90 ID_ISAR4, Instruction Set Attribute Register 4

The ID_ISAR4 characteristics are:

Purpose  
Provides information about the instruction sets implemented by the PE in AArch32 state.

Must be interpreted with <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-86-ID-ISAR0--Instruction-Set-Attribute-Register-0?lang=en#reg_aarch32_id_isar0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-86-ID-ISAR0--Instruction-Set-Attribute-Register-0?lang=en#reg_aarch32_id_isar0">ID_ISAR0</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-87-ID-ISAR1--Instruction-Set-Attribute-Register-1?lang=en#reg_aarch32_id_isar1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-87-ID-ISAR1--Instruction-Set-Attribute-Register-1?lang=en#reg_aarch32_id_isar1">ID_ISAR1</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-88-ID-ISAR2--Instruction-Set-Attribute-Register-2?lang=en#reg_aarch32_id_isar2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-88-ID-ISAR2--Instruction-Set-Attribute-Register-2?lang=en#reg_aarch32_id_isar2">ID_ISAR2</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-89-ID-ISAR3--Instruction-Set-Attribute-Register-3?lang=en#reg_aarch32_id_isar3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-89-ID-ISAR3--Instruction-Set-Attribute-Register-3?lang=en#reg_aarch32_id_isar3">ID_ISAR3</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-91-ID-ISAR5--Instruction-Set-Attribute-Register-5?lang=en#reg_aarch32_id_isar5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-91-ID-ISAR5--Instruction-Set-Attribute-Register-5?lang=en#reg_aarch32_id_isar5">ID_ISAR5</a>.

For general information about the interpretation of the ID registers, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#chdidagf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#chdidagf">‘Principles of the ID scheme for fields in ID registers’</a>.

<!-- -->

Configuration  
AArch32 System register ID_ISAR4 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-106-ID-ISAR4-EL1--AArch32-Instruction-Set-Attribute-Register-4?lang=en#reg_aarch64_id_isar4_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-106-ID-ISAR4-EL1--AArch32-Instruction-Set-Attribute-Register-4?lang=en#reg_aarch64_id_isar4_el1">ID_ISAR4_EL1[31:0]</a>.

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to ID_ISAR4 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
ID_ISAR4 is a 32-bit register.

###### Field descriptions

<div id="aarch32_id_isar4_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a83f?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a83f" />

</div>

<span id="field_aarch32_id_isar4_fieldset_0_swp_frac">SWP_frac, bits \[31:28\]</span>  
Indicates support for the memory system locking the bus for `SWP` or `SWPB` instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SWP_frac** | **Meaning**                                                                                                                                                                                                                                 |
|--------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`     | `SWP` or `SWPB` instructions not implemented.                                                                                                                                                                                               |
| `'0001'`     | `SWP` or `SWPB` implemented but only in a uniprocessor context. `SWP` and `SWPB` do not guarantee whether memory accesses from other Requesters can come between the load memory access and the store memory access of the `SWP` or `SWPB`. |

All other values are reserved. This field is valid only if <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-86-ID-ISAR0--Instruction-Set-Attribute-Register-0?lang=en#reg_aarch32_id_isar0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-86-ID-ISAR0--Instruction-Set-Attribute-Register-0?lang=en#reg_aarch32_id_isar0">ID_ISAR0</a>.Swap is `'0000'`.

In Armv8, the only permitted value is `'0000'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar4_fieldset_0_psr_m">PSR_M, bits \[27:24\]</span>  
Indicates the implemented M-profile instructions to modify the PSRs.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **PSR_M** | **Meaning**                                                           |
|-----------|-----------------------------------------------------------------------|
| `'0000'`  | None implemented.                                                     |
| `'0001'`  | Adds the M-profile forms of the `CPS`, `MRS`, and `MSR` instructions. |

All other values are reserved.

In Armv8, the only permitted value is `'0000'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar4_fieldset_0_synchprim_frac">SynchPrim_frac, bits \[23:20\]</span>  
Used in conjunction with <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-89-ID-ISAR3--Instruction-Set-Attribute-Register-3?lang=en#reg_aarch32_id_isar3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-89-ID-ISAR3--Instruction-Set-Attribute-Register-3?lang=en#reg_aarch32_id_isar3">ID_ISAR3</a>.SynchPrim to indicate the implemented Synchronization Primitive instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SynchPrim_frac** | **Meaning**                                                                                                                                                                                                                                                             |
|--------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`           | If SynchPrim == `'0000'`, no Synchronization Primitives implemented. If SynchPrim == `'0001'`, adds the `LDREX` and `STREX` instructions. If SynchPrim == `'0010'`, also adds the `CLREX`, `LDREXB`, `LDREXH`, `STREXB`, `STREXH`, `LDREXD`, and `STREXD` instructions. |
| `'0011'`           | If SynchPrim == `'0001'`, adds the `LDREX`, `STREX`, `CLREX`, `LDREXB`, `LDREXH`, `STREXB`, and `STREXH` instructions.                                                                                                                                                  |

All other combinations of SynchPrim and SynchPrim_frac are reserved.

In Armv8, the only permitted value is `'0000'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar4_fieldset_0_barrier">Barrier, bits \[19:16\]</span>  
Indicates support for Barrier instructions `DMB`, `DSB`, and `ISB` in the T32 and A32 instruction sets.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **Barrier** | **Meaning**                                                                                                             |
|-------------|-------------------------------------------------------------------------------------------------------------------------|
| `'0000'`    | None implemented. Barrier operations are provided only as System instructions in the (coproc==`'1111'`) encoding space. |
| `'0001'`    | The specified instructions are implemented.                                                                             |

All other values are reserved.

In Armv8, the only permitted value is `'0001'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar4_fieldset_0_smc">SMC, bits \[15:12\]</span>  
Indicates the implemented `SMC` instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SMC**  | **Meaning**                 |
|----------|-----------------------------|
| `'0000'` | None implemented.           |
| `'0001'` | Adds the `SMC` instruction. |

All other values are reserved.

In Armv8, the permitted values are:

- If EL3 is implemented, the only permitted value is `'0001'`.

- If neither EL3 nor EL2 is implemented, the only permitted value is `'0000'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar4_fieldset_0_writeback">Writeback, bits \[11:8\]</span>  
Indicates the support for Writeback addressing modes.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **Writeback** | **Meaning**                                                                                                                                                                                |
|---------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`      | Basic support. Only the `LDM`, `STM`, `PUSH`, `POP`, `SRS`, and `RFE` instructions support writeback addressing modes. These instructions support all of their writeback addressing modes. |
| `'0001'`      | Adds support for all of the writeback addressing modes.                                                                                                                                    |

All other values are reserved.

In Armv8, the only permitted value is `'0001'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar4_fieldset_0_withshifts">WithShifts, bits \[7:4\]</span>  
Indicates the support for instructions with shifts.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **WithShifts** | **Meaning**                                                                                                    |
|----------------|----------------------------------------------------------------------------------------------------------------|
| `'0000'`       | Nonzero shifts supported only in `MOV` and shift instructions.                                                 |
| `'0001'`       | Adds support for shifts of loads and stores over the range LSL 0-3.                                            |
| `'0011'`       | As for `'0001'`, and adds support for other constant shift options, both on load/store and other instructions. |
| `'0100'`       | As for `'0011'`, and adds support for register-controlled shift options.                                       |

All other values are reserved.

In Armv8, the only permitted value is `'0100'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar4_fieldset_0_unpriv">Unpriv, bits \[3:0\]</span>  
Indicates the implemented unprivileged instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **Unpriv** | **Meaning**                                                                          |
|------------|--------------------------------------------------------------------------------------|
| `'0000'`   | None implemented. No T variant instructions are implemented.                         |
| `'0001'`   | Adds the `LDRBT`, `LDRT`, `STRBT`, and `STRT` instructions.                          |
| `'0010'`   | As for `'0001'`, and adds the `LDRHT`, `LDRSBT`, `LDRSHT`, and `STRHT` instructions. |

All other values are reserved.

In Armv8, the only permitted value is `'0010'`.

Access to this field is RO.

###### Accessing ID_ISAR4

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0000'` | `'0010'` | `'100'`  |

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
            R(t) = DirectReadID_ISAR4();
        end;
    elsif PSTATE.EL == EL2 then
        R(t) = DirectReadID_ISAR4();
    elsif PSTATE.EL == EL3 then
        R(t) = DirectReadID_ISAR4();
    end;
