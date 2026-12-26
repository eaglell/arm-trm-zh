##### ​C5.8.1
TRCIT, Trace Instrumentation

##### C5.8.1 TRCIT, Trace Instrumentation

The TRCIT characteristics are:

Purpose  
Generates an instrumentation packet in the trace.

<!-- -->

Configuration  
This instruction is present only when FEAT_ITE is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to TRCIT are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
TRCIT is a 64-bit System instruction.

###### Field descriptions

<div id="aarch64_trcit_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a3ee?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a3ee" />

</div>

<span id="field_aarch64_trcit_fieldset_0_value">VALUE, bits \[63:0\]</span>  
Value to be included in the Instrumentation packet.

###### Executing TRCIT

This system instruction is an alias of the SYS instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

###### `TRCIT <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'01'`  | `'011'` | `'0111'` | `'0010'` | `'111'` |

    if !(IsFeatureImplemented(FEAT_ITE) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        AArch64_TRCIT(X{64}(t));
    elsif PSTATE.EL == EL1 then
        AArch64_TRCIT(X{64}(t));
    elsif PSTATE.EL == EL2 then
        AArch64_TRCIT(X{64}(t));
    elsif PSTATE.EL == EL3 then
        AArch64_TRCIT(X{64}(t));
    end;
