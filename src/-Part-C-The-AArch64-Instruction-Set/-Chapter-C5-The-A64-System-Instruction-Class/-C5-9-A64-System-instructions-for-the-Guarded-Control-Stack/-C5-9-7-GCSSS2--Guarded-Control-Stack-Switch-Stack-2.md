##### ​C5.9.7
GCSSS2, Guarded Control Stack Switch Stack 2

##### C5.9.7 GCSSS2, Guarded Control Stack Switch Stack 2

The GCSSS2 characteristics are:

Purpose  
Validates that the most recent entry of the Guarded Control Stack that is getting switched to contains an In-progress GCS cap record, stores a Valid GCS cap record to the Guarded Control Stack that is getting switched from, and sets Xt to the address of that Valid GCS cap record.

<!-- -->

Configuration  
This instruction is present only when FEAT_GCS is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to GCSSS2 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
GCSSS2 is a 64-bit System instruction.

###### Field descriptions

<div id="aarch64_gcsss2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a0c5?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a0c5" />

</div>

<span id="field_aarch64_gcsss2_fieldset_0_oa">OA, bits \[63:0\]</span>  
Outgoing address, for the outgoing Guarded Control Stack.

###### Executing GCSSS2

This system instruction is an alias of the SYSL instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

###### `GCSSS2 <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'01'`  | `'011'` | `'0111'` | `'0111'` | `'011'` |

    if !(IsFeatureImplemented(FEAT_GCS) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if GCSEnabled(EL0) then
            X{64}(t) = GCSSS2();
        end;
    elsif PSTATE.EL == EL1 then
        if GCSEnabled(EL1) then
            X{64}(t) = GCSSS2();
        end;
    elsif PSTATE.EL == EL2 then
        if GCSEnabled(EL2) then
            X{64}(t) = GCSSS2();
        end;
    elsif PSTATE.EL == EL3 then
        if GCSEnabled(EL3) then
            X{64}(t) = GCSSS2();
        end;
    end;
