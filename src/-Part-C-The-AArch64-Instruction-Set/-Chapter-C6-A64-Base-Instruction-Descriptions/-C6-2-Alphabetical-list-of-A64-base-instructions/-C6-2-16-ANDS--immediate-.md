##### ​C6.2.16
ANDS (immediate)

##### C6.2.16 ANDS (immediate)

Bitwise AND (immediate), setting flags

This instruction performs a bitwise AND between a register value and an immediate value, and writes the result to the destination register. It updates the condition flags based on the result.

This instruction is used by the alias <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-489-TST--immediate-?lang=en#isa_tst_ands_log_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-489-TST--immediate-?lang=en#isa_tst_ands_log_imm">TST (immediate)</a>.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ace1?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ace1" />

</div>

###### Encoding for the 32-bit variant

Applies when `(sf == '0' && N == '0')`

<div>

    ANDS  <Wd>, <Wn>, #<imm>

</div>

###### Encoding for the 64-bit variant

Applies when `(sf == '1')`

<div>

    ANDS  <Xd>, <Xn>, #<imm>

</div>

###### Decode for all variants of this encoding

<div>

    if sf == ‘0’ && N != ‘0’ then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let datasize : integer{} = 32 << UInt(sf);
    var imm : bits(datasize);
    var undef : boolean;
    (undef, imm, -) = DecodeBitMasks{datasize}(N, imms, immr, TRUE);
    if undef then
        EndOfDecode(Decode_UNDEF);
    end;

</div>

###### Assembler Symbols

\<Wd\>  
<a href="" id="isa_ands_log_imm_wdorwzr">​</a>

Is the 32-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Wn\>  
<a href="" id="isa_ands_log_imm_wnorwzr">​</a>

Is the 32-bit name of the general-purpose source register, encoded in the “Rn” field.

<!-- -->

\<imm\>  
<a href="" id="isa_ands_log_imm_imm__bitmask">​</a>

Is the bitmask immediate. For encoding information, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-5-Data-processing---immediate/-C3-5-3-Logical--immediate-?lang=en#chdbgeib" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-5-Data-processing---immediate/-C3-5-3-Logical--immediate-?lang=en#chdbgeib">Logical (immediate)</a>.

<!-- -->

\<Xd\>  
<a href="" id="isa_ands_log_imm_xdorxzr__6">​</a>

Is the 64-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Xn\>  
<a href="" id="isa_ands_log_imm_xnorxzr__11">​</a>

Is the 64-bit name of the general-purpose source register, encoded in the “Rn” field.

###### Alias Conditions

| **Alias**         | **Is preferred when** |
|-------------------|-----------------------|
| `TST (immediate)` | `Rd == '11111'`       |

###### Operation

<div>

    let operand1 : bits(datasize) = X{datasize}(n);
    let operand2 : bits(datasize) = imm;
    let result : bits(datasize) = operand1 AND operand2;
    X{datasize}(d) = result;
    PSTATE.[N,Z,C,V] = result[datasize-1]::IsZeroBit{datasize}(result)::‘00’;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
