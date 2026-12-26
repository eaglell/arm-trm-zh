##### ​C6.2.1 ABS

##### C6.2.1 ABS

Absolute value

This instruction calculates the absolute value of the signed integer value in the source register, and writes the result to the destination register. If the value in the source register is the most negative value, the result is the same as the value in the source register.

###### Integer

###### (FEAT_CSSC)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89d96?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89d96" />

</div>

###### Encoding for the 32-bit variant

Applies when `(sf == '0')`

<div>

    ABS  <Wd>, <Wn>

</div>

###### Encoding for the 64-bit variant

Applies when `(sf == '1')`

<div>

    ABS  <Xd>, <Xn>

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_CSSC) then EndOfDecode(Decode_UNDEF); end;
    let datasize : integer{} = 32 << UInt(sf);
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);

</div>

###### Assembler Symbols

\<Wd\>  
<a href="" id="isa_abs_wdorwzr">​</a>

Is the 32-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Wn\>  
<a href="" id="isa_abs_wnorwzr">​</a>

Is the 32-bit name of the general-purpose source register, encoded in the “Rn” field.

<!-- -->

\<Xd\>  
<a href="" id="isa_abs_xdorxzr__6">​</a>

Is the 64-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Xn\>  
<a href="" id="isa_abs_xnorxzr__11">​</a>

Is the 64-bit name of the general-purpose source register, encoded in the “Rn” field.

###### Operation

<div>

    let operand1 : bits(datasize) = X{datasize}(n);
    let result : integer = Abs(SInt(operand1));
    X{datasize}(d) = result[datasize-1:0];

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
