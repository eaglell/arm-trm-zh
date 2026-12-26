##### ​D24.11.8
GCSPR_EL3, Guarded Control Stack Pointer Register (EL3)

##### D24.11.8 GCSPR_EL3, Guarded Control Stack Pointer Register (EL3)

The GCSPR_EL3 characteristics are:

Purpose  
Contains the Guarded Control Stack Pointer at EL3.

<!-- -->

Configuration  
This register is present only when FEAT_GCS is implemented and EL3 is implemented. Otherwise, direct accesses to GCSPR_EL3 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
GCSPR_EL3 is a 64-bit register.

###### Field descriptions

<div id="aarch64_gcspr_el3_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a66f?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a66f" />

</div>

<span id="field_aarch64_gcspr_el3_fieldset_0_ptr63_3">PTR\[63:3\], bits \[63:3\]</span>  
EL3 Guarded Control Stack Pointer bits \[63:3\].

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_gcspr_el3_fieldset_0_reserved">Bits \[2:0\]</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing GCSPR_EL3

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, GCSPR_EL3`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'0010'` | `'0101'` | `'001'` |

    if !(IsFeatureImplemented(FEAT_GCS) && HaveEL(EL3)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadGCSPR_EL3();
    end;

###### `MSR GCSPR_EL3, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'0010'` | `'0101'` | `'001'` |

    if !(IsFeatureImplemented(FEAT_GCS) && HaveEL(EL3)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        if IsFeatureImplemented(FEAT_FGWTE3) && FGWTE3_EL3().GCSPR_EL3 == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        else
            DirectWriteGCSPR_EL3(X{64}(t));
        end;
    end;
