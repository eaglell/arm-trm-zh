##### ​C6.2.497 UMAX
(immediate)

##### C6.2.497 UMAX (immediate)

Unsigned maximum (immediate)

This instruction determines the unsigned maximum of the source register value and immediate, and writes the result to the destination register.

###### Integer

###### (FEAT_CSSC)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ad6c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ad6c" />

</div>

###### Encoding for the 32-bit variant

Applies when `(sf == '0')`

<div>

    UMAX  <Wd>, <Wn>, #<uimm>

</div>

###### Encoding for the 64-bit variant

Applies when `(sf == '1')`

<div>

    UMAX  <Xd>, <Xn>, #<uimm>

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_CSSC) then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let datasize : integer{} = 32 << UInt(sf);
    let imm : integer = UInt(imm8);

</div>

###### Assembler Symbols

\<Wd\>  
<a href="" id="isa_umax_imm_wdorwzr">​</a>

Is the 32-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Wn\>  
<a href="" id="isa_umax_imm_wnorwzr">​</a>

Is the 32-bit name of the general-purpose source register, encoded in the “Rn” field.

<!-- -->

\<uimm\>  
<a href="" id="isa_umax_imm_uimm">​</a>

Is an unsigned immediate, in the range 0 to 255, encoded in the “imm8” field.

<!-- -->

\<Xd\>  
<a href="" id="isa_umax_imm_xdorxzr__6">​</a>

Is the 64-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Xn\>  
<a href="" id="isa_umax_imm_xnorxzr__11">​</a>

Is the 64-bit name of the general-purpose source register, encoded in the “Rn” field.

###### Operation

<div>

    let operand1 : bits(datasize) = X{datasize}(n);
    let result : integer = Max(UInt(operand1), imm);
    X{datasize}(d) = result[datasize-1:0];

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
