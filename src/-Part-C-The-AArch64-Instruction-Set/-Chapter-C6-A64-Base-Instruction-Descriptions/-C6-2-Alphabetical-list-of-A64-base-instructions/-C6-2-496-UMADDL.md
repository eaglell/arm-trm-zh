##### ​C6.2.496 UMADDL

##### C6.2.496 UMADDL

Unsigned multiply-add long

This instruction multiplies two 32-bit register values, adds a 64-bit register value, and writes the result to the 64-bit destination register.

This instruction is used by the alias <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-504-UMULL--32-bit-?lang=en#isa_umull_umaddl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-504-UMULL--32-bit-?lang=en#isa_umull_umaddl">UMULL (32-bit)</a>.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af64?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af64" />

</div>

###### Encoding

<div>

    UMADDL  <Xd>, <Wn>, <Wm>, <Xa>

</div>

###### Decode for this encoding

<div>

    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rm);
    let a : integer{} = UInt(Ra);

</div>

###### Assembler Symbols

\<Xd\>  
<a href="" id="isa_umaddl_xdorxzr__6">​</a>

Is the 64-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Wn\>  
<a href="" id="isa_umaddl_wnorwzr__5">​</a>

Is the 32-bit name of the first general-purpose source register holding the multiplicand, encoded in the “Rn” field.

<!-- -->

\<Wm\>  
<a href="" id="isa_umaddl_wmorwzr__6">​</a>

Is the 32-bit name of the second general-purpose source register holding the multiplier, encoded in the “Rm” field.

<!-- -->

\<Xa\>  
<a href="" id="isa_umaddl_xaorxzr">​</a>

Is the 64-bit name of the third general-purpose source register holding the addend, encoded in the “Ra” field.

###### Alias Conditions

| **Alias**        | **Is preferred when** |
|------------------|-----------------------|
| `UMULL (32-bit)` | `Ra == '11111'`       |

###### Operation

<div>

    let operand1 : bits(32) = X{32}(n);
    let operand2 : bits(32) = X{32}(m);
    let operand3 : bits(64) = X{64}(a);
    let result : integer = UInt(operand3) + UInt(operand1) * UInt(operand2);
    X{64}(d) = result[63:0];

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
