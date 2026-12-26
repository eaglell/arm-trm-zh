##### ​G8.2.172
VTCR, Virtualization Translation Control Register

##### G8.2.172 VTCR, Virtualization Translation Control Register

The VTCR characteristics are:

Purpose  
The control register for stage 2 of the Non-secure PL1&0 translation regime.

> #### Note
>
> This stage of translation always uses the Long-descriptor translation table format.

<!-- -->

Configuration  
AArch32 System register VTCR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2[31:0]</a>.

This register is present only when FEAT_AA32EL2 is implemented. Otherwise, direct accesses to VTCR are <span class="small">UNDEFINED</span>.

If EL2 is not implemented and accesses to this register are not <span class="small">UNDEFINED</span>, this register is <span class="small">RES0</span> from EL3.

<!-- -->

Attributes  
VTCR is a 32-bit register.

###### Field descriptions

<div id="aarch32_vtcr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b33f?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b33f" />

</div>

<span id="field_aarch32_vtcr_fieldset_0_reserved">Bit \[31\]</span>  
Reserved, <span class="small">RES1</span>.

<!-- -->

<span id="field_AArch32_VTCR_fieldset_0_Reserved">Bits \[30:29\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch32_vtcr_fieldset_0_hwu62">HWU62, bit \[28\]</span>  
<span id="field_aarch32_vtcr_fieldset_0_hwu62_hwu62">When FEAT_HPDS2 is implemented:</span>  
Hardware Use. Indicates <span class="small">IMPLEMENTATION DEFINED</span> hardware use of bit\[62\] of the stage 2 translation table Block or Page entry.

| **HWU62** | **Meaning**                                                                                                                                                  |
|-----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`     | Bit\[62\] of each stage 2 translation table Block or Page entry cannot be used by hardware for an <span class="small">IMPLEMENTATION DEFINED</span> purpose. |
| `'1'`     | Bit\[62\] of each stage 2 translation table Block or Page entry can be used by hardware for an <span class="small">IMPLEMENTATION DEFINED</span> purpose.    |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_vtcr_fieldset_0_hwu62_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch32_vtcr_fieldset_0_hwu61">HWU61, bit \[27\]</span>  
<span id="field_aarch32_vtcr_fieldset_0_hwu61_hwu61">When FEAT_HPDS2 is implemented:</span>  
Hardware Use. Indicates <span class="small">IMPLEMENTATION DEFINED</span> hardware use of bit\[61\] of the stage 2 translation table Block or Page entry.

| **HWU61** | **Meaning**                                                                                                                                                  |
|-----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`     | Bit\[61\] of each stage 2 translation table Block or Page entry cannot be used by hardware for an <span class="small">IMPLEMENTATION DEFINED</span> purpose. |
| `'1'`     | Bit\[61\] of each stage 2 translation table Block or Page entry can be used by hardware for an <span class="small">IMPLEMENTATION DEFINED</span> purpose.    |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_vtcr_fieldset_0_hwu61_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch32_vtcr_fieldset_0_hwu60">HWU60, bit \[26\]</span>  
<span id="field_aarch32_vtcr_fieldset_0_hwu60_hwu60">When FEAT_HPDS2 is implemented:</span>  
Hardware Use. Indicates <span class="small">IMPLEMENTATION DEFINED</span> hardware use of bit\[60\] of the stage 2 translation table Block or Page entry.

| **HWU60** | **Meaning**                                                                                                                                                  |
|-----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`     | Bit\[60\] of each stage 2 translation table Block or Page entry cannot be used by hardware for an <span class="small">IMPLEMENTATION DEFINED</span> purpose. |
| `'1'`     | Bit\[60\] of each stage 2 translation table Block or Page entry can be used by hardware for an <span class="small">IMPLEMENTATION DEFINED</span> purpose.    |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_vtcr_fieldset_0_hwu60_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch32_vtcr_fieldset_0_hwu59">HWU59, bit \[25\]</span>  
<span id="field_aarch32_vtcr_fieldset_0_hwu59_hwu59">When FEAT_HPDS2 is implemented:</span>  
Hardware Use. Indicates <span class="small">IMPLEMENTATION DEFINED</span> hardware use of bit\[59\] of the stage 2 translation table Block or Page entry.

| **HWU59** | **Meaning**                                                                                                                                                  |
|-----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`     | Bit\[59\] of each stage 2 translation table Block or Page entry cannot be used by hardware for an <span class="small">IMPLEMENTATION DEFINED</span> purpose. |
| `'1'`     | Bit\[59\] of each stage 2 translation table Block or Page entry can be used by hardware for an <span class="small">IMPLEMENTATION DEFINED</span> purpose.    |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_vtcr_fieldset_0_hwu59_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bits \[24:14\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_vtcr_fieldset_0_sh0">SH0, bits \[13:12\]</span>  
Shareability attribute for memory associated with translation table walks using <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-173-VTTBR--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch32_vttbr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-173-VTTBR--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch32_vttbr">VTTBR</a>.

| **SH0** | **Meaning**      |
|---------|------------------|
| `'00'`  | Non-shareable.   |
| `'10'`  | Outer Shareable. |
| `'11'`  | Inner Shareable. |

Other values are reserved. The effect of programming this field to a Reserved value is that behavior is <span class="small">CONSTRAINED UNPREDICTABLE</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_vtcr_fieldset_0_orgn0">ORGN0, bits \[11:10\]</span>  
Outer Cacheability attribute for memory associated with translation table walks using <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-173-VTTBR--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch32_vttbr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-173-VTTBR--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch32_vttbr">VTTBR</a>.

| **ORGN0** | **Meaning**                                                                   |
|-----------|-------------------------------------------------------------------------------|
| `'00'`    | Normal memory, Outer Non-cacheable.                                           |
| `'01'`    | Normal memory, Outer Write-Back Read-Allocate Write-Allocate Cacheable.       |
| `'10'`    | Normal memory, Outer Write-Through Read-Allocate No Write-Allocate Cacheable. |
| `'11'`    | Normal memory, Outer Write-Back Read-Allocate No Write-Allocate Cacheable.    |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_vtcr_fieldset_0_irgn0">IRGN0, bits \[9:8\]</span>  
Inner Cacheability attribute for memory associated with translation table walks using <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-173-VTTBR--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch32_vttbr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-173-VTTBR--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch32_vttbr">VTTBR</a>.

| **IRGN0** | **Meaning**                                                                   |
|-----------|-------------------------------------------------------------------------------|
| `'00'`    | Normal memory, Inner Non-cacheable.                                           |
| `'01'`    | Normal memory, Inner Write-Back Read-Allocate Write-Allocate Cacheable.       |
| `'10'`    | Normal memory, Inner Write-Through Read-Allocate No Write-Allocate Cacheable. |
| `'11'`    | Normal memory, Inner Write-Back Read-Allocate No Write-Allocate Cacheable.    |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_vtcr_fieldset_0_sl0">SL0, bits \[7:6\]</span>  
Starting level for translation table walks using <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-173-VTTBR--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch32_vttbr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-173-VTTBR--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch32_vttbr">VTTBR</a>.

| **SL0** | **Meaning**      |
|---------|------------------|
| `'00'`  | Start at level 2 |
| `'01'`  | Start at level 1 |

All other values are reserved. If this field is programmed to a reserved value, or to a value that is not consistent with the programming of T0SZ, then a stage 2 level 1 Translation fault is generated.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

Bit \[5\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_vtcr_fieldset_0_s">S, bit \[4\]</span>  
Sign extension bit. This bit must be programmed to the value of T0SZ\[3\]. If it is not, then the stage 2 T0SZ value is treated as an <span class="small">UNKNOWN</span> value

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_vtcr_fieldset_0_t0sz">T0SZ, bits \[3:0\]</span>  
The size offset of the memory region addressed by <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-173-VTTBR--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch32_vttbr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-173-VTTBR--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch32_vttbr">VTTBR</a>. The region size is 2<sup>(32-T0SZ)</sup> bytes.

This field holds a four-bit signed integer value, meaning it supports values from -8 to 7.

> #### Note
>
> This is different from the other translation control registers, where TnSZ holds a three-bit unsigned integer, supporting values from 0 to 7.

If this field is programmed to a value that is not consistent with the programming of SL0 then a stage 2 level 1 Translation fault is generated.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing VTCR

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'100'`  | `'0010'` | `'0001'` | `'010'`  |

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
        R(t) = DirectReadVTCR();
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' then
            Undefined();
        else
            R(t) = DirectReadVTCR();
        end;
    end;

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'100'`  | `'0010'` | `'0001'` | `'010'`  |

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
        DirectWriteVTCR(R(t));
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' then
            Undefined();
        else
            DirectWriteVTCR(R(t));
        end;
    end;
