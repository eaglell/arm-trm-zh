##### ​D24.2.188
SCXTNUM_EL3, EL3 Read/Write Software Context Number

##### D24.2.188 SCXTNUM_EL3, EL3 Read/Write Software Context Number

The SCXTNUM_EL3 characteristics are:

Purpose  
Provides a number that can be used to separate out different context numbers with the EL3 exception level, for the purpose of protecting against side-channels using branch prediction and similar resources.

<!-- -->

Configuration  
This register is present only when EL3 is implemented, (FEAT_CSV2_2 is implemented or FEAT_CSV2_1p2 is implemented), and FEAT_AA64 is implemented. Otherwise, direct accesses to SCXTNUM_EL3 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
SCXTNUM_EL3 is a 64-bit register.

###### Field descriptions

<div id="aarch64_scxtnum_el3_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ad5b?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ad5b" />

</div>

<span id="field_aarch64_scxtnum_el3_fieldset_0_scxtnum">SCXTNUM, bits \[63:0\]</span>  
Software Context Number. A number to identify the context within the EL3 exception level.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing SCXTNUM_EL3

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, SCXTNUM_EL3`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'1101'` | `'0000'` | `'111'` |

    if !(HaveEL(EL3) && (IsFeatureImplemented(FEAT_CSV2_2) || IsFeatureImplemented(FEAT_CSV2_1p2)) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadSCXTNUM_EL3();
    end;

###### `MSR SCXTNUM_EL3, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'1101'` | `'0000'` | `'111'` |

    if !(HaveEL(EL3) && (IsFeatureImplemented(FEAT_CSV2_2) || IsFeatureImplemented(FEAT_CSV2_1p2)) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        DirectWriteSCXTNUM_EL3(X{64}(t));
    end;
