##### ​C5.9.2
GCSPOPM, Guarded Control Stack Pop

##### C5.9.2 GCSPOPM, Guarded Control Stack Pop

The GCSPOPM characteristics are:

Purpose  
Loads the 64-bit doubleword that is pointed to by the current GCS pointer register, writes it to the destination register, and increments the current GCS pointer register by the size of a GCS procedure return record.

<!-- -->

Configuration  
This instruction is present only when FEAT_GCS is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to GCSPOPM are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
GCSPOPM is a 64-bit System instruction.

###### Field descriptions

<div id="aarch64_gcspopm_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89d13?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89d13" />

</div>

<span id="field_aarch64_gcspopm_fieldset_0_output">Output, bits \[63:0\]</span>  
Output value for GCS procedure return record.

###### Executing GCSPOPM

This system instruction is an alias of the SYSL instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

###### `GCSPOPM {<Xt>}`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'01'`  | `'011'` | `'0111'` | `'0111'` | `'001'` |

    if !(IsFeatureImplemented(FEAT_GCS) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if GCSEnabled(EL0) then
            X{64}(t) = GCSPOPM();
        end;
    elsif PSTATE.EL == EL1 then
        if GCSEnabled(EL1) then
            X{64}(t) = GCSPOPM();
        end;
    elsif PSTATE.EL == EL2 then
        if GCSEnabled(EL2) then
            X{64}(t) = GCSPOPM();
        end;
    elsif PSTATE.EL == EL3 then
        if GCSEnabled(EL3) then
            X{64}(t) = GCSPOPM();
        end;
    end;
