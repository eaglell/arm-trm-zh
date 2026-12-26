##### ​D24.2.217
TTBR0_EL3, Translation Table Base Register 0 (EL3)

##### D24.2.217 TTBR0_EL3, Translation Table Base Register 0 (EL3)

The TTBR0_EL3 characteristics are:

Purpose  
Holds the base address of the translation table for the initial lookup for stage 1 of an address translation in the EL3 translation regime, and other information for this translation regime.

<!-- -->

Configuration  
This register is present only when EL3 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to TTBR0_EL3 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
TTBR0_EL3 is a 64-bit register.

###### Field descriptions

<span id="fieldset_aarch64_ttbr0_el3_fieldset_0">When FEAT_D128 is implemented and TCR_EL3.D128 == `'1'`:</span>  
<div id="aarch64_ttbr0_el3_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a56b?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a56b" />

</div>

<span id="field_aarch64_ttbr0_el3_fieldset_0_reserved">Bits \[63:56\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_ttbr0_el3_fieldset_0_baddr">BADDR, bits \[55:5\]</span>  
- Bits A\[55:x\] of the stage 1 translation table base address bits are in register bits\[55:x\].
- Bits A\[(x-1):0\] of the stage 1 translation table base address are zero.

Address bit x is the minimum address bit required to align the translation table to the size of the table. x is calculated based on LOG2(StartTableSize), as described in VMSAv9-128. The smallest permitted value of x is 5.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch64_TTBR0_EL3_fieldset_0_Reserved">Bits \[4:3\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_ttbr0_el3_fieldset_0_skl">SKL, bits \[2:1\]</span>  
Skip Level associated with translation table walks using TTBR0_EL3.

This determines the number of levels to be skipped from the regular start level of the stage 1 EL3 translation table walks using <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-217-TTBR0-EL3--Translation-Table-Base-Register-0--EL3-?lang=en#reg_aarch64_ttbr0_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-217-TTBR0-EL3--Translation-Table-Base-Register-0--EL3-?lang=en#reg_aarch64_ttbr0_el3">TTBR0_EL3</a>.

| **SKL** | **Meaning**                                 |
|---------|---------------------------------------------|
| `'00'`  | Skip 0 level from the regular start level.  |
| `'01'`  | Skip 1 level from the regular start level.  |
| `'10'`  | Skip 2 levels from the regular start level. |
| `'11'`  | Skip 3 levels from the regular start level. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_ttbr0_el3_fieldset_0_cnp">CnP, bit \[0\]</span>  
Common not Private. This bit indicates whether each entry that is pointed to by TTBR0_EL3 is a member of a common set that can be used by every PE in the Inner Shareable domain for which the value of TTBR0_EL3.CnP is 1.

| **CnP** | **Meaning**                                                                                                                                                                                                                                                                     |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | The translation table entries pointed to by TTBR0_EL3, for the current translation regime, are permitted to differ from corresponding entries for TTBR0_EL3 for other PEs in the Inner Shareable domain. This is not affected by the value of TTBR0_EL3.CnP on those other PEs. |
| `'1'`   | The translation table entries pointed to by TTBR0_EL3 are the same as the translation table entries for every other PE in the Inner Shareable domain for which the value of TTBR0_EL3.CnP is 1 and the translation table entries are pointed to by TTBR0_EL3.                   |

This bit is permitted to be cached in a TLB.

> #### Note
>
> If the value of the TTBR0_EL3.CnP bit is 1 on multiple PEs in the same Inner Shareable domain and those TTBR0_EL3s do not point to the same translation table entries the results of translations using TTBR0_EL3 are <span class="small">CONSTRAINED UNPREDICTABLE</span>, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-3-CONSTRAINED-UNPREDICTABLE-behaviors-due-to-caching-of-control-or-data-values?lang=en#ceghbjbh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-3-CONSTRAINED-UNPREDICTABLE-behaviors-due-to-caching-of-control-or-data-values?lang=en#ceghbjbh">‘<span class="small">CONSTRAINED UNPREDICTABLE</span> behaviors due to caching of control or data values’</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="fieldset_aarch64_ttbr0_el3_fieldset_1">When FEAT_D128 is not implemented or TCR_EL3.D128 == `'0'`:</span>  
<div id="aarch64_ttbr0_el3_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89c81?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89c81" />

</div>

<span id="field_aarch64_ttbr0_el3_fieldset_1_reserved">Bits \[63:48\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_ttbr0_el3_fieldset_1_baddr">BADDR, bits \[47:1\]</span>  
- Bits A\[47:x\] of the stage 1 translation table base address bits are in register bits\[47:x\].
- Bits A\[(x-1):0\] of the stage 1 translation table base address are zero.

Address bit x is the minimum address bit required to align the translation table to the size of the table. The AArch64 Virtual Memory System Architecture chapter describes how x is calculated based on the value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-203-TCR-EL3--Translation-Control-Register--EL3-?lang=en#reg_aarch64_tcr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-203-TCR-EL3--Translation-Control-Register--EL3-?lang=en#reg_aarch64_tcr_el3">TCR_EL3</a>.T0SZ, the translation stage, and the translation granule size.

The BADDR field represents a 52-bit address if any of the following apply:

- The value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-203-TCR-EL3--Translation-Control-Register--EL3-?lang=en#reg_aarch64_tcr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-203-TCR-EL3--Translation-Control-Register--EL3-?lang=en#reg_aarch64_tcr_el3">TCR_EL3</a>.PS represents an OA size of 52 bits.
- The Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-203-TCR-EL3--Translation-Control-Register--EL3-?lang=en#reg_aarch64_tcr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-203-TCR-EL3--Translation-Control-Register--EL3-?lang=en#reg_aarch64_tcr_el3">TCR_EL3</a>.DS is 1.

When TTBR0_EL3.BADDR represents a 52-bit addresses, all of the following apply:

- Bits A\[51:48\] of the stage 1 translation table base address bits are in register bits\[5:2\].
- Register bit\[1\] is <span class="small">RES0</span>.
- The smallest permitted value of x is 6.
- When x\>6, register bits\[(x-1):6\] are <span class="small">RES0</span>.

Otherwise, all of the following apply:

- Register bits\[(x-1):1\] are <span class="small">RES0</span>.
- If 52-bit PA is supported, then bits A\[51:48\] of the stage 1 translation table base address are treated as `'0000'`.

> #### Note
>
> If BADDR represents a 52-bit address, and the translation table has fewer than eight entries, the table must be aligned to 64 bytes. Otherwise the translation table must be aligned to the size of the table.
>
> For the 64KB granule, if 52-bit PA is not supported, and the value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-203-TCR-EL3--Translation-Control-Register--EL3-?lang=en#reg_aarch64_tcr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-203-TCR-EL3--Translation-Control-Register--EL3-?lang=en#reg_aarch64_tcr_el3">TCR_EL3</a>.PS is `'110'` or `'111'`, one of the following <span class="small">IMPLEMENTATION DEFINED</span> behaviors occur:
>
> - BADDR uses the extended format to represent a 52-bit base address.
> - BADDR does not use the extended format.
>
> When the value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1">ID_AA64MMFR0_EL1</a>.PARange indicates that the implementation supports a 56 bit PA size, bits A\[55:52\] of the stage 1 translation table base address are zero.

If any register bit\[47:1\] that is defined as <span class="small">RES0</span> has the value 1 when a translation table walk is done using TTBR0_EL3, then the translation table base address might be misaligned, with effects that are <span class="small">CONSTRAINED UNPREDICTABLE</span>, and must be one of the following:

- Bits A\[(x-1):0\] of the stage 1 translation table base address are treated as if all the bits are zero. The value read back from the corresponding register bits is either the value written to the register or zero.
- The result of the calculation of an address for a translation table walk using this register can be corrupted in those bits that are nonzero.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="fieldset_aarch64_ttbr0_el3_fieldset_1_cnp">CnP, bit \[0\]</span>  
<span id="field_aarch64_ttbr0_el3_fieldset_1_cnp_cnp">When FEAT_TTCNP is implemented:</span>  
Common not Private. This bit indicates whether each entry that is pointed to by TTBR0_EL3 is a member of a common set that can be used by every PE in the Inner Shareable domain for which the value of TTBR0_EL3.CnP is 1.

| **CnP** | **Meaning**                                                                                                                                                                                                                                                                     |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | The translation table entries pointed to by TTBR0_EL3, for the current translation regime, are permitted to differ from corresponding entries for TTBR0_EL3 for other PEs in the Inner Shareable domain. This is not affected by the value of TTBR0_EL3.CnP on those other PEs. |
| `'1'`   | The translation table entries pointed to by TTBR0_EL3 are the same as the translation table entries for every other PE in the Inner Shareable domain for which the value of TTBR0_EL3.CnP is 1 and the translation table entries are pointed to by TTBR0_EL3.                   |

This bit is permitted to be cached in a TLB.

> #### Note
>
> If the value of the TTBR0_EL3.CnP bit is 1 on multiple PEs in the same Inner Shareable domain and those TTBR0_EL3s do not point to the same translation table entries the results of translations using TTBR0_EL3 are <span class="small">CONSTRAINED UNPREDICTABLE</span>, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-3-CONSTRAINED-UNPREDICTABLE-behaviors-due-to-caching-of-control-or-data-values?lang=en#ceghbjbh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-3-CONSTRAINED-UNPREDICTABLE-behaviors-due-to-caching-of-control-or-data-values?lang=en#ceghbjbh">‘<span class="small">CONSTRAINED UNPREDICTABLE</span> behaviors due to caching of control or data values’</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_ttbr0_el3_fieldset_1_cnp_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing TTBR0_EL3

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, TTBR0_EL3`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'0010'` | `'0000'` | `'000'` |

    if !(HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadTTBR0_EL3();
    end;

###### `MSR TTBR0_EL3, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'0010'` | `'0000'` | `'000'` |

    if !(HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        if IsFeatureImplemented(FEAT_FGWTE3) && FGWTE3_EL3().TTBR0_EL3 == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        else
            DirectWriteTTBR0_EL3(X{64}(t));
        end;
    end;
