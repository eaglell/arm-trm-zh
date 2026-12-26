##### ​C6.2.3 ADCS

##### C6.2.3 ADCS

Add with carry, setting flags

This instruction adds two register values and the Carry flag value, and writes the result to the destination register. It updates the condition flags based on the result.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ad56?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ad56" />

</div>

###### Encoding for the 32-bit variant

Applies when `(sf == '0')`

<div>

    ADCS  <Wd>, <Wn>, <Wm>

</div>

###### Encoding for the 64-bit variant

Applies when `(sf == '1')`

<div>

    ADCS  <Xd>, <Xn>, <Xm>

</div>

###### Decode for all variants of this encoding

<div>

    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rm);
    let datasize : integer{} = 32 << UInt(sf);

</div>

###### Assembler Symbols

\<Wd\>  
<a href="" id="isa_adcs_wdorwzr">​</a>

Is the 32-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Wn\>  
<a href="" id="isa_adcs_wnorwzr__3">​</a>

Is the 32-bit name of the first general-purpose source register, encoded in the “Rn” field.

<!-- -->

\<Wm\>  
<a href="" id="isa_adcs_wmorwzr__2">​</a>

Is the 32-bit name of the second general-purpose source register, encoded in the “Rm” field.

<!-- -->

\<Xd\>  
<a href="" id="isa_adcs_xdorxzr__6">​</a>

Is the 64-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Xn\>  
<a href="" id="isa_adcs_xnorxzr__12">​</a>

Is the 64-bit name of the first general-purpose source register, encoded in the “Rn” field.

<!-- -->

\<Xm\>  
<a href="" id="isa_adcs_xmorxzr__4">​</a>

Is the 64-bit name of the second general-purpose source register, encoded in the “Rm” field.

###### Operation

<div>

    let operand1 : bits(datasize) = X{datasize}(n);
    let operand2 : bits(datasize) = X{datasize}(m);
    var result : bits(datasize);
    var nzcv : bits(4);
    (result, nzcv) = AddWithCarry{datasize}(operand1, operand2, PSTATE.C);
    X{datasize}(d) = result;
    PSTATE.[N,Z,C,V] = nzcv;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
