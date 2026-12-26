##### ​D24.2.54
GPCBW_EL3, Granule Protection Check Bypass Window Register
(EL3)

##### D24.2.54 GPCBW_EL3, Granule Protection Check Bypass Window Register (EL3)

The GPCBW_EL3 characteristics are:

Purpose  
The control register for Granule Protection Check bypass window.

<!-- -->

Configuration  
This register is present only when FEAT_RME_GPC3 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to GPCBW_EL3 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
GPCBW_EL3 is a 64-bit register.

###### Field descriptions

<div id="aarch64_gpcbw_el3_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89939?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89939" />

</div>

<span id="field_aarch64_gpcbw_el3_fieldset_0_reserved">Bits \[63:40\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_gpcbw_el3_fieldset_0_bwsize">BWSIZE, bits \[39:37\]</span>  
GPC Bypass Window Size.

BWSIZE defines the size of the GPC bypass memory region.

| **BWSIZE** | **Meaning**                      |
|------------|----------------------------------|
| `'000'`    | 30 bits, 1GB GPC bypass window.  |
| `'001'`    | 31 bits, 2GB GPC bypass window.  |
| `'010'`    | 32 bits, 4GB GPC bypass window.  |
| `'100'`    | 34 bits, 16GB GPC bypass window. |
| `'110'`    | 36 bits, 64GB GPC bypass window. |

All other values are reserved.

This field is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_gpcbw_el3_fieldset_0_bwstride">BWSTRIDE, bits \[36:32\]</span>  
GPC Bypass Window Stride.

BWSTRIDE allows creating multiple GPC bypass memory regions in the memory map across a specific stride.

| **BWSTRIDE** | **Meaning**       |
|--------------|-------------------|
| `'00000'`    | 1TB stride.       |
| `'00010'`    | 4TB stride.       |
| `'00100'`    | 16TB stride.      |
| `'00110'`    | 64TB stride.      |
| `'00111'`    | 128TB stride.     |
| `'01000'`    | 256TB stride.     |
| `'01001'`    | 512TB stride.     |
| `'01010'`    | 1PB stride.       |
| `'10000'`    | 64PB (No stride). |

All other values are reserved.

This field is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_AArch64_GPCBW_EL3_fieldset_0_Reserved">Bits \[31:26\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_gpcbw_el3_fieldset_0_bwaddr">BWADDR, bits \[25:0\]</span>  
GPC Bypass window address.

This field represents bits \[55:30\] of the GPC bypass window base address.

The GPC bypass window is:

- Aligned in memory to the size of the window as specified by GPCBW_EL3.BWSIZE.
- Duplicated in PA space across a stride specified using GPCBW_EL3.BWSTRIDE.

This means that only bits \[gpcbwu:gpcbwl\] of a PA are compared against bits \[gpcbwu:gpcbwl\] of the window base address derived from BWADDR when checking if a PA falls within the range of a window, where:

- gpcbwl is derived from GPCBW_EL3.BWSIZE as follows:

| BWSIZE  | gpcbwl |
|---------|--------|
| `'000'` | 30     |
| `'001'` | 31     |
| `'010'` | 32     |
| `'100'` | 34     |
| `'110'` | 36     |

- gpcbwu is derived from GPCBW_EL3.BWSTRIDE as follows:

| BWSTRIDE  | gpcbwu |
|-----------|--------|
| `'00000'` | 39     |
| `'00010'` | 41     |
| `'00100'` | 43     |
| `'00110'` | 45     |
| `'00111'` | 46     |
| `'01000'` | 47     |
| `'01001'` | 48     |
| `'01010'` | 49     |
| `'10000'` | 55     |

If the base address derived from BWADDR is not aligned to the size programmed in BWSIZE the configuration is invalid.

If this field is configured to a value that produces a GPC bypass window base address that is greater than or equal to the stride value configured by BWSTRIDE, the configuration is invalid.

An access to a PA falls within a GPC bypass window if the pseudocode function `PAWithinGPCBypassWindow()` returns TRUE.

This field is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing GPCBW_EL3

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, GPCBW_EL3`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'0010'` | `'0001'` | `'101'` |

    if !(IsFeatureImplemented(FEAT_RME_GPC3) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadGPCBW_EL3();
    end;

###### `MSR GPCBW_EL3, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'0010'` | `'0001'` | `'101'` |

    if !(IsFeatureImplemented(FEAT_RME_GPC3) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        if IsFeatureImplemented(FEAT_FGWTE3) && FGWTE3_EL3().GPCBW_EL3 == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        else
            DirectWriteGPCBW_EL3(X{64}(t));
        end;
    end;
