##### ​D24.2.56
GPTBR_EL3, Granule Protection Table Base Register

##### D24.2.56 GPTBR_EL3, Granule Protection Table Base Register

The GPTBR_EL3 characteristics are:

Purpose  
The control register for Granule Protection Table base address.

<!-- -->

Configuration  
This register is present only when FEAT_RME is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to GPTBR_EL3 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
GPTBR_EL3 is a 64-bit register.

###### Field descriptions

<div id="aarch64_gptbr_el3_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a59c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a59c" />

</div>

<span id="field_aarch64_gptbr_el3_fieldset_0_reserved">Bits \[63:44\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_gptbr_el3_fieldset_0_baddr43_40">BADDR\[43:40\], bits \[43:40\]</span>  
<span id="field_aarch64_gptbr_el3_fieldset_0_baddr43_40_baddr43_40">When FEAT_RME_GPC3 is implemented:</span>  
Extension to BADDR\[39:0\]. This field represents bit \[55:52\] of the level 0 GPT base address.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_gptbr_el3_fieldset_0_baddr43_40_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_gptbr_el3_fieldset_0_baddr">BADDR, bits \[39:0\]</span>  
Base address for the level 0 GPT.

This field represents bits \[51:12\] of the level 0 GPT base address.

The level 0 GPT is aligned in memory to the greater of:

- The size of the level 0 GPT in bytes.
- 4KB.

Bits \[x:0\] of the base address are treated as zero, where:

- x = Max(pps - l0gptsz + 2, 11)
- pps is derived from <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>.PPS as follows:

| GPCCR_EL3.PPS | pps |
|---------------|-----|
| `'000'`       | 32  |
| `'001'`       | 36  |
| `'010'`       | 40  |
| `'011'`       | 42  |
| `'100'`       | 44  |
| `'101'`       | 48  |
| `'110'`       | 52  |

- l0gptsz is derived from <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>.L0GPTSZ as follows:

| GPCCR_EL3.L0GPTSZ | l0gptsz |
|-------------------|---------|
| `'0000'`          | 30      |
| `'0100'`          | 34      |
| `'0110'`          | 36      |
| `'1001'`          | 39      |

If x is greater than 11, then BADDR\[x - 12:0\] are <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing GPTBR_EL3

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, GPTBR_EL3`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'0010'` | `'0001'` | `'100'` |

    if !(IsFeatureImplemented(FEAT_RME) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadGPTBR_EL3();
    end;

###### `MSR GPTBR_EL3, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'0010'` | `'0001'` | `'100'` |

    if !(IsFeatureImplemented(FEAT_RME) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        if IsFeatureImplemented(FEAT_FGWTE3) && FGWTE3_EL3().GPTBR_EL3 == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        else
            DirectWriteGPTBR_EL3(X{64}(t));
        end;
    end;
