##### ​G8.2.89
ID_ISAR3, Instruction Set Attribute Register 3

##### G8.2.89 ID_ISAR3, Instruction Set Attribute Register 3

The ID_ISAR3 characteristics are:

Purpose  
Provides information about the instruction sets implemented by the PE in AArch32 state.

Must be interpreted with <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-86-ID-ISAR0--Instruction-Set-Attribute-Register-0?lang=en#reg_aarch32_id_isar0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-86-ID-ISAR0--Instruction-Set-Attribute-Register-0?lang=en#reg_aarch32_id_isar0">ID_ISAR0</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-87-ID-ISAR1--Instruction-Set-Attribute-Register-1?lang=en#reg_aarch32_id_isar1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-87-ID-ISAR1--Instruction-Set-Attribute-Register-1?lang=en#reg_aarch32_id_isar1">ID_ISAR1</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-88-ID-ISAR2--Instruction-Set-Attribute-Register-2?lang=en#reg_aarch32_id_isar2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-88-ID-ISAR2--Instruction-Set-Attribute-Register-2?lang=en#reg_aarch32_id_isar2">ID_ISAR2</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-90-ID-ISAR4--Instruction-Set-Attribute-Register-4?lang=en#reg_aarch32_id_isar4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-90-ID-ISAR4--Instruction-Set-Attribute-Register-4?lang=en#reg_aarch32_id_isar4">ID_ISAR4</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-91-ID-ISAR5--Instruction-Set-Attribute-Register-5?lang=en#reg_aarch32_id_isar5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-91-ID-ISAR5--Instruction-Set-Attribute-Register-5?lang=en#reg_aarch32_id_isar5">ID_ISAR5</a>.

For general information about the interpretation of the ID registers see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#chdidagf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#chdidagf">‘Principles of the ID scheme for fields in ID registers’</a>.

<!-- -->

Configuration  
AArch32 System register ID_ISAR3 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-105-ID-ISAR3-EL1--AArch32-Instruction-Set-Attribute-Register-3?lang=en#reg_aarch64_id_isar3_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-105-ID-ISAR3-EL1--AArch32-Instruction-Set-Attribute-Register-3?lang=en#reg_aarch64_id_isar3_el1">ID_ISAR3_EL1[31:0]</a>.

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to ID_ISAR3 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
ID_ISAR3 is a 32-bit register.

###### Field descriptions

<div id="aarch32_id_isar3_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89a7b?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89a7b" />

</div>

<span id="field_aarch32_id_isar3_fieldset_0_t32ee">T32EE, bits \[31:28\]</span>  
Indicates the implemented T32EE instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **T32EE** | **Meaning**                                                                                           |
|-----------|-------------------------------------------------------------------------------------------------------|
| `'0000'`  | None implemented.                                                                                     |
| `'0001'`  | Adds the `ENTERX` and `LEAVEX` instructions, and modifies the load behavior to include null checking. |

All other values are reserved.

In Armv8, the only permitted value is `'0000'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar3_fieldset_0_truenop">TrueNOP, bits \[27:24\]</span>  
Indicates the implemented true `NOP` instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **TrueNOP** | **Meaning**                                                                                                               |
|-------------|---------------------------------------------------------------------------------------------------------------------------|
| `'0000'`    | None implemented. This means there are no `NOP` instructions that do not have any register dependencies.                  |
| `'0001'`    | Adds true `NOP` instructions in both the T32 and A32 instruction sets. This also permits additional NOP-compatible hints. |

All other values are reserved.

In Armv8, the only permitted value is `'0001'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar3_fieldset_0_t32copy">T32Copy, bits \[23:20\]</span>  
Indicates the support for T32 non flag-setting `MOV` instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **T32Copy** | **Meaning**                                                                                                                                                               |
|-------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`    | Not supported. This means that in the T32 instruction set, encoding T1 of the `MOV` (register) instruction does not support a copy from a low register to a low register. |
| `'0001'`    | Adds support for T32 instruction set encoding T1 of the `MOV` (register) instruction, copying from a low register to a low register.                                      |

All other values are reserved.

In Armv8, the only permitted value is `'0001'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar3_fieldset_0_tabbranch">TabBranch, bits \[19:16\]</span>  
Indicates the implemented Table Branch instructions in the T32 instruction set.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **TabBranch** | **Meaning**                            |
|---------------|----------------------------------------|
| `'0000'`      | None implemented.                      |
| `'0001'`      | Adds the `TBB` and `TBH` instructions. |

All other values are reserved.

In Armv8, the only permitted value is `'0001'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar3_fieldset_0_synchprim">SynchPrim, bits \[15:12\]</span>  
Used in conjunction with ID_ISAR4.SynchPrim_frac to indicate the implemented Synchronization Primitive instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

<table>
<thead>
<tr class="header">
<th><strong>SynchPrim</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0000'</code></p></td>
<td><p>If SynchPrim_frac == <code>'0000'</code>, no Synchronization Primitives implemented.</p></td>
</tr>
<tr class="even">
<td><p><code>'0001'</code></p></td>
<td><p>If SynchPrim_frac == <code>'0000'</code>, adds the <code>LDREX</code> and <code>STREX</code> instructions.</p>
<p>If SynchPrim_frac == <code>'0011'</code>, also adds the <code>CLREX</code>, <code>LDREXB</code>, <code>LDREXH</code>, <code>STREXB</code>, and <code>STREXH</code> instructions.</p></td>
</tr>
<tr class="odd">
<td><p><code>'0010'</code></p></td>
<td><p>If SynchPrim_frac == <code>'0000'</code>, as for [<code>'0001'</code>, <code>'0011'</code>] and also adds the <code>LDREXD</code> and <code>STREXD</code> instructions.</p></td>
</tr>
</tbody>
</table>

All other combinations of SynchPrim and SynchPrim_frac are reserved.

In Armv8, the only permitted value is `'0010'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar3_fieldset_0_svc">SVC, bits \[11:8\]</span>  
Indicates the implemented `SVC` instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SVC**  | **Meaning**                 |
|----------|-----------------------------|
| `'0000'` | Not implemented.            |
| `'0001'` | Adds the `SVC` instruction. |

All other values are reserved.

In Armv8, the only permitted value is `'0001'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar3_fieldset_0_simd">SIMD, bits \[7:4\]</span>  
Indicates the implemented SIMD instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SIMD** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'` | None implemented.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| `'0001'` | Adds the `SSAT` and `USAT` instructions, and the Q bit in the PSRs.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `'0011'` | As for `'0001'`, and adds the `PKHBT`, `PKHTB`, `QADD16`, `QADD8`, `QASX`, `QSUB16`, `QSUB8`, `QSAX`, `SADD16`, `SADD8`, `SASX`, `SEL`, `SHADD16`, `SHADD8`, `SHASX`, `SHSUB16`, `SHSUB8`, `SHSAX`, `SSAT16`, `SSUB16`, `SSUB8`, `SSAX`, `SXTAB16`, `SXTB16`, `UADD16`, `UADD8`, `UASX`, `UHADD16`, `UHADD8`, `UHASX`, `UHSUB16`, `UHSUB8`, `UHSAX`, `UQADD16`, `UQADD8`, `UQASX`, `UQSUB16`, `UQSUB8`, `UQSAX`, `USAD8`, `USADA8`, `USAT16`, `USUB16`, `USUB8`, `USAX`, `UXTAB16`, and `UXTB16` instructions. Also adds support for the GE\[3:0\] bits in the PSRs. |

All other values are reserved.

In Armv8, the only permitted value is `'0011'`.

The SIMD field relates only to implemented instructions that perform SIMD operations on the general-purpose registers. In an implementation that supports Advanced SIMD and floating-point instructions, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-116-MVFR0--Media-and-VFP-Feature-Register-0?lang=en#reg_aarch32_mvfr0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-116-MVFR0--Media-and-VFP-Feature-Register-0?lang=en#reg_aarch32_mvfr0">MVFR0</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-117-MVFR1--Media-and-VFP-Feature-Register-1?lang=en#reg_aarch32_mvfr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-117-MVFR1--Media-and-VFP-Feature-Register-1?lang=en#reg_aarch32_mvfr1">MVFR1</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-118-MVFR2--Media-and-VFP-Feature-Register-2?lang=en#reg_aarch32_mvfr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-118-MVFR2--Media-and-VFP-Feature-Register-2?lang=en#reg_aarch32_mvfr2">MVFR2</a> give information about the implemented Advanced SIMD instructions.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar3_fieldset_0_saturate">Saturate, bits \[3:0\]</span>  
Indicates support for Saturate instructions `QADD`, `QDADD`, `QDSUB`, and `QSUB` instructions, and the Q bit in the PSRs.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **Saturate** | **Meaning**                                                                              |
|--------------|------------------------------------------------------------------------------------------|
| `'0000'`     | None implemented. This means no non-Advanced SIMD saturate instructions are implemented. |
| `'0001'`     | The specified instructions are implemented.                                              |

All other values are reserved.

In Armv8, the only permitted value is `'0001'`.

Access to this field is RO.

###### Accessing ID_ISAR3

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0000'` | `'0010'` | `'011'`  |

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
            R(t) = DirectReadID_ISAR3();
        end;
    elsif PSTATE.EL == EL2 then
        R(t) = DirectReadID_ISAR3();
    elsif PSTATE.EL == EL3 then
        R(t) = DirectReadID_ISAR3();
    end;
