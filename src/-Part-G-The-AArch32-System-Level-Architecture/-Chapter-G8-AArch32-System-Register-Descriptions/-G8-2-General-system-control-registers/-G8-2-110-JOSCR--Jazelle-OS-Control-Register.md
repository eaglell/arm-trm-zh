##### ​G8.2.110
JOSCR, Jazelle OS Control Register

##### G8.2.110 JOSCR, Jazelle OS Control Register

The JOSCR characteristics are:

Purpose  
A Jazelle register, which provides operating system control of the Jazelle Extension.

<!-- -->

Configuration  
This register is present only when FEAT_AA32 is implemented. Otherwise, direct accesses to JOSCR are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
JOSCR is a 32-bit register.

###### Field descriptions

<div id="aarch32_joscr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a3bd?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a3bd" />

</div>

<span id="field_aarch32_joscr_fieldset_0_reserved">Bits \[31:0\]</span>  
Reserved, RAZ/WI.

###### Accessing JOSCR

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1110'`   | `'111'`  | `'0001'` | `'0000'` | `'000'`  |

    if !IsFeatureImplemented(FEAT_AA32) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if ImpDefBool("JOSCR UNDEFINED at EL0") then
            Undefined();
        else
            R(t) = DirectReadJOSCR();
        end;
    elsif PSTATE.EL == EL1 then
        R(t) = DirectReadJOSCR();
    elsif PSTATE.EL == EL2 then
        R(t) = DirectReadJOSCR();
    elsif PSTATE.EL == EL3 then
        R(t) = DirectReadJOSCR();
    end;

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1110'`   | `'111'`  | `'0001'` | `'0000'` | `'000'`  |

    if !IsFeatureImplemented(FEAT_AA32) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if ImpDefBool("JOSCR UNDEFINED at EL0") then
            Undefined();
        else
            return;
        end;
    elsif PSTATE.EL == EL1 then
        return;
    elsif PSTATE.EL == EL2 then
        return;
    elsif PSTATE.EL == EL3 then
        return;
    end;
