##### ​C8.2.10
ADDPL

##### C8.2.10 ADDPL

Add multiple of predicate register size to scalar register

This instruction adds the current predicate register size in bytes multiplied by an immediate in the range -32 to 31 to the 64-bit source general-purpose register or current stack pointer and places the result in the 64-bit destination general-purpose register or current stack pointer.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ad40?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ad40" />

</div>

###### Encoding

<div>

    ADDPL  <Xd|SP>, <Xn|SP>, #<imm>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let n : integer = UInt(Rn);
    let d : integer = UInt(Rd);
    let imm : integer = SInt(imm6);

</div>

###### Assembler Symbols

\<Xd\|SP\>  
<a href="" id="isa_addpl_r_ri_xdsp__2">​</a>

Is the 64-bit name of the destination general-purpose register or stack pointer, encoded in the “Rd” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_addpl_r_ri_xnsp__2">​</a>

Is the 64-bit name of the source general-purpose register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<imm\>  
<a href="" id="isa_addpl_r_ri_imm__28">​</a>

Is the signed immediate operand, in the range -32 to 31, encoded in the “imm6” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let operand1 : bits(64) = if n == 31 then SP{64}() else X{64}(n);
    let result : bits(64) = operand1 + imm * (PL DIV 8);
    if d == 31 then
        SP{64}() = result;
    else
        X{64}(d) = result;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
