##### ​G8.2.109
JMCR, Jazelle Main Configuration Register

##### G8.2.109 JMCR, Jazelle Main Configuration Register

The JMCR characteristics are:

Purpose  
A Jazelle register, which provides control of the Jazelle extension.

<!-- -->

Configuration  
This register is present only when FEAT_AA32 is implemented. Otherwise, direct accesses to JMCR are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
JMCR is a 32-bit register.

###### Field descriptions

<div id="aarch32_jmcr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89e18?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89e18" />

</div>

<span id="field_aarch32_jmcr_fieldset_0_reserved">Bits \[31:0\]</span>  
Reserved, RAZ/WI.

###### Accessing JMCR

For accesses from EL0 it is <span class="small">IMPLEMENTATION DEFINED</span> whether the register is RW or <span class="small">UNDEFINED</span>.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1110'`   | `'111'`  | `'0010'` | `'0000'` | `'000'`  |

    if !IsFeatureImplemented(FEAT_AA32) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if ImpDefBool("JMCR UNDEFINED at EL0") then
            Undefined();
        else
            R(t) = DirectReadJMCR();
        end;
    elsif PSTATE.EL == EL1 then
        R(t) = DirectReadJMCR();
    elsif PSTATE.EL == EL2 then
        R(t) = DirectReadJMCR();
    elsif PSTATE.EL == EL3 then
        R(t) = DirectReadJMCR();
    end;

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1110'`   | `'111'`  | `'0010'` | `'0000'` | `'000'`  |

    if !IsFeatureImplemented(FEAT_AA32) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if ImpDefBool("JMCR UNDEFINED at EL0") then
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
