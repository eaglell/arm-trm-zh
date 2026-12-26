##### ​C5.9.6
GCSSS1, Guarded Control Stack Switch Stack 1

##### C5.9.6 GCSSS1, Guarded Control Stack Switch Stack 1

The GCSSS1 characteristics are:

Purpose  
Validates that the stack being switched to contains a Valid GCS cap record, stores an In-progress GCS cap record on to the stack that is getting switched to and sets the current GCS pointer register to the stack that is getting switched to.

<!-- -->

Configuration  
This instruction is present only when FEAT_GCS is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to GCSSS1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
GCSSS1 is a 64-bit System instruction.

###### Field descriptions

<div id="aarch64_gcsss1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89935?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89935" />

</div>

<span id="field_aarch64_gcsss1_fieldset_0_ia">IA, bits \[63:0\]</span>  
Incoming address, for the incoming Guarded Control Stack.

###### Executing GCSSS1

This system instruction is an alias of the SYS instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

###### `GCSSS1 <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'01'`  | `'011'` | `'0111'` | `'0111'` | `'010'` |

    if !(IsFeatureImplemented(FEAT_GCS) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if GCSEnabled(EL0) then
            GCSSS1(X{64}(t));
        end;
    elsif PSTATE.EL == EL1 then
        if GCSEnabled(EL1) then
            GCSSS1(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if GCSEnabled(EL2) then
            GCSSS1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        if GCSEnabled(EL3) then
            GCSSS1(X{64}(t));
        end;
    end;
