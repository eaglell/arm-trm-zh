##### ​D24.2.66
HDBSSPROD_EL2, Hardware Dirty State Tracking Structure Producer
Register

##### D24.2.66 HDBSSPROD_EL2, Hardware Dirty State Tracking Structure Producer Register

The HDBSSPROD_EL2 characteristics are:

Purpose  
Allows producer to update write index for HDBSS.

<!-- -->

Configuration  
This register is present only when FEAT_HDBSS is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to HDBSSPROD_EL2 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
HDBSSPROD_EL2 is a 64-bit register.

###### Field descriptions

<div id="aarch64_hdbssprod_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b347?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b347" />

</div>

<span id="field_aarch64_hdbssprod_el2_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_hdbssprod_el2_fieldset_0_fsc">FSC, bits \[31:26\]</span>  
Fault Status Code.

| **FSC**    | **Meaning**                                                  | **Applies when**             |
|------------|--------------------------------------------------------------|------------------------------|
| `'000000'` | The PE has not experienced any error on writes to the HDBSS. |                              |
| `'010000'` | External Abort on write to HDBSS.                            |                              |
| `'101000'` | Granule Protection Fault on write to HDBSS.                  | When FEAT_RME is implemented |

If this field is nonzero then one or more HDBSS writes have experienced a fault since this field was last set to zero, and the associated HDBSS entries have been lost.

All other values are reserved.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_AArch64_HDBSSPROD_EL2_fieldset_0_Reserved">Bits \[25:19\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_hdbssprod_el2_fieldset_0_index">INDEX, bits \[18:0\]</span>  
This field indicates the index of the HDBSS entry that will be written to next.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing HDBSSPROD_EL2

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, HDBSSPROD_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0010'` | `'0011'` | `'011'` |

    if !(IsFeatureImplemented(FEAT_HDBSS) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().HDBSSEn == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'1x1'} then
            X{64}(t) = NVMem(0x300);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().HDBSSEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadHDBSSPROD_EL2();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadHDBSSPROD_EL2();
    end;

###### `MSR HDBSSPROD_EL2, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0010'` | `'0011'` | `'011'` |

    if !(IsFeatureImplemented(FEAT_HDBSS) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().HDBSSEn == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'1x1'} then
            NVMem(0x300) = X{64}(t);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().HDBSSEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteHDBSSPROD_EL2(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteHDBSSPROD_EL2(X{64}(t));
    end;
