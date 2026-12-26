##### ​C6.2.503 UMULH

##### C6.2.503 UMULH

Unsigned multiply high

This instruction multiplies two 64-bit register values, and writes bits\[127:64\] of the 128-bit result to the 64-bit destination register.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a26f?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a26f" />

</div>

###### Encoding

<div>

    UMULH  <Xd>, <Xn>, <Xm>

</div>

###### Decode for this encoding

<div>

    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rm);

</div>

###### Assembler Symbols

\<Xd\>  
<a href="" id="isa_umulh_xdorxzr__6">​</a>

Is the 64-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Xn\>  
<a href="" id="isa_umulh_xnorxzr__13">​</a>

Is the 64-bit name of the first general-purpose source register holding the multiplicand, encoded in the “Rn” field.

<!-- -->

\<Xm\>  
<a href="" id="isa_umulh_xmorxzr__9">​</a>

Is the 64-bit name of the second general-purpose source register holding the multiplier, encoded in the “Rm” field.

###### Operation

<div>

    let operand1 : bits(64) = X{64}(n);
    let operand2 : bits(64) = X{64}(m);
    let result : integer = UInt(operand1) * UInt(operand2);
    X{64}(d) = result[127:64];

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
