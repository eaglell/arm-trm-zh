##### ​D24.2.191
SMCR_EL3, SME Control Register (EL3)

##### D24.2.191 SMCR_EL3, SME Control Register (EL3)

The SMCR_EL3 characteristics are:

Purpose  
This register controls aspects of Streaming SVE that are visible at all Exception levels.

<!-- -->

Configuration  
This register is present only when FEAT_SME is implemented and EL3 is implemented. Otherwise, direct accesses to SMCR_EL3 are <span class="small">UNDEFINED</span>.

This register has no effect if the PE is not in Streaming SVE mode.

<!-- -->

Attributes  
SMCR_EL3 is a 64-bit register.

###### Field descriptions

<div id="aarch64_smcr_el3_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b1e6?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b1e6" />

</div>

<span id="field_aarch64_smcr_el3_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_smcr_el3_fieldset_0_fa64">FA64, bit \[31\]</span>  
<span id="field_aarch64_smcr_el3_fieldset_0_fa64_fa64">When FEAT_SME_FA64 is implemented:</span>  
Controls whether execution of an A64 instruction is considered legal when executed in Streaming SVE mode.

| **FA64** | **Meaning**                                                                                                       |
|----------|-------------------------------------------------------------------------------------------------------------------|
| `'0'`    | This control does not cause any instruction to be treated as legal when executed in Streaming SVE mode.           |
| `'1'`    | This control causes all implemented A64 instructions to be treated as legal when executed in Streaming SVE mode . |

Arm recommends that portable SME software should not rely on this optional feature, and that operating systems should provide a means to test for compliance with this recommendation.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_smcr_el3_fieldset_0_fa64_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_smcr_el3_fieldset_0_ezt0">EZT0, bit \[30\]</span>  
<span id="field_aarch64_smcr_el3_fieldset_0_ezt0_ezt0">When FEAT_SME2 is implemented:</span>  
Traps execution at all Exception levels of the LDR, LUTI2, LUTI4, MOVT, STR, and ZERO instructions that access the ZT0 register to EL3.

The exception is reported using <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-46-ESR-EL3--Exception-Syndrome-Register--EL3-?lang=en#reg_aarch64_esr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-46-ESR-EL3--Exception-Syndrome-Register--EL3-?lang=en#reg_aarch64_esr_el3">ESR_EL3</a>.EC value `0x1D`, with an ISS code of `0x0000004`, at a lower priority than a trap due to PSTATE.SM or PSTATE.ZA.

| **EZT0** | **Meaning**                                                                                |
|----------|--------------------------------------------------------------------------------------------|
| `'0'`    | This control causes execution of these instructions at all Exception levels to be trapped. |
| `'1'`    | This control does not cause execution of any instruction to be trapped.                    |

Changes to this field only affect whether instructions that access ZT0 are trapped. They do not affect the contents of ZT0, which remain valid so long as PSTATE.ZA is 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_smcr_el3_fieldset_0_ezt0_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_AArch64_SMCR_EL3_fieldset_0_Reserved">Bits \[29:4\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_smcr_el3_fieldset_0_len">LEN, bits \[3:0\]</span>  
Requests an Effective Streaming SVE vector length (SVL) at EL3 of (LEN+1)\*128 bits.

The Streaming SVE vector length can be any power of two from 128 bits to 2048 bits inclusive. An implementation can support any subset of the architecturally permitted lengths.

When the PE is in Streaming SVE mode, the Effective SVE vector length (VL) is equal to SVL.

When FEAT_SVE is implemented, and the PE is not in Streaming SVE mode, VL is equal to the Effective Non-streaming SVE vector length. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-236-ZCR-EL3--SVE-Control-Register--EL3-?lang=en#reg_aarch64_zcr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-236-ZCR-EL3--SVE-Control-Register--EL3-?lang=en#reg_aarch64_zcr_el3">ZCR_EL3</a>.

All values of this field are allocated request encodings. A value that does not correspond to an implemented length is not reserved.

For all purposes other than returning the result of a direct read of SMCR_EL3, the PE selects the Effective Streaming SVE vector length by performing checks in the following order:

1.  If the requested length is less than the minimum implemented Streaming SVE vector length, then the Effective length is the minimum implemented Streaming SVE vector length.

2.  Otherwise, the Effective length is the highest supported Streaming SVE vector length that is less than or equal to the requested length.

An indirect read of SMCR_EL3.LEN appears to occur in program order relative to a direct write of the same register, without the need for explicit synchronization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing SMCR_EL3

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, SMCR_EL3`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'0001'` | `'0010'` | `'110'` |

    if !(IsFeatureImplemented(FEAT_SME) && HaveEL(EL3)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().ESM == '0' then
            AArch64_SystemAccessTrap(EL3, 0x1D);
        else
            X{64}(t) = DirectReadSMCR_EL3();
        end;
    end;

###### `MSR SMCR_EL3, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'0001'` | `'0010'` | `'110'` |

    if !(IsFeatureImplemented(FEAT_SME) && HaveEL(EL3)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().ESM == '0' then
            AArch64_SystemAccessTrap(EL3, 0x1D);
        else
            DirectWriteSMCR_EL3(X{64}(t));
        end;
    end;
