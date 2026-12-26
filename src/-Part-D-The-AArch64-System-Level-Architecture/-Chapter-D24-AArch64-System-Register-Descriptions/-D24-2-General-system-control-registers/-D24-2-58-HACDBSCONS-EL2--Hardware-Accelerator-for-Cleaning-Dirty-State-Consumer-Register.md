##### ​D24.2.58
HACDBSCONS_EL2, Hardware Accelerator for Cleaning Dirty State
Consumer Register

##### D24.2.58 HACDBSCONS_EL2, Hardware Accelerator for Cleaning Dirty State Consumer Register

The HACDBSCONS_EL2 characteristics are:

Purpose  
Read index for HACDBS structure.

<!-- -->

Configuration  
This register is present only when FEAT_HACDBS is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to HACDBSCONS_EL2 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
HACDBSCONS_EL2 is a 64-bit register.

###### Field descriptions

<div id="aarch64_hacdbscons_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89950?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89950" />

</div>

<span id="field_aarch64_hacdbscons_el2_fieldset_0_err_reason">ERR_REASON, bits \[63:62\]</span>  
Reason for HACDBS error.

| **ERR_REASON** | **Meaning**                                                                          |
|----------------|--------------------------------------------------------------------------------------|
| `'00'`         | The PE has not experienced an error while processing the HACDBS.                     |
| `'01'`         | STRUCTF - A read of an entry from the HACDBS has experienced a fault.                |
| `'10'`         | IPAF - An MMU fault was generated as part of processing the IPA in the HACDBS entry. |
| `'11'`         | IPAHACF - An entry from the HACDBS experienced an error that is not an MMU fault.    |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_hacdbscons_el2_fieldset_0_reserved">Bits \[61:19\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_hacdbscons_el2_fieldset_0_index">INDEX, bits \[18:0\]</span>  
This field indicates the index of the HACDBS entry that will be read from next.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing HACDBSCONS_EL2

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, HACDBSCONS_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0010'` | `'0011'` | `'101'` |

    if !(IsFeatureImplemented(FEAT_HACDBS) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().HACDBSEn == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'1x1'} then
            X{64}(t) = NVMem(0x308);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().HACDBSEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadHACDBSCONS_EL2();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadHACDBSCONS_EL2();
    end;

###### `MSR HACDBSCONS_EL2, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0010'` | `'0011'` | `'101'` |

    if !(IsFeatureImplemented(FEAT_HACDBS) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().HACDBSEn == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'1x1'} then
            NVMem(0x308) = X{64}(t);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().HACDBSEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteHACDBSCONS_EL2(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteHACDBSCONS_EL2(X{64}(t));
    end;
