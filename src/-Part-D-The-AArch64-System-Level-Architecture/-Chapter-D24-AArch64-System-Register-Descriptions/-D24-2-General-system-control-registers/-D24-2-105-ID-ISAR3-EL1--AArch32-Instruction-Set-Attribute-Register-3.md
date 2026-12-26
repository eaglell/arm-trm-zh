##### ​D24.2.105
ID_ISAR3_EL1, AArch32 Instruction Set Attribute Register
3

##### D24.2.105 ID_ISAR3_EL1, AArch32 Instruction Set Attribute Register 3

The ID_ISAR3_EL1 characteristics are:

Purpose  
Provides information about the instruction sets implemented by the PE in AArch32 state.

Must be interpreted with <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-102-ID-ISAR0-EL1--AArch32-Instruction-Set-Attribute-Register-0?lang=en#reg_aarch64_id_isar0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-102-ID-ISAR0-EL1--AArch32-Instruction-Set-Attribute-Register-0?lang=en#reg_aarch64_id_isar0_el1">ID_ISAR0_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-103-ID-ISAR1-EL1--AArch32-Instruction-Set-Attribute-Register-1?lang=en#reg_aarch64_id_isar1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-103-ID-ISAR1-EL1--AArch32-Instruction-Set-Attribute-Register-1?lang=en#reg_aarch64_id_isar1_el1">ID_ISAR1_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-104-ID-ISAR2-EL1--AArch32-Instruction-Set-Attribute-Register-2?lang=en#reg_aarch64_id_isar2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-104-ID-ISAR2-EL1--AArch32-Instruction-Set-Attribute-Register-2?lang=en#reg_aarch64_id_isar2_el1">ID_ISAR2_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-106-ID-ISAR4-EL1--AArch32-Instruction-Set-Attribute-Register-4?lang=en#reg_aarch64_id_isar4_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-106-ID-ISAR4-EL1--AArch32-Instruction-Set-Attribute-Register-4?lang=en#reg_aarch64_id_isar4_el1">ID_ISAR4_EL1</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-107-ID-ISAR5-EL1--AArch32-Instruction-Set-Attribute-Register-5?lang=en#reg_aarch64_id_isar5_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-107-ID-ISAR5-EL1--AArch32-Instruction-Set-Attribute-Register-5?lang=en#reg_aarch64_id_isar5_el1">ID_ISAR5_EL1</a>.

For general information about the interpretation of the ID registers see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi">‘Principles of the ID scheme for fields in ID registers’</a>.

<!-- -->

Configuration  
AArch64 System register ID_ISAR3_EL1 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-89-ID-ISAR3--Instruction-Set-Attribute-Register-3?lang=en#reg_aarch32_id_isar3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-89-ID-ISAR3--Instruction-Set-Attribute-Register-3?lang=en#reg_aarch32_id_isar3">ID_ISAR3[31:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ID_ISAR3_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
ID_ISAR3_EL1 is a 64-bit register.

###### Field descriptions

<span id="fieldset_aarch64_id_isar3_el1_fieldset_0">When FEAT_AA32 is implemented:</span>  
<div id="aarch64_id_isar3_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a38a?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a38a" />

</div>

<span id="field_aarch64_id_isar3_el1_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_id_isar3_el1_fieldset_0_t32ee">T32EE, bits \[31:28\]</span>  
Indicates the implemented T32EE instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **T32EE** | **Meaning**                                                                                           |
|-----------|-------------------------------------------------------------------------------------------------------|
| `'0000'`  | None implemented.                                                                                     |
| `'0001'`  | Adds the `ENTERX` and `LEAVEX` instructions, and modifies the load behavior to include null checking. |

All other values are reserved.

In Armv8-A, the only permitted value is `'0000'`.

Access to this field is RO.

<span id="field_aarch64_id_isar3_el1_fieldset_0_truenop">TrueNOP, bits \[27:24\]</span>  
Indicates the implemented true NOP instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **TrueNOP** | **Meaning**                                                                                                                 |
|-------------|-----------------------------------------------------------------------------------------------------------------------------|
| `'0000'`    | None implemented. This means there are no `NOP` instructions that do not have any register dependencies.                    |
| `'0001'`    | Adds true `NOP` instructions in both the T32 and A32 instruction sets. This also permits additional `NOP`-compatible hints. |

All other values are reserved.

In Armv8-A, the only permitted value is `'0001'`.

Access to this field is RO.

<span id="field_aarch64_id_isar3_el1_fieldset_0_t32copy">T32Copy, bits \[23:20\]</span>  
Indicates the support for T32 non flag-setting MOV instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **T32Copy** | **Meaning**                                                                                                                                                               |
|-------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`    | Not supported. This means that in the T32 instruction set, encoding T1 of the `MOV` (register) instruction does not support a copy from a low register to a low register. |
| `'0001'`    | Adds support for T32 instruction set encoding T1 of the `MOV` (register) instruction, copying from a low register to a low register.                                      |

All other values are reserved.

In Armv8-A, the only permitted value is `'0001'`.

Access to this field is RO.

<span id="field_aarch64_id_isar3_el1_fieldset_0_tabbranch">TabBranch, bits \[19:16\]</span>  
Indicates the implemented Table Branch instructions in the T32 instruction set.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **TabBranch** | **Meaning**                            |
|---------------|----------------------------------------|
| `'0000'`      | None implemented.                      |
| `'0001'`      | Adds the `TBB` and `TBH` instructions. |

All other values are reserved.

In Armv8-A, the only permitted value is `'0001'`.

Access to this field is RO.

<span id="field_aarch64_id_isar3_el1_fieldset_0_synchprim">SynchPrim, bits \[15:12\]</span>  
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

In Armv8-A, the only permitted value is `'0010'`.

Access to this field is RO.

<span id="field_aarch64_id_isar3_el1_fieldset_0_svc">SVC, bits \[11:8\]</span>  
Indicates the implemented SVC instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SVC**  | **Meaning**                 |
|----------|-----------------------------|
| `'0000'` | Not implemented.            |
| `'0001'` | Adds the `SVC` instruction. |

All other values are reserved.

In Armv8-A, the only permitted value is `'0001'`.

Access to this field is RO.

<span id="field_aarch64_id_isar3_el1_fieldset_0_simd">SIMD, bits \[7:4\]</span>  
Indicates the implemented SIMD instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SIMD** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'` | None implemented.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| `'0001'` | Adds the `SSAT` and `USAT` instructions, and the Q bit in the PSRs.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `'0011'` | As for `'0001'`, and adds the `PKHBT`, `PKHTB`, `QADD16`, `QADD8`, `QASX`, `QSUB16`, `QSUB8`, `QSAX`, `SADD16`, `SADD8`, `SASX`, `SEL`, `SHADD16`, `SHADD8`, `SHASX`, `SHSUB16`, `SHSUB8`, `SHSAX`, `SSAT16`, `SSUB16`, `SSUB8`, `SSAX`, `SXTAB16`, `SXTB16`, `UADD16`, `UADD8`, `UASX`, `UHADD16`, `UHADD8`, `UHASX`, `UHSUB16`, `UHSUB8`, `UHSAX`, `UQADD16`, `UQADD8`, `UQASX`, `UQSUB16`, `UQSUB8`, `UQSAX`, `USAD8`, `USADA8`, `USAT16`, `USUB16`, `USUB8`, `USAX`, `UXTAB16`, and `UXTB16` instructions. Also adds support for the GE\[3:0\] bits in the PSRs. |

All other values are reserved.

In Armv8-A, the only permitted value is `'0011'`.

The SIMD field relates only to implemented instructions that perform SIMD operations on the general-purpose registers. In an implementation that supports Advanced SIMD and floating-point instructions, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-116-MVFR0--Media-and-VFP-Feature-Register-0?lang=en#reg_aarch32_mvfr0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-116-MVFR0--Media-and-VFP-Feature-Register-0?lang=en#reg_aarch32_mvfr0">MVFR0</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-117-MVFR1--Media-and-VFP-Feature-Register-1?lang=en#reg_aarch32_mvfr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-117-MVFR1--Media-and-VFP-Feature-Register-1?lang=en#reg_aarch32_mvfr1">MVFR1</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-118-MVFR2--Media-and-VFP-Feature-Register-2?lang=en#reg_aarch32_mvfr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-118-MVFR2--Media-and-VFP-Feature-Register-2?lang=en#reg_aarch32_mvfr2">MVFR2</a> give information about the implemented Advanced SIMD instructions.

Access to this field is RO.

<span id="field_aarch64_id_isar3_el1_fieldset_0_saturate">Saturate, bits \[3:0\]</span>  
Indicates the implemented Saturate instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **Saturate** | **Meaning**                                                                              |
|--------------|------------------------------------------------------------------------------------------|
| `'0000'`     | None implemented. This means no non-Advanced SIMD saturate instructions are implemented. |
| `'0001'`     | Adds the `QADD`, `QDADD`, `QDSUB`, and `QSUB` instructions, and the Q bit in the PSRs.   |

All other values are reserved.

In Armv8-A, the only permitted value is `'0001'`.

Access to this field is RO.

<!-- -->

<span id="fieldset_aarch64_id_isar3_el1_fieldset_1">Otherwise:</span>  
<div id="aarch64_id_isar3_el1_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a586?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a586" />

</div>

<span id="field_aarch64_id_isar3_el1_fieldset_1_reserved">Bits \[63:0\]</span>  
Reserved, <span class="small">UNKNOWN</span>.

###### Accessing ID_ISAR3_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, ID_ISAR3_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0000'` | `'0010'` | `'011'` |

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
            X{64}(t) = DirectReadID_ISAR3_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadID_ISAR3_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadID_ISAR3_EL1();
    end;
