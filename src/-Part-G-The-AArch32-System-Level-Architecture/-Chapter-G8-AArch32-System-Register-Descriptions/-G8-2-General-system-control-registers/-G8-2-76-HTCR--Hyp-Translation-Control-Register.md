##### ​G8.2.76
HTCR, Hyp Translation Control Register

##### G8.2.76 HTCR, Hyp Translation Control Register

The HTCR characteristics are:

Purpose  
The control register for stage 1 of the EL2 translation regime.

> #### Note
>
> This stage of translation always uses the Long-descriptor translation table format.

<!-- -->

Configuration  
AArch32 System register HTCR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-202-TCR-EL2--Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-202-TCR-EL2--Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr_el2">TCR_EL2[31:0]</a>.

This register is present only when FEAT_AA32EL2 is implemented. Otherwise, direct accesses to HTCR are <span class="small">UNDEFINED</span>.

If EL2 is not implemented and accesses to this register are not <span class="small">UNDEFINED</span>, this register is <span class="small">RES0</span> from EL3.

<!-- -->

Attributes  
HTCR is a 32-bit register.

###### Field descriptions

<div id="aarch32_htcr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed8986d?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed8986d" />

</div>

<span id="field_aarch32_htcr_fieldset_0_reserved">Bit \[31\]</span>  
Reserved, <span class="small">RES1</span>.

<!-- -->

<span id="field_aarch32_htcr_fieldset_0_implementation_defined"><span class="small">IMPLEMENTATION DEFINED</span>, bit \[30\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_AArch32_HTCR_fieldset_0_Reserved">Bit \[29\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch32_htcr_fieldset_0_hwu62">HWU62, bit \[28\]</span>  
<span id="field_aarch32_htcr_fieldset_0_hwu62_hwu62">When FEAT_HPDS2 is implemented:</span>  
Hardware Use. Indicates <span class="small">IMPLEMENTATION DEFINED</span> hardware use of bit\[62\] of the stage 1 translation table Block or Page entry.

| **HWU62** | **Meaning**                                                                                                                                                                             |
|-----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`     | Bit\[62\] of each stage 1 translation table Block or Page entry cannot be used by hardware for an <span class="small">IMPLEMENTATION DEFINED</span> purpose.                            |
| `'1'`     | Bit\[62\] of each stage 1 translation table Block or Page entry can be used by hardware for an <span class="small">IMPLEMENTATION DEFINED</span> purpose if the value of HTCR.HPD is 1. |

The Effective value of this field is 0 if the value of HTCR.HPD is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_htcr_fieldset_0_hwu62_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch32_htcr_fieldset_0_hwu61">HWU61, bit \[27\]</span>  
<span id="field_aarch32_htcr_fieldset_0_hwu61_hwu61">When FEAT_HPDS2 is implemented:</span>  
Hardware Use. Indicates <span class="small">IMPLEMENTATION DEFINED</span> hardware use of bit\[61\] of the stage 1 translation table Block or Page entry.

| **HWU61** | **Meaning**                                                                                                                                                                             |
|-----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`     | Bit\[61\] of each stage 1 translation table Block or Page entry cannot be used by hardware for an <span class="small">IMPLEMENTATION DEFINED</span> purpose.                            |
| `'1'`     | Bit\[61\] of each stage 1 translation table Block or Page entry can be used by hardware for an <span class="small">IMPLEMENTATION DEFINED</span> purpose if the value of HTCR.HPD is 1. |

The Effective value of this field is 0 if the value of HTCR.HPD is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_htcr_fieldset_0_hwu61_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch32_htcr_fieldset_0_hwu60">HWU60, bit \[26\]</span>  
<span id="field_aarch32_htcr_fieldset_0_hwu60_hwu60">When FEAT_HPDS2 is implemented:</span>  
Hardware Use. Indicates <span class="small">IMPLEMENTATION DEFINED</span> hardware use of bit\[60\] of the stage 1 translation table Block or Page entry.

| **HWU60** | **Meaning**                                                                                                                                                                             |
|-----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`     | Bit\[60\] of each stage 1 translation table Block or Page entry cannot be used by hardware for an <span class="small">IMPLEMENTATION DEFINED</span> purpose.                            |
| `'1'`     | Bit\[60\] of each stage 1 translation table Block or Page entry can be used by hardware for an <span class="small">IMPLEMENTATION DEFINED</span> purpose if the value of HTCR.HPD is 1. |

The Effective value of this field is 0 if the value of HTCR.HPD is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_htcr_fieldset_0_hwu60_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch32_htcr_fieldset_0_hwu59">HWU59, bit \[25\]</span>  
<span id="field_aarch32_htcr_fieldset_0_hwu59_hwu59">When FEAT_HPDS2 is implemented:</span>  
Hardware Use. Indicates <span class="small">IMPLEMENTATION DEFINED</span> hardware use of bit\[59\] of the stage 1 translation table Block or Page entry.

| **HWU59** | **Meaning**                                                                                                                                                                             |
|-----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`     | Bit\[59\] of each stage 1 translation table Block or Page entry cannot be used by hardware for an <span class="small">IMPLEMENTATION DEFINED</span> purpose.                            |
| `'1'`     | Bit\[59\] of each stage 1 translation table Block or Page entry can be used by hardware for an <span class="small">IMPLEMENTATION DEFINED</span> purpose if the value of HTCR.HPD is 1. |

The Effective value of this field is 0 if the value of HTCR.HPD is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_htcr_fieldset_0_hwu59_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch32_htcr_fieldset_0_hpd">HPD, bit \[24\]</span>  
<span id="field_aarch32_htcr_fieldset_0_hpd_hpd">When FEAT_AA32HPD is implemented:</span>  
Hierarchical Permission Disables. This affects the hierarchical control bits, APTable, XNTable, and PXNTable, in the PL2 translation regime.

| **HPD** | **Meaning**                            |
|---------|----------------------------------------|
| `'0'`   | Hierarchical permissions are enabled.  |
| `'1'`   | Hierarchical permissions are disabled. |

When disabled, the permissions are treated as if the bits are zero.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_htcr_fieldset_0_hpd_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bit \[23\]  
Reserved, <span class="small">RES1</span>.

<!-- -->

Bits \[22:14\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_htcr_fieldset_0_sh0">SH0, bits \[13:12\]</span>  
Shareability attribute for memory associated with translation table walks using <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-78-HTTBR--Hyp-Translation-Table-Base-Register?lang=en#reg_aarch32_httbr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-78-HTTBR--Hyp-Translation-Table-Base-Register?lang=en#reg_aarch32_httbr">HTTBR</a>.

| **SH0** | **Meaning**      |
|---------|------------------|
| `'00'`  | Non-shareable.   |
| `'10'`  | Outer Shareable. |
| `'11'`  | Inner Shareable. |

Other values are reserved. The effect of programming this field to a Reserved value is that behavior is <span class="small">CONSTRAINED UNPREDICTABLE</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_htcr_fieldset_0_orgn0">ORGN0, bits \[11:10\]</span>  
Outer Cacheability attribute for memory associated with translation table walks using <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-78-HTTBR--Hyp-Translation-Table-Base-Register?lang=en#reg_aarch32_httbr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-78-HTTBR--Hyp-Translation-Table-Base-Register?lang=en#reg_aarch32_httbr">HTTBR</a>.

| **ORGN0** | **Meaning**                                                                   |
|-----------|-------------------------------------------------------------------------------|
| `'00'`    | Normal memory, Outer Non-cacheable.                                           |
| `'01'`    | Normal memory, Outer Write-Back Read-Allocate Write-Allocate Cacheable.       |
| `'10'`    | Normal memory, Outer Write-Through Read-Allocate No Write-Allocate Cacheable. |
| `'11'`    | Normal memory, Outer Write-Back Read-Allocate No Write-Allocate Cacheable.    |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_htcr_fieldset_0_irgn0">IRGN0, bits \[9:8\]</span>  
Inner Cacheability attribute for memory associated with translation table walks using <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-78-HTTBR--Hyp-Translation-Table-Base-Register?lang=en#reg_aarch32_httbr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-78-HTTBR--Hyp-Translation-Table-Base-Register?lang=en#reg_aarch32_httbr">HTTBR</a>.

| **IRGN0** | **Meaning**                                                                   |
|-----------|-------------------------------------------------------------------------------|
| `'00'`    | Normal memory, Inner Non-cacheable.                                           |
| `'01'`    | Normal memory, Inner Write-Back Read-Allocate Write-Allocate Cacheable.       |
| `'10'`    | Normal memory, Inner Write-Through Read-Allocate No Write-Allocate Cacheable. |
| `'11'`    | Normal memory, Inner Write-Back Read-Allocate No Write-Allocate Cacheable.    |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

Bits \[7:3\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_htcr_fieldset_0_t0sz">T0SZ, bits \[2:0\]</span>  
The size offset of the memory region addressed by <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-78-HTTBR--Hyp-Translation-Table-Base-Register?lang=en#reg_aarch32_httbr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-78-HTTBR--Hyp-Translation-Table-Base-Register?lang=en#reg_aarch32_httbr">HTTBR</a>. The region size is 2<sup>(32-T0SZ)</sup> bytes.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing HTCR

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'100'`  | `'0010'` | `'0000'` | `'010'`  |

    if !IsFeatureImplemented(FEAT_AA32EL2) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T2 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T2 == '1' then
            AArch32_TakeHypTrapException(0x03);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        R(t) = DirectReadHTCR();
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' then
            Undefined();
        else
            R(t) = DirectReadHTCR();
        end;
    end;

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'100'`  | `'0010'` | `'0000'` | `'010'`  |

    if !IsFeatureImplemented(FEAT_AA32EL2) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T2 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T2 == '1' then
            AArch32_TakeHypTrapException(0x03);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        DirectWriteHTCR(R(t));
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' then
            Undefined();
        else
            DirectWriteHTCR(R(t));
        end;
    end;
