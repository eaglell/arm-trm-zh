##### ​C5.4.17
AT S1E3W, Address Translate Stage 1 EL3 Write

##### C5.4.17 AT S1E3W, Address Translate Stage 1 EL3 Write

The AT S1E3W characteristics are:

Purpose  
Performs stage 1 address translation as defined for EL3, with permissions as if writing to the given virtual address.

<!-- -->

Configuration  
This instruction is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to AT S1E3W are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
AT S1E3W is a 64-bit System instruction.

###### Field descriptions

<div id="aarch64_at_s1e3w_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a304?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a304" />

</div>

<span id="field_aarch64_at_s1e3w_fieldset_0_ia">IA, bits \[63:0\]</span>  
Input address for translation. The resulting address can be read from the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-147-PAR-EL1--Physical-Address-Register?lang=en#reg_aarch64_par_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-147-PAR-EL1--Physical-Address-Register?lang=en#reg_aarch64_par_el1">PAR_EL1</a>.

If the address translation instructions are targeting a translation regime that is using AArch32, and so has a VA of only 32 bits, then VA\[63:32\] is <span class="small">RES0</span>.

###### Executing AT S1E3W

This system instruction is an alias of the SYS instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

###### `AT S1E3W, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'01'`  | `'110'` | `'0111'` | `'1000'` | `'001'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        AArch64_AT(X{64}(t), TranslationStage_1, EL3, ATAccess_Write);
    end;
